#!/usr/bin/env python3
"""Keyboard teleop with deadman timeout; run inside Ubuntu terminal."""
import select, sys, termios, tty, time
from gz.transport13 import Node
from gz.msgs10.twist_pb2 import Twist
node=Node(); pub=node.advertise('/main_vehicle/cmd_vel',Twist)
keys={'w':(.15,0,0),'s':(-.15,0,0),'a':(0,.15,0),'d':(0,-.15,0),'q':(0,0,.6),'e':(0,0,-.6),' ':(0,0,0)}
print('W/S forward/back; A/D left/right; Q/E rotate; SPACE stop; X exit. Repeat key to keep moving.')
old=termios.tcgetattr(sys.stdin); command=(0,0,0); last=0
def send(v):
    msg=Twist(); msg.linear.x,msg.linear.y,msg.angular.z=v; pub.publish(msg)
try:
    tty.setcbreak(sys.stdin.fileno())
    while True:
        if select.select([sys.stdin],[],[],.05)[0]:
            key=sys.stdin.read(1).lower()
            if key in ('x','\x03'): break
            command=keys.get(key,(0,0,0)); last=time.monotonic()
        if time.monotonic()-last>.3: command=(0,0,0)
        send(command)
finally:
    send((0,0,0)); termios.tcsetattr(sys.stdin,termios.TCSADRAIN,old)
