#!/usr/bin/env python3
"""Generate a self-contained Harmonic prototype (metres, kg, radians)."""
from pathlib import Path
import math
import xml.etree.ElementTree as E

ROOT = Path(__file__).resolve().parents[1]
E.register_namespace('gz', 'http://gazebosim.org/schema')
def el(p, tag, text=None, **attrs):
    n=E.SubElement(p, tag, attrs)
    if text is not None: n.text=str(text)
    return n
def pose(p, values): el(p,'pose',' '.join(map(str,values)))
def shape(p, kind, size):
    g=el(el(p,'geometry'),kind)
    if kind=='box': el(g,'size',' '.join(map(str,size)))
    elif kind=='cylinder': el(g,'radius',size[0]); el(g,'length',size[1])
    elif kind=='sphere': el(g,'radius',size[0])
    return g
def body(p,name,kind,size,xyz=(0,0,0),rpy=(0,0,0),color='.08 .32 .42 1',collision=True):
    v=el(p,'visual',name=name); pose(v,(*xyz,*rpy)); shape(v,kind,size)
    mat=el(v,'material'); el(mat,'ambient',color); el(mat,'diffuse',color); el(mat,'specular','.25 .25 .25 1')
    if collision:
        c=el(p,'collision',name=name+'_collision'); pose(c,(*xyz,*rpy)); shape(c,kind,size)
        return c
def inertia(link,mass,size):
    i=el(link,'inertial'); el(i,'mass',mass); t=el(i,'inertia'); x,y,z=size
    for k,v in dict(ixx=mass*(y*y+z*z)/12,iyy=mass*(x*x+z*z)/12,izz=mass*(x*x+y*y)/12,ixy=0,ixz=0,iyz=0).items(): el(t,k,v)
def plugin(p, system): return el(p,'plugin',filename='gz-sim-'+system[0]+'-system',name='gz::sim::systems::'+system[1])
def save(root,path):
    path.parent.mkdir(parents=True,exist_ok=True); E.indent(root); E.ElementTree(root).write(path,encoding='utf-8',xml_declaration=True)

sdf=E.Element('sdf',version='1.9'); model=el(sdf,'model',name='main_vehicle')
el(model,'self_collide','false')
base=el(model,'link',name='base_link'); pose(base,(0,0,.075,0,0,0)); inertia(base,2.2,(.260,.185,.060))
body(base,'lower_chassis','box',(.260,.185,.020),xyz=(0,0,-.018))
body(base,'top_deck','box',(.245,.180,.008),xyz=(0,0,.028),color='.78 .83 .85 1')
body(base,'electronics','box',(.105,.105,.025),xyz=(-.045,0,.045),color='.12 .14 .18 1')
body(base,'front_marker','box',(.008,.09,.012),xyz=(.126,0,.005),color='1 .45 .04 1',collision=False)
for sx in (-1,1):
    for sy in (-1,1):
        body(base,f'motor_{sx}_{sy}','box',(.050,.040,.030),xyz=(sx*.09,sy*.070,-.027),color='.35 .38 .40 1')

for name,x,y,direction in [('front_left',.09,.1125,-1),('front_right',.09,-.1125,1),('rear_left',-.09,.1125,1),('rear_right',-.09,-.1125,-1)]:
    wheel=el(model,'link',name=name+'_wheel'); pose(wheel,(x,y,.040,0,0,0)); inertia(wheel,.12,(.08,.035,.08))
    c=body(wheel,'tire','cylinder',(.04,.035),rpy=(math.pi/2,0,0),color='.035 .04 .05 1')
    ode=el(el(el(c,'surface'),'friction'),'ode'); el(ode,'mu',1.0); el(ode,'mu2',.0)
    el(ode,'fdir1',f'1 {direction} 0',**{'{http://gazebosim.org/schema}expressed_in':'base_link'})
    body(wheel,'hub','cylinder',(.022,.034),rpy=(math.pi/2,0,0),color='.9 .48 .08 1',collision=False)
    # Decorative rollers rotate with the wheel. Contact remains one smooth cylinder.
    for k in range(10):
        a=k*math.tau/10
        body(wheel,f'roller_{k}','cylinder',(.003,.016),xyz=(.029*math.cos(a),0,.029*math.sin(a)),rpy=(0,math.pi/2-a,direction*math.pi/4),color='.22 .25 .28 1',collision=False)
    j=el(model,'joint',name=name+'_wheel_joint',type='revolute'); el(j,'parent','base_link'); el(j,'child',name+'_wheel'); ax=el(j,'axis'); el(ax,'xyz','0 1 0'); lim=el(ax,'limit'); el(lim,'lower',-1e16); el(lim,'upper',1e16); el(lim,'effort',2); el(lim,'velocity',30)

