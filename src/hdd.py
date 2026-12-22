"""HDD version: a 2.5" drive bay screwed flat under the left side of the case, plus two small removable supports on the right.
Used when the environment variable PS2_HDD=1 is set. The bay keeps the outer size of the user's concept ("hd slot ps2.stl"):
concept x,y,z -> Z=x-3.45, X=y-29.19, Y=z-52.3. Its open side is closed by the bottom of the case."""
import case as c
from case import P,X0,ZB
from util import *
L=lambda y:y-29.19
H=lambda x:x-3.45
BZ=H(-20)                              # underside of the bay = table
FY,RY=-52.3,92.7                       # front and rear
XR,XL=L(62.14),L(73)                   # right side of the box; edge of the lip
ZI=H(-16.7)                            # inner floor
LONG=P.case_screws[:2]; SEAT=-12.2     # case screws RL and FL, M3 x 30, go through the bay
LIP=[(41.,-45.),(38.3,88.6)]           # M3 x 8, lip -> base, outside the motherboard
SUP=[4,3]; HEAD=1.8; LEN=16; SKIN=.3            # case screws FR and RR hold the supports, M3 x 16
DL,DR,DW=L(-18.2),L(55.),1.2           # drawer: outer sides, wall
DM=(DL+DR)/2; DZ=(H(-16.4),H(-14.0))   # centre; floor
DRV=(-49.3,50.9)                       # drive, connector at the rear; SFF-8201: 100.2 x 69.85 x 9.5 max
DH=[(DM+s*30.86,DRV[1]-a) for a in(14.,90.6) for s in(1,-1)]
HOLE=(-7.,-2.4,77.,90.)                # cable: between the power supply and the motherboard
CURVE=[(-14.47,-25.84),(-14.84,-25.69),(-15.53,-24.52),(-16.12,-22.28),(-16.54,-19.2),(-16.7,-15.58),(-16.7,47.98),(-16.35,51.37),(-15.84,54.06),(-15.19,55.79),(-14.47,56.39)]
def cone(x,y,z0,z1,r0,r1): return cq.Workplane("XY",origin=(x,y,z0)).circle(r0).workplane(offset=z1-z0).circle(r1).loft()
def opening(g=0.):
    w=cq.Workplane("XZ",origin=(0,0,0)).polyline([(L(b),H(a)) for a,b in [(-1.8,-25.84)]+CURVE+[(-1.8,56.39)]]).close(); return w.offset2D(-g) if g else w
def logo():
    G=[[(-126.82,7.72),(-126.82,9.02),(-94.77,9.02),(-94.77,16.39),(-126.82,16.39),(-126.82,26.24),(-93.34,26.24),(-93.34,24.93),(-125.51,24.93),(-125.51,17.69),(-93.34,17.69),(-93.34,7.72)],
       [(-88.36,24.93),(-88.36,26.24),(-69.96,26.24),(-69.96,9.02),(-52.86,9.02),(-52.86,7.72),(-71.38,7.72),(-71.38,24.93)],
       [(-52.86,16.39),(-52.86,26.24),(-19.5,26.24),(-19.5,24.93),(-51.67,24.93),(-51.67,17.69),(-19.5,17.69),(-19.5,7.72),(-20.81,7.72),(-20.81,16.39)]]
    return compound([prism([(L(b),-a-52.3) for a,b in g],BZ-1,BZ+.6) for g in G])
def body():
    b=box(X0,XR,FY,RY,BZ,ZB).union(box(XR-1,XL,FY,RY,H(-3.9),ZB)).cut(box(X0+2,XR-2,FY+2,RY-2,ZI,0))
    b=b.cut(opening().extrude(10,both=True).translate((0,FY-7.99,0)))
    a=[box(DR+.35,DR+2.4,FY+2.7,64,ZI-.1,H(-4)),box(DL-2.4,DL-.35,FY+2.7,64,ZI-.1,H(-4))]                                  # drawer rails
    for x,y in LONG: a+=[cyl(x,y,ZI-.1,ZB,4.2),box(x-4.2,x+4.2,y-4.2,y+4.2,ZB-.1,ZB+.5)]                                   # screw posts; the square sits in the recess of the screw cover
    b=fuse(b,*a)
    for x,y in LONG: b=b.cut(cyl(x,y,BZ-1,SEAT-SKIN,3.3)).cut(cyl(x,y,SEAT,5,1.7))                                        # .3 mm skin: bridges the driver channel, the screw breaks it
    for x,y in LIP: b=b.cut(cyl(x,y,BZ,0,1.7))
    return b.cut(compound([box(x-2,x+2,RY-3,RY+1,H(-14),H(-4.5)) for x in range(-42,30,7)])).cut(logo())                    # air for the drive and for the grille in the floor of the case
