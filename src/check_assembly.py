"""Can it be assembled? Moves each part out along its assembly path (in reverse) and reports any clash. Also tests button travel and memory card clearance."""
import sys,numpy as np
from model import load; import case as c; from case import P; import manifold3d as m3
W,M=load(); F=[]; HW=lambda *n:["hw_"+i for i in n]
def path(t,names,obst,pts,step=.25,tol=.05):
    p=np.zeros(3); worst=0,None
    for q in map(np.array,pts):
        for k in np.linspace(0,1,max(2,int(np.abs(q-p).max()/step)+1)):
            for n in names:
                a=M[n].translate(tuple(p+(q-p)*k)); A=np.array(a.bounding_box())
                for o in obst:
                    B=np.array(M[o].bounding_box())
                    if (A[:3]<B[3:]).all() and (B[:3]<A[3:]).all():
                        v=(a^M[o]).volume()
                        if v>worst[0]: worst=v,f"{n} x {o}at {(p+(q-p)*k).round(2).tolist()}"
        p=q.astype(float)
    print("ok " if worst[0]<=tol else "HIT",t,"" if worst[0]<=tol else f"{worst[0]:.2f} mm3 {worst[1]}",flush=True)
    if worst[0]>tol: F.append(t)
U=["upper_shell"]; up=[(0,0,25)]; board=HW("pcb","shield","ctrl_block","usb1","usb2","av","optical_out","rj45","battery"); psu=HW("psu_pcb","psu_parts","psu_solder","inlet"); drv=HW("drive_plate","spindle","lens_carriage","guide_rod","lead_screw","sled_motor","bumper","dampers")
path("motherboard into base",board,["base"],up,1); path("PSU",psu,["base"]+board,up,1); path("fan",HW("fan"),["base"],up,1); path("disc drive",drv,["base","ring_1","ring_2","ring_3","ring_4"],up,1); path("power board",HW("sensor_pcb"),["base","ir_window"],up,1); path("IR window",["ir_window"],["base"],up,1)
path("eject button",["eject_button"],U,[(0,2.05,0),(0,2.05,-3.8),(0,7.6,-3.8),(0,7.6,-14)]); path("power button",["power_reset_button"],U,[(0,2.05,0),(0,2.05,-3.8),(0,7.6,-3.8),(0,7.6,-14)])
path("eject travel",["eject_button"],U,[(0,1.9,0)]); path("power travel",["power_reset_button"],U,[(0,1.0,0)])
for i in(1,2): path(f"door {i} (0.05 snap)",[f"mc_door_{i}"],U,[(0,2.3,0),(0,2.3,-1.5),(0,5.2,-3),(0,5.2,-20)],tol=.6)
path("latch already in its bracket",["latch_bracket","lid_latch"],U+["eject_button"],[(0,0,-1.3),(0,2.1,-1.3),(0,2.1,-3.3),(0,4.2,-3.3),(0,4.2,-14)])
sup=U+["eject_button","power_reset_button","mc_door_1","mc_door_2","lid_latch","latch_bracket","screws_bracket"]; path("close the upper shell",sup,["base","ir_window"]+board+psu+drv+HW("sensor_pcb"),up,.5)
r=lambda m,t,y,z:m.translate((0,-y,-z)).rotate((t,0,0)).translate((0,y,z))
for i in(1,2):
    x0,x1=c.DOORS[i-1]; d=r(M[f"mc_door_{i}"],90,*c.DAX).bounding_box()[2]; x=(x0+x1)/2; k=m3.Manifold.cube((41.4,12,8)).translate((x-20.7,-58,10.45)); v=(k^M["upper_shell"]).volume(); print(f"card {i}: free gap {d-10.4:.2f} mm, overlap {v:.2f}"); (d-10.4<8.05 or v>.05) and F.append(f"card {i}")
print("FAILURES",len(F),F); sys.exit(bool(F))