cam=el(model,'link',name='front_camera_link'); pose(cam,(.108,0,.128,0,0,0)); inertia(cam,.045,(.028,.045,.026))
body(cam,'housing','box',(.028,.045,.026),color='.06 .07 .09 1')
body(cam,'lens','cylinder',(.009,.008),xyz=(.017,0,0),rpy=(0,math.pi/2,0),color='.04 .18 .4 1',collision=False)
j=el(model,'joint',name='front_camera_fixed',type='fixed'); el(j,'parent','base_link'); el(j,'child','front_camera_link')
s=el(cam,'sensor',name='front_camera',type='camera'); pose(s,(.022,0,0,0,0,0)); el(s,'always_on','true'); el(s,'update_rate',30); el(s,'topic','/main_vehicle/front_camera/image'); c=el(s,'camera'); el(c,'horizontal_fov',1.3962634); im=el(c,'image'); el(im,'width',640); el(im,'height',480); el(im,'format','R8G8B8'); clip=el(c,'clip'); el(clip,'near',.025); el(clip,'far',20)
imu=el(model,'link',name='imu_link'); pose(imu,(0,0,.115,0,0,0)); inertia(imu,.01,(.022,.018,.004)); body(imu,'imu_board','box',(.022,.018,.004),color='.05 .5 .22 1')
j=el(model,'joint',name='imu_fixed',type='fixed'); el(j,'parent','base_link'); el(j,'child','imu_link')
s=el(imu,'sensor',name='imu',type='imu'); el(s,'always_on','true'); el(s,'update_rate',200); el(s,'topic','/main_vehicle/imu'); ii=el(s,'imu')
for group,sigma in [('angular_velocity',.002),('linear_acceleration',.02)]:
    g=el(ii,group)
    for axis in 'xyz':
        noise=el(el(g,axis),'noise',type='gaussian'); el(noise,'mean',0); el(noise,'stddev',sigma)
drive=plugin(model,('mecanum-drive','MecanumDrive'))
for tag,value in {'front_left_joint':'front_left_wheel_joint','front_right_joint':'front_right_wheel_joint','back_left_joint':'rear_left_wheel_joint','back_right_joint':'rear_right_wheel_joint','wheel_separation':.225,'wheelbase':.18,'wheel_radius':.04,'topic':'/main_vehicle/cmd_vel','odom_topic':'/main_vehicle/odom','tf_topic':'/main_vehicle/tf','frame_id':'odom','child_frame_id':'base_link','odom_publish_frequency':50,'min_acceleration':-.5,'max_acceleration':.5}.items(): el(drive,tag,value)
p=plugin(model,('joint-state-publisher','JointStatePublisher')); el(p,'topic','/main_vehicle/joint_states')
p=plugin(model,('pose-publisher','PosePublisher')); el(p,'publish_link_pose','false'); el(p,'publish_sensor_pose','false'); el(p,'publish_model_pose','true'); el(p,'use_pose_vector_msg','true')
save(sdf,ROOT/'models/main_vehicle/model.sdf')
config=E.Element('model'); el(config,'name','Main vehicle — mecanum prototype'); el(config,'version','0.1.0'); el(config,'sdf','model.sdf',version='1.9'); el(config,'description','Compact 260 x 260 mm mecanum base with front camera and IMU.'); save(config,ROOT/'models/main_vehicle/model.config')
worldsdf=E.Element('sdf',version='1.9'); w=el(worldsdf,'world',name='main_vehicle_demo'); ph=el(w,'physics',name='1ms',type='ignored'); el(ph,'max_step_size',.001); el(ph,'real_time_factor',1)
for system in [('physics','Physics'),('user-commands','UserCommands'),('scene-broadcaster','SceneBroadcaster'),('imu','Imu')]: plugin(w,system)
p=plugin(w,('sensors','Sensors')); el(p,'render_engine','ogre2')
scene=el(w,'scene'); el(scene,'ambient','.65 .65 .65 1'); el(scene,'background','.78 .84 .9 1')
light=el(w,'light',name='sun',type='directional'); pose(light,(0,0,4,0,0,0)); el(light,'diffuse','.9 .9 .9 1'); el(light,'direction','-.4 -.3 -1'); el(light,'cast_shadows','true')
ground=el(w,'model',name='ground'); el(ground,'static','true'); link=el(ground,'link',name='floor'); body(link,'floor','box',(6,6,.1),xyz=(0,0,-.05),color='.52 .56 .6 1')
for axis in range(2):
    for k in range(-6,7):
        body(link,f'grid_{axis}_{k}','box',((.008,6,.001) if axis==0 else (6,.008,.001)),xyz=((k*.5,0,.001) if axis==0 else (0,k*.5,.001)),color='.68 .71 .73 1',collision=False)
target=el(w,'model',name='camera_target'); el(target,'static','true'); ll=el(target,'link',name='target'); body(ll,'orange_target','box',(.12,.12,.18),xyz=(1,0,.09),color='.95 .28 .04 1')
inc=el(w,'include'); el(inc,'uri','model://main_vehicle'); pose(inc,(0,0,.003,0,0,0))
gui=el(w,'gui',fullscreen='false'); camera=el(gui,'camera',name='user_camera'); pose(camera,(.9,-1.1,.85,0,.5,2.25))
save(worldsdf,ROOT/'worlds/demo.sdf')
print('Generated model and world:', ROOT)
