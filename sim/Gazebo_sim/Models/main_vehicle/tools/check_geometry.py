#!/usr/bin/env python3
"""Check all prototype visual/collision primitive bounds in model frame."""
import math, json
import xml.etree.ElementTree as E
from pathlib import Path
root=Path(__file__).resolve().parents[1]
model=E.parse(root/'models/main_vehicle/model.sdf').getroot().find('model')
lo=[math.inf]*3; hi=[-math.inf]*3
for link in model.findall('link'):
    lp=list(map(float,link.findtext('pose','0 0 0 0 0 0').split())); assert all(abs(x)<1e-10 for x in lp[3:])
    for obj in list(link.findall('visual'))+list(link.findall('collision')):
        p=list(map(float,obj.findtext('pose','0 0 0 0 0 0').split())); r,t,y=p[3:]; cr,sr,ct,st,cy,sy=math.cos(r),math.sin(r),math.cos(t),math.sin(t),math.cos(y),math.sin(y)
        rot=[[cy*ct,cy*st*sr-sy*cr,cy*st*cr+sy*sr],[sy*ct,sy*st*sr+cy*cr,sy*st*cr-cy*sr],[-st,ct*sr,ct*cr]]
        g=obj.find('geometry')
        if g.find('box') is not None:
            size=list(map(float,g.findtext('box/size').split())); ext=[sum(abs(rot[i][j])*size[j]/2 for j in range(3)) for i in range(3)]
        elif g.find('cylinder') is not None:
            rad=float(g.findtext('cylinder/radius')); length=float(g.findtext('cylinder/length')); ext=[rad*math.sqrt(max(0,1-rot[i][2]**2))+length/2*abs(rot[i][2]) for i in range(3)]
        else: raise ValueError(E.tostring(g))
        for i in range(3):
            lo[i]=min(lo[i],lp[i]+p[i]-ext[i]); hi[i]=max(hi[i],lp[i]+p[i]+ext[i])
size=[b-a for a,b in zip(lo,hi)]
mass=sum(float(l.findtext('inertial/mass')) for l in model.findall('link'))
result={'min_m':lo,'max_m':hi,'size_m':size,'mass_kg':mass}
assert size[0]<=.30 and size[1]<=.30,result
(root/'verification').mkdir(exist_ok=True)
(root/'verification/geometry.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result,indent=2))