def drawer():
    f=opening(.35).extrude(1.2,both=True).translate((0,FY+1.2,0)).cut(box(DM-9,DM+9,FY-1,FY+4,H(-11.5),H(-6.5)).edges("|Y").fillet(2.4))   # front, with a finger slot
    a=[box(DL,DR,FY+2.3,50,*DZ)]
    for o,s in((DL,-1),(DR,1)): a+=[box(*sorted((o,o-s*DW)),FY+2.3,67.5,DZ[0],H(-2.3)),cyl(o-s*.4,65.5,DZ[0],H(-2.3),1.2).intersect(box(*sorted((o-s*(DW-.2),o+s*2)),0,99,-50,0))]   # side; bump that clicks behind the rail
    d=fuse(f,*a); g=.3                                                                                                   # keep clear of the curved corner of the opening
    d=d.cut(cq.Workplane("XZ",origin=(0,80,0)).polyline([(L(50.5),H(-16.5))]+[(L(b-g),H(a)) for a,b in CURVE[-4:]]+[(L(58),H(-14.2)),(L(58),H(-18)),(L(50.5),H(-18))]).close().extrude(80-FY-2.3))
    d=d.cut(cq.Workplane("XZ",origin=(0,80,0)).polyline([(DL+1,DZ[0]-.1),(DL-1.2,DZ[0]+2.1),(DL-1.2,DZ[0]-.1)]).close().extrude(80-FY-2.3))
    for x,y in DH: d=d.cut(cyl(x,y,DZ[0]-1,DZ[0]+.1,2.85)).cut(cone(x,y,DZ[0]+.09,DZ[0]+1.24,2.85,1.7)).cut(cyl(x,y,DZ[0]-1,DZ[1]+1,1.7))
    return d
def base(b):
    b=fuse(b,box(38.95,42.95,-51.2,-41,c.ZF-.2,1.),box(36.3,40.3,85.95,91.2,c.ZF-.2,.8))
    for x,y in LIP: b=b.cut(cyl(x,y,ZB-1,5,P.case_pilot_d/2))
    return b.cut(box(*HOLE,ZB-1,c.ZF+.5))
def support(i):
    """small foot in place of a screw cover, held by the case screw"""
    x,y=P.case_screws[i]; s=P.seat_z[i]
    t=fuse(cone(x,y,BZ,BZ+2,8,7),cyl(x,y,BZ+2,ZB,7),box(x-4.2,x+4.2,y-4.2,y+4.2,ZB-.1,ZB+.5),cyl(x,y,ZB,s-.2,2.8))
    return t.cut(cyl(x,y,BZ-1,ZB-HEAD,3.4)).cut(cyl(x,y,ZB-HEAD+SKIN,30,1.7))
def apply(W):
    W={k:w for k,w in W.items() if k not in("foot_cover_1","foot_cover_2","foot_cover_4","foot_cover_5","foot_cover_8","screws_case")}
    W["base"]=base(W["base"]); W.update(hdd_body=body(),hdd_drawer=drawer(),support_1=support(SUP[0]),support_2=support(SUP[1]))
    pan=lambda x,y,z,l:cyl(x,y,z-2,z-.02,2.75).union(cyl(x,y,z-.03,z+l,1.25))
    W["screws_case"]=compound([cyl(x,y,z-2.4,z,3.0).union(cyl(x,y,z-.01,z+P.screw_l,1.25)) for (x,y),z in list(zip(P.case_screws,P.seat_z))[2::3]])
    W["screws_support"]=compound([pan(*P.case_screws[i],ZB-HEAD,LEN) for i in SUP])
    W["screws_hdd_long"]=compound([pan(x,y,SEAT-SKIN,30) for x,y in LONG])
    W["screws_hdd_lip"]=compound([pan(x,y,H(-3.9),8) for x,y in LIP])
    W["screws_hdd_drive"]=compound([cone(x,y,DZ[0]+.2,DZ[0]+1.67,2.72,1.25).union(cyl(x,y,DZ[0]+.3,DZ[0]+4.15,1.25)) for x,y in DH])
    W["hw_hdd"]=box(DM-34.92,DM+34.92,*DRV,DZ[1]+.01,DZ[1]+9.5)
    return W
