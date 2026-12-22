"""Bought and original parts that only the viewer shows: spring, small screws, cables, thermal pad, USB adapter. They do not change anything that is printed.
python extras.py checks that none of them runs into another part (PS2_HDD=1: also the wiring of the drive bay)."""
import sys,numpy as np,manifold3d as m3
from parameters import P
from model import HDD
Mf=m3.Manifold; add=lambda a:Mf.batch_boolean(list(a),m3.OpType.Add)
def B(x0,x1,y0,y1,z0,z1): return Mf.cube((x1-x0,y1-y0,z1-z0)).translate((x0,y0,z0))
def C(x,y,z0,z1,r,n=32): return Mf.cylinder(z1-z0,r,r,n).translate((x,y,z0))
def tube(Q,r,n=12): return add(Mf.batch_hull([Mf.sphere(r,n).translate(tuple(map(float,q))) for q in(a,b)]) for a,b in zip(Q,Q[1:]))
def ribbon(Q,w,t=.3): return add(Mf.batch_hull([B(q[0]-w/2,q[0]+w/2,q[1]-t/2,q[1]+t/2,q[2]-t/2,q[2]+t/2) for q in(a,b)]) for a,b in zip(Q,Q[1:]))       # flat cable running along y
def spread(m): return m.rotate((0,0,90))
def screw(x,y,z,l,r,h,core): return C(x,y,z,z+h,r)+C(x,y,z-l,z+.01,core)
SPRING=(-47.85,-40.45)                 # between the latch leg and the back of its bracket
FAN=[(48.4,62.4),(43.6,35.0),(-1.1,37.6)]      # iFixit photo geBowfmjUvcojxf6, camera from measure_inside.fan_psu()
SLACK=(77.,88.3); TIE=(-4.2,88.3)      # y of the adapter, y of the cable tie
def build(M):
    """returns the extra parts; the shield and the fan get the holes and tabs their screws need"""
    E={}; y0,y1=SPRING; t=np.linspace(0,7*2*np.pi,113); r=.25
    E["spring"]=tube(np.c_[48.5+1.75*np.cos(t),y0+r+t/t[-1]*(y1-y0-2*r),6.6+1.75*np.sin(t)],r,8)
    E["screws_board"]=add(screw(x,y,.02,4,2.,1.5,.85) for x,y in P.pcb_screws)
    M["hw_shield"]=M["hw_shield"]-add(C(x,y,-1,9,2.8) for x,y in(P.pcb_screws[2],P.pcb_screws[4]))
    E["screw_psu"]=screw(*P.psu_screw,P.psu_top_z+.02,8,2.2,1.6,.85)
    z=P.fan_z[0]+.02; E["screws_fan"]=add(screw(x,y,z+1,4.5,2.,1.5,.85) for x,y in FAN)
    M["hw_shield"]=M["hw_shield"]-add(C(x,y,-1,9,.95) for x,y in FAN)
    M["hw_fan"]=M["hw_fan"]+add(C(x,y,z,z+.98,2.7)-C(x,y,0,9,1.1) for x,y in FAN)
    E["hw_thermal_pad"]=B(20,50,-6,24,3.02,3.5)
    laser=spread(ribbon([(57,-100,2.5),(57,-116.6,2.5),(57,-117.4,1.2)],14))+B(116,119.6,49,65,.05,1.6)
    M["hw_shield"]=M["hw_shield"]-B(112.8,114.5,49.5,64.5,2.2,3.1)      # way out for the laser cable, not visible in the photos
    front=[ribbon([(x,-4.5,5.1),(x,-15.5,5.1),(x,-18,1.2)],w)+B(x-w/2-1,x+w/2+1,-20,-17,.05,1.6) for x,w in((94,10),(108,8))]
    w=[(136.5,-44.0),(128,-42),(119.5,-31)]; board=add(Mf.batch_hull([C(*q,2.5,6.5,.15,8) for q in(a,b)]) for a,b in zip(w,w[1:]))+B(117.5,121.5,-33,-29,.05,6.7)-C(*P.pcb_pins[0],-9,9,1.6)
    E["hw_flat_cables"]=add([laser,*front,board])
    E["hw_fan_cable"]=add(tube([(17+d,29.3-d*.12,8),(17+d,25,5.2),(17+d,-13,5.2),(17+d,-17,1.6)],.55) for d in(0,1.3,2.6))+B(15.6,21,-19.4,-16.4,.05,2.4)
    E["hw_psu_cable"]=add(tube([(-9,-15.5-d,12.2),(-5,-15.5-d,10),(4,-15.5-d,7),(8,-15.5-d,1.6)],.7) for d in(0,1.6,3.2,4.8))+B(6.6,10,-21.6,-14.6,.05,2.6)
    if not HDD: return E
    import hdd as h
    z=h.DZ[1]+2.6; x,y=TIE; r=1.45; xa=x-9.5; ym=h.DRV[1]
    E["hw_adapter"]=B(h.DM-30,h.DM+30,ym+3,SLACK[0],h.DZ[1]-1.8,h.DZ[1]+7)+B(h.DM-20,h.DM+22,ym+.05,ym+3.1,h.DZ[1]+.6,h.DZ[1]+6)
    k=np.array((xa,2*SLACK[0]-SLACK[1],z)),np.array((x,SLACK[1],z)); q=np.array((k[1]-k[0])); a=k[0]+q*.5
    E["hw_usb_cable_slack"]=tube([a-q,a+q],r,20).trim_by_plane((0,1,0),SLACK[0]+.05).trim_by_plane((0,-1,0),-SLACK[1])
    s1,s4=P.pcb_screws[0],P.pcb_screws[3]; lo,hi=r+.08,1.52+r+.08
    path=[(x,y,z),(x,y,-3.),(-5.35,y-1,lo),(-5.35,79,lo),(-2.4,75.,2.4),(-.2,s1[1]+2.3,hi),(-.2,s1[1]-2.3,hi),(-.2,s1[1]-6,lo),(-.2,46,lo),(1.35,42,lo),(1.35,33,lo),(-.2,29,lo),(-.2,6,lo),(-.2,2.3,hi),(-.2,-2.3,hi),(-.2,-6,lo),(-.2,-14,lo),(5,-24.6,lo),(36,-25,lo),(43.5,-29.5,lo)]
    ends=[(44.6+3.4*i,-34.6,.7) for i in range(4)]; w=[[(43.5,-29.5,lo),(43.8+3.4*i,-31.4,.9),e] for i,e in enumerate(ends)]
    E["hw_usb_cable"]=tube(path,r,16)+add(tube(q,.5) for q in w)
    E["heat_shrink"]=add(tube([(e[0]-.15,e[1]+1.9,e[2]+.15),(e[0],e[1]+.5,e[2]+.05)],.62) for e in ends)
    E["cable_tie"]=B(x-2.3,-1.3,y-2.2,93.3,z+1.7,z+4.2)-B(x-1.7,-1.9,y-1.6,92.75,0-99,99)
    return E
def show(hdd=HDD):
    from model import load
    M=dict(load(hdd)[1]); E=build(M); return M,E
if __name__=="__main__":
    M,E=show(); bad=0; A={**M,**E}
    OK={("screws_board","base"),("screw_psu","base"),("hw_usb_cable","heat_shrink"),("hw_usb_cable","hw_usb_cable_slack"),("hw_adapter","hw_usb_cable_slack")}      # threads; joined on purpose
    for n,m in E.items():
        if m.status()!=m3.Error.NoError or m.volume()<=0: print("BAD",n,m.status()); bad+=1
        for k,o in A.items():
            if k==n or (n,k) in OK or (k,n) in OK: continue
            v=(m^o).volume()
            if v>.02: print("HIT",n,"x",k,round(v,2),np.round((m^o).bounding_box(),1).tolist()); bad+=1
    print(len(E),"extra parts; FAILURES",bad); sys.exit(bool(bad))
