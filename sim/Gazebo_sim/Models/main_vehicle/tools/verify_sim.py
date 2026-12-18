#!/usr/bin/env python3
"""Isolated live physics and sensor integration verification."""
import os, subprocess, time, math, json, threading
from pathlib import Path
os.environ['GZ_PARTITION']='main_vehicle_verification_'+str(os.getpid())
ROOT=Path(__file__).resolve().parents[1]
os.environ['GZ_SIM_RESOURCE_PATH']=str(ROOT/'models')
os.environ['SDF_PATH']=str(ROOT/'models')
from gz.transport13 import Node
from gz.msgs10.twist_pb2 import Twist
from gz.msgs10.pose_v_pb2 import Pose_V
from gz.msgs10.imu_pb2 import IMU
from gz.msgs10.image_pb2 import Image
node=Node(); state={}; counts={'imu':0,'camera':0}; data={}; lock=threading.Lock()
def poses(msg):
    with lock:
        for p in msg.pose:
            if p.name=='main_vehicle':
                q=p.orientation; state.update(x=p.position.x,y=p.position.y,z=p.position.z,yaw=math.atan2(2*(q.w*q.z+q.x*q.y),1-2*(q.y*q.y+q.z*q.z)))
def imu(msg):
    with lock:
        counts['imu']+=1; data['imu']={'az':msg.linear_acceleration.z,'qw':msg.orientation.w}
def camera(msg):
    with lock:
        counts['camera']+=1; data['camera']={'width':msg.width,'height':msg.height,'bytes':len(msg.data)}
node.subscribe(Pose_V,'/model/main_vehicle/pose',poses)
node.subscribe(IMU,'/main_vehicle/imu',imu)
node.subscribe(Image,'/main_vehicle/front_camera/image',camera)
pub=node.advertise('/main_vehicle/cmd_vel',Twist)
def drive(v,duration):
    end=time.monotonic()+duration
    while time.monotonic()<end:
        m=Twist(); m.linear.x,m.linear.y,m.angular.z=v; pub.publish(m); time.sleep(.04)
def snap():
    with lock: return dict(state)
log=ROOT/'verification/server.log'; log.parent.mkdir(exist_ok=True)
results={}
with log.open('w') as f:
    proc=subprocess.Popen(['gz','sim','-s','-r','--headless-rendering',str(ROOT/'worlds/demo.sdf')],stdout=f,stderr=f,start_new_session=True)
    try:
        end=time.monotonic()+45
        while time.monotonic()<end and (not state or counts['camera']<3 or counts['imu']<10):
            if proc.poll() is not None: raise RuntimeError('Gazebo exited; inspect server.log')
            time.sleep(.2)
        assert state and counts['camera']>=3 and counts['imu']>=10, (state,counts)
        drive((0,0,0),1); a=snap(); drive((0,0,0),1); b=snap()
        results['stationary_drift_m']=math.hypot(b['x']-a['x'],b['y']-a['y'])
        assert results['stationary_drift_m']<.015, results
        for name,command in [('forward',(.12,0,0)),('strafe_left',(0,.12,0)),('rotate_ccw',(0,0,.5))]:
            a=snap(); drive(command,2.5); drive((0,0,0),.8); b=snap()
            dx,dy=b['x']-a['x'],b['y']-a['y']; yaw=a['yaw']
            local_x=math.cos(yaw)*dx+math.sin(yaw)*dy; local_y=-math.sin(yaw)*dx+math.cos(yaw)*dy
            angle=math.atan2(math.sin(b['yaw']-yaw),math.cos(b['yaw']-yaw))
            results[name]={'local_x_m':local_x,'local_y_m':local_y,'yaw_rad':angle,'height_m':b['z']}
            if name=='forward': assert local_x>.15 and abs(local_y)<.06,results
            elif name=='strafe_left': assert local_y>.15 and abs(local_x)<.06,results
            else: assert angle>.5 and math.hypot(dx,dy)<.08,results
        results['sensors']={'counts':dict(counts),'latest':dict(data)}
        assert data['camera']['width']==640 and data['camera']['height']==480
        assert 9< data['imu']['az'] <10.6
        results['passed']=True
    finally:
        drive((0,0,0),.1)
        import signal
        os.killpg(proc.pid,signal.SIGTERM)
        try: proc.wait(timeout=8)
        except subprocess.TimeoutExpired: os.killpg(proc.pid,signal.SIGKILL)
        (ROOT/'verification/results.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
