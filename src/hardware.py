import cadquery as cq
"""Envelopes of the original hardware: reserved volumes for clearance checks, NOT metrology-grade models."""
from parameters import P as PN,BR as P,K
from util import *
_prism=prism; LENS_AT=48.0      # lens to spindle in the model; it travels from 21.5 (maker's drawing) to 58 (edge of the data on a disc)
def build():
    H={}; prism=lambda p,a,b: _prism([(x*.988,y) for x,y in p],a,b)      # shield: same width correction as the board
    cx,cy=P.disc_center; b=P.ctrl_block
    sh=prism([(3,76.5),(41,76.5),(41,66),(70,66),(70,76.3),(118,76.3),(118,-9.6),(76,-9.6),(66,-9.8),(60,-13),(3.4,-13.6)],.4,4.45).cut(prism([(4,75.5),(40,75.5),(40,65),(71,65),(71,75.3),(117,75.3),(117,-8.6),(76,-8.6),(66,-8.8),(60,-12),(4.4,-12.6)],0,3.65))
    H["shield"]=sh.cut(box(64,72.5,66,77,0,9)).cut(cyl(26,54.5,0,9,16)).cut(cyl(73.4,-4.5,0,9,6.2))
    s=P.psu_box; zt=P.psu_top_z
    psu=box(*s,zt-P.psu_pcb_t,zt).cut(box(-46,-19.5,79.8,95,0,30))
    for x,y,r in [(*q,2.5) for q in P.psu_pins]+[(PN.psu_screw[0]/K,PN.psu_screw[1]/K,1.7)]: psu=psu.cut(cyl(x,y,0,30,r))
    H["psu_pcb"]=psu
    H["psu_parts"]=box(s[0],s[1]-.4,-14,76,-3.6,zt-P.psu_pcb_t-.02)
    H["psu_solder"]=box(-48,-10,-22,78,zt+.02,zt+P.psu_solder_h)
    H["fan"]=cyl(0,0,0,1,1)
    d=box(76.2,147,-6.8,89,6.0,8.2).cut(box(80,124,24,80,0,20)).cut(box(142,150,80,95,0,20)).cut(cyl(cx,cy,0,20,15))
    H["drive_plate"]=d.cut(cyl(*P.dampers[0],0,20,5)).cut(cyl(*P.dampers[1],0,20,5)).cut(cyl(*P.dampers[2],0,20,5)).cut(cyl(*P.dampers[3],0,20,5))
    H["spindle"]=fuse(cyl(cx,cy,6.5,12.5,12.5),cyl(cx,cy,12.4,P.disc_seat_z,14.4),cyl(cx,cy,14.6,16.8,7.4),cyl(cx,cy,16,P.hub_top_z,1.5))
    H["lead_screw"]=ycyl(2,64.5,139,10.4,1.6)
    H["sled_motor"]=ycyl(65,80,139,10.4,7.4)
    H["bumper"]=box(81.5,118,71,89.5,8.3,15).cut(cyl(cx,cy,0,30,63.2))
    H["battery"]=cyl(73.7,-23.8,.02,4.8,11.8)
    H={k:cq.Workplane(obj=cq.Compound.makeCompound([x.scale(K) for x in w.solids().vals()])) for k,w in H.items()}   # fix the photo scale
    P_=PN; b=P_.ctrl_block; pcb=_prism(P_.pcb_outline,-P_.pcb_t-.05,.05)
    H["dampers"]=compound([cyl(x,y,P_.damper_top_z-P_.damper_h+.02,P_.damper_top_z,P_.damper_d/2).cut(cyl(x,y,-5,20,P_.damper_pin_d/2+.2)) for x,y in P_.dampers])
    for x,y in P_.dampers: H["drive_plate"]=H["drive_plate"].cut(cyl(x,y,0,20,4.9))
    fx,fy,fr=P_.fan; o=P_.fan_outlet; H["fan"]=cyl(fx,fy,*P_.fan_z,fr).union(box(o[0],o[1],fy,P_.fan_out_y,o[2],o[3]))
    H["pcb"]=_prism(P_.pcb_outline,-P_.pcb_t,0).cut(cyl(*P_.pcb_center_hole,-9,9,5.35))
    for x,y in P_.pcb_screws+P_.pcb_pins+[P_.gnd_hole,P_.pcb_front_hole]: H["pcb"]=H["pcb"].cut(cyl(x,y,-9,9,1.6))
    c=fuse(box(b[0],b[1],P_.ctrl_front_y,-32.8,b[2],6.2),box(b[0],b[1],-43,-32.8,6.2,b[3]),*[box(x,x+36,-52.6,-50,-2.6,2.6) for x in (-55.1,-6.1)])
    H["ctrl_block"]=c.cut(pcb)
    for i,u in enumerate(P_.usb): H[f"usb{i+1}"]=box(u[0],u[1],-51.6,-35.8,u[2],u[3]).cut(box(u[0]-1,u[1]+1,-39.75,-30,-9,.06)).cut(box(u[0]+.35,u[1]-.35,-52,-43,u[2]+.3,u[3]-.3)).union(box(u[0]+1.1,u[1]-1.1,-50.6,-42.9,u[3]-2.4,u[3]-.6))
    for n,y in (("av",75.5),("optical_out",78.5),("rj45",67.5)): c=getattr(P_,n); H[n]=box(c[0],c[1],y,90.6,.06,c[3]).union(box(c[0],c[1],90.5,93,max(c[2],.06),c[3]))
    i=P_.inlet; t=P_.psu_top_z; H["inlet"]=box(i[0],i[1],78.7,93,i[2],i[3]); H["psu_pcb"]=H["psu_pcb"].cut(box(i[0]-.1,i[1]+.1,78.6,93,-9,30)); H["psu_solder"]=H["psu_solder"].cut(box(i[0]-.1,i[1]+.1,78.6,93,-9,30))
    y=P_.sensor_pcb_y; s=P_.power_sw
    # real connector faces, from photos (recesses only: the occupied space does not change)
    c=P_.rj45; H["rj45"]=H["rj45"].cut(box(c[0]+2.5,c[1]-2.7,82,99,2.6,9.2)).cut(box(c[0]+5.5,c[1]-5.7,82,99,9.1,11.2))
    c=P_.optical_out; H["optical_out"]=H["optical_out"].cut(box(c[0]+1.6,c[1]-1.6,91,99,c[2]+1.4,c[3]-1.6).cut(box(c[0]+3,c[1]-3,80,92.4,c[2]+2.8,c[3]-3)))
    c=P_.av; H["av"]=H["av"].cut(box(c[0]+2,c[1]-2,86,99,c[2]+1.7,c[3]-1.7)).union(box(c[0]+3,c[1]-3,85.9,91.8,c[2]+4.6,c[2]+5.6))
    xm,zm=(i[0]+i[1])/2,(i[2]+i[3])/2-.6; o=fuse(ycyl(82,99,xm-4.3,zm,4.4),ycyl(82,99,xm+4.3,zm,4.4),box(xm-4.3,xm+4.3,82,99,zm-3.2,zm+3.2)); H["inlet"]=H["inlet"].cut(o).union(fuse(*[ycyl(81.9,91.5,xm+k*4.3,zm,1.2) for k in(1,-1)]))
    a=P_.av; q=P_.battery if hasattr(P_,"battery") else (72.2,-23.3); H["fan"]=H["fan"].cut(box(a[0]-.4,a[1]+.4,75.1,95,0,a[3]+.3)).cut(cyl(fx,fy,P_.fan_z[1]-.3,30,8.2).cut(cyl(fx,fy,15,30,7.6)))
    for n in("optical_out","rj45"): b_=H[n].val().BoundingBox(); H["fan"]=H["fan"].cut(box(b_.xmin-.4,b_.xmax+.4,b_.ymin-.4,95,0,b_.zmax+.3))     # fan volute avoids the connectors
    H["drive_plate"]=H["drive_plate"].cut(box(128.6,143.6,63.2,78.7,0,20)); H["bumper"]=H["bumper"].cut(box(79,121.2,60,71.4,0,12.6))
    H["battery"]=fuse(box(q[0]-11.6,q[0]+11.6,q[1]-3,q[1]+3,.02,1.5),box(q[0]-11.6,q[0]-10.2,q[1]-3,q[1]+3,.02,4.0),box(q[0]+10.2,q[0]+11.6,q[1]-3,q[1]+3,.02,4.0),cyl(*q,1.4,4.6,10.0))      # CR2032: 20.0 x 3.2 (IEC 60086)
    H["ctrl_block"]=H["ctrl_block"].cut(compound([ycyl(-53,-50.8,x0+d,-.2,1.15) for x0 in(-57.65,-8.55) for d in(4.4,8.1,11.9,16.,20.,24.1,27.9,31.8,35.8)]))      # 9 pins per port, 3 groups of 3
    H["sensor_pcb"]=fuse(box(128.4,136.2,y,y+1.2,-2.4,8),box(136.1,144.4,y,y+1.2,-2.4,16.8),box(144.3,162.4,y,y+1.2,9.8,16.8),box(138.8,145.4,-49.4,y,-3,3.5),box(s[0]-3,s[0]+3,P_.power_sw_y,y,s[1]-2.8,s[1]+2.8))
    # Pickup, from the maker's drawing (Mitsumi PVR-802W): the disc sits 7.9 above the rail axis, the rail is 21.5 from the lens
    cx,cy=P_.disc_center; rz=P_.disc_seat_z-7.9; rx=cx+21.5; ly=cy+LENS_AT; b_=lambda x0,x1,y0,y1,z0,z1: box(cx+x0,cx+x1,ly+y0,ly+y1,rz+z0,rz+z1)
    H["lens_carriage"]=fuse(b_(-23.3,14,-9,10,-3.4,3.9),b_(-7.8,14,-9,10,3.8,7.2),b_(13.9,24.3,-16.9,5.2,-2.85,2.85)).cut(cyl(cx,ly-21.5,-9,30,12.5)).cut(ycyl(-99,199,rx,rz,1.55)).union(cyl(cx,ly,rz+7.1,rz+7.35,2.2))
    H["guide_rod"]=ycyl(0,86,rx,rz,1.5); H["drive_plate"]=H["drive_plate"].cut(box(cx-23.8,cx+24.8,23.5,78.3,0,20)).cut(box(rx-7.8,cx+24.8,cy+4,78.3,0,20)).cut(ycyl(-99,199,rx,rz,1.5))
    H["shield"]=H["shield"].cut(b_(-23.8,24.8,21.5-LENS_AT-17.4,58-LENS_AT+10.5,-3.6,9))      # the maker's drawing puts the pickup lower than our estimate of the shield top, so the real shield must be lower here
    H["disc"]=cyl(cx,cy,P_.disc_seat_z+.01,P_.disc_seat_z+P_.disc_t,P_.disc_d/2).cut(cyl(cx,cy,0,30,7.5))
    return H
