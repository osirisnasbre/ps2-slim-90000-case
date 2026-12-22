"""python viewer.py -> ../viewer.html (single file, works offline). New part names are picked up automatically, with defaults."""
import base64,json,pathlib,re,sys,numpy as np,case
from parameters import P
from model import load,ROOT,HDD
import extras
g=lambda n,d:getattr(case,n,d)
X0,X1,Y0,Y1,ZB,ZT=[g(n,d) for n,d in zip("X0 X1 Y0 Y1 ZB ZT".split(),(-62.5,167.5,-57,95,-6,22))]; ZS,ZL,XS=g("ZS",6.6),g("ZL",19.7),g("XS",33.9)
C=np.array([115.,76.,14.]); O=np.array([X0,Y0,ZB])+C                                    # scene centre; outer dimensions = scene + C
SATIN,GRAIN,FINE,GLOSS,METAL,BOARD,SMOKE,DISC=range(8)
SUP,SEM="Print with supports.","No supports."
# name: (label, what it is for, colour, x y z offset when exploded, print note)
K1,K2,K3="#1b1c1d","#2b2d2f","#b9bcc0"
T={"base":("Bottom shell","The bottom of the console. Holds the board, the power supply and the disc drive.",K1,(0,0,0),"Floor on the bed. Supports, only from the bed: the right side hangs over."),
 "upper_shell":("Upper shell","Covers the console. The left side is glossy; the disc goes on the right side.",K1,(0,0,125),"Visible face on the bed. "+SUP),
 "disc_lid":("Disc lid","Opens to insert and remove the disc.","#191a1b",(0,0,185),"Visible face on the bed. "+SEM),
 "eject_button":("Eject button","Press it to release the disc lid.","#1a1b1c",(0,-34,125),SEM),"power_reset_button":("Power/reset button","Turns the console on and off, and resets it.","#1a1b1c",(0,-34,125),SEM),
 "mc_door_1":("Memory Card door 1","Swings inwards when you insert the card.",K1,(0,-34,125),SEM),"mc_door_2":("Memory Card door 2","Swings inwards when you insert the card.",K1,(0,-34,125),SEM),
 "ir_window":("Remote control window","Dark plastic that lets the remote control signal through.","#14080a",(0,-34,0),"Dark translucent filament."),
 "lid_latch":("Lid latch","Keeps the lid closed. The button pushes it and the lid is released.",K2,(0,-14,104),SEM),"latch_bracket":("Latch bracket","Keeps the latch and its spring in place.",K2,(0,0,92),SEM),
 "hinge_pins":("Hinge rod","The lid turns on it.",K3,(0,28,155),"Not printed: 2 mm steel rod, 109 mm long."),"screws_case":("Case screws","Join the bottom shell to the upper shell.",K3,(0,0,-28),"Not printed."),
 "screws_bracket":("Latch bracket screws","Fix the latch bracket to the upper shell.",K3,(0,0,80),"Not printed."),"screw_lid_switch":("Lid switch screw","Tells the console that the lid is closed.",K3,(0,0,165),"Not printed.")}
T.update({"hdd_body":("Drive bay","Holds the drive drawer. Screwed to the bottom of the console.",K1,(0,0,-75),"Outer face on the bed. Supports only under the lip."),
 "hdd_drawer":("Drive drawer","Slides out at the front. The drive is screwed to it.",K2,(0,-150,-75),"Flat. "+SEM),
 "support_1":("Removable foot, front","Keeps the console level when it lies flat. Removable.",K1,(0,0,-45),SEM),"support_2":("Removable foot, rear","Keeps the console level when it lies flat. Removable.",K1,(0,0,-45),SEM),
 "screws_support":("Foot screws","Hold the feet and the case together.",K3,(0,0,-80),"Not printed: 2 M3 x 16."),
 "screws_hdd_long":("Long bay screws","Go through the bay and hold bay and case together.",K3,(0,0,-115),"Not printed: 2 M3 x 30."),"screws_hdd_lip":("Bay lip screws","Hold the lip of the bay to the bottom shell.",K3,(0,0,-90),"Not printed: 2 M3 x 8."),
 "screws_hdd_drive":("Hard drive screws","Join the drive to the drawer.",K3,(0,-150,-95),"Not printed: 4 countersunk M3 x 4.")})
T.update(spring=("Eject spring","Pushes the latch back after you press the eject button.",K3,(0,20,98),"Not printed: ballpoint pen spring, cut to about 10 mm. Shown compressed, as fitted."),
 screws_board=("Motherboard screws","Fix the motherboard to the bottom shell.",K3,(0,0,48),"Not printed: the 7 original screws."),screws_fan=("Fan screws","Fix the fan to the metal shield.",K3,(0,0,72),"Not printed: the 3 original screws. Position approximate."),
 screw_psu=("Power supply screw","Fixes the power supply to the bottom shell.",K3,(0,0,85),"Not printed: the original screw."),
 heat_shrink=("Heat-shrink tubing","Insulates the four solder joints.","#7a1f1f",(0,0,36),"Not printed. Or use insulating tape."),cable_tie=("Cable tie","Holds the cable to the bay, so that the drawer does not pull on the solder joints.","#d8dadc",(0,40,-75),"Not printed: one small cable tie."))
HW=dict(thermal_pad=("Thermal pad","Carries heat from the chips to the metal shield.","#7f9fc4",SATIN),flat_cables=("Flat cables","Connect the laser, the motors and the power button board to the motherboard.","#d9dbd6",SATIN),fan_cable=("Fan cable","Powers the fan.","#8a2a22",SATIN),psu_cable=("Power supply cable","Takes power to the motherboard.","#c9a227",SATIN),
 adapter=("USB-SATA adapter","Connects the drive to USB.","#1f2124",SATIN),usb_cable=("USB cable, soldered to the motherboard","Goes from the bay to one of the USB ports, over two of the motherboard screws.","#3f6fb5",SATIN),usb_cable_slack=("USB cable, loose part","Follows the drawer when it opens.","#3f6fb5",SATIN),
 hdd=("2.5\" drive (HDD or SSD)","Stores the games. Connects over USB.","#8f9498",METAL),pcb=("Motherboard","The main board, with the console's chips.","#0d3a22",BOARD),shield=("Motherboard metal shield","Blocks interference and spreads the heat.","#a9adb0",METAL),
 psu_pcb=("Power supply board","Converts mains power for the console. Holds a charge even when unplugged.","#6b4a1f",BOARD),psu_parts=("Power supply components","The parts mounted on the power supply board.","#3a3d42",BOARD),psu_solder=("Power supply solder joints","The solder side of the power supply board.","#9a9da0",METAL),
 fan=("Fan","Pushes the hot air out.","#17181a",SATIN),drive_plate=("Disc drive chassis","The metal base that holds the drive.","#8f9498",METAL),spindle=("Disc motor","The disc sits on it and spins.","#74787c",METAL),
 lens_carriage=("Lens (laser)","Reads the disc. Moves from the centre to the edge.","#26282b",SATIN),guide_rod=("Lens rail","The lens slides along it.","#c4c7ca",METAL),lead_screw=("Lens drive screw","Turns and pushes the lens.","#c4c7ca",METAL),sled_motor=("Lens motor","Turns the screw that moves the lens.","#85898d",METAL),
 bumper=("Disc drive stop","Limits how far the lens travels.","#202224",SATIN),dampers=("Vibration dampers","Absorb the vibration of the spinning disc.","#35373b",BOARD),battery=("Clock battery (CR2032)","Keeps the date, time and settings.","#c9ccd0",METAL),
 ctrl_block=("Controller and Memory Card ports","Where the controllers and memory cards plug in.","#232426",SATIN),usb1=("USB port 1","For USB accessories.","#8e9296",METAL),usb2=("USB port 2","For USB accessories.","#8e9296",METAL),av=("Video output (AV)","Sends picture and sound to the TV.","#1c1d1f",SATIN),
 optical_out=("Digital audio output","Sends sound to a home theater over an optical cable.","#1c1d1f",SATIN),rj45=("Network port","Connects the console to a wired network.","#c3c5c4",METAL),inlet=("Power inlet","Where the power cord goes.","#1d1e20",SATIN),
 sensor_pcb=("Power button and remote control board","Receives the button press and the remote control signal.","#0d3a22",BOARD),disc=("Disc (CD/DVD)","The game disc, to check the fit and the spin.","#c8cbd0",DISC))
PAINT=dict(paint_eject=("eject_button",8),paint_power=("power_reset_button",9),paint_reset=("power_reset_button",10))   # painted symbols: become part of the button
BOUGHT=("screw","hinge_pins","spring","heat_shrink","cable_tie")
def joint(n):
    if n in("eject_button","paint_eject","lid_latch"): return "eject"
    if n=="spring" or n=="hw_usb_cable_slack": return n[-6:].strip("_")
    if "hdd_drawer" in n or n in("hw_hdd","hw_adapter","screws_hdd_drive"): return "drawer"
    if "power" in n or "reset" in n: return "power"
    if (k:=re.search(r"mc_door_(\d)",n)): return "mc"+k[1]
    return "lid" if re.match("disc_lid|screw_lid_switch",n) else "disc" if n=="hw_disc" else ""
def info(n,z0):
    j=joint(n); like={"eject":"eject_button","power":"power_reset_button","mc1":"mc_door_1","mc2":"mc_door_2","lid":"disc_lid"}.get(j); nice=re.sub("^hw_","",n).replace("_"," ").capitalize()
    if n=="hw_hdd": return HW["hdd"][:3]+((0,-150,-55),"Bought separately.")
    if n=="hw_adapter": return HW["adapter"][:3]+((0,-150,-55),"Bought separately. The largest size that fits is 66 x 36 x 9 mm, with the bend of the cable. Not tested.")
    if n=="hw_usb_cable_slack": return HW["usb_cable_slack"][:3]+((0,30,-60),"Shown straight. Leave about 110 mm loose here.")
    if n=="hw_usb_cable": return HW["usb_cable"][:3]+((0,0,30),"Bought separately: up to 3 mm thick. Wiring not tested.")
    if n=="hw_thermal_pad": return HW["thermal_pad"][:3]+((0,0,30),"Only needed if you separate the shield from the motherboard. Position approximate.")
    if n in("hw_flat_cables","hw_fan_cable","hw_psu_cable"): return HW[n[3:]][:3]+((0,0,60),"Original console part. The route is approximate: follow the photos you took.")
    if n.startswith("hw_"): l,q,c,_=HW.get(n[3:],(nice,"","#3a3d42",BOARD)); return l,q,c,(0,0,24+3*(z0-ZB)),"Original console part. Simplified drawing."
    if n in T: return T[n]
    k=re.sub(r"\D","",n)
    if n.startswith("foot_cover"): return (f"Foot {int(k)-6}","The console stands on it.") [:2]+("#151617",(0,0,-52),SEM) if int(k)>6 else (f"Screw cover {k}","Hides the screw and works as a foot.","#151617",(0,0,-52),SEM)
    if n.startswith("ring"): return f"Disc height ring {k}","Sets the disc height.",K2,(0,0,20),"Change its height if the disc rubs."
    return nice,"",K1,T[like][3] if like else (0,0,125 if z0>=ZS else 0),""
def material(n,v,N):   # material per triangle; v = vertices (t,3,3), N = normals
    c=v.mean(1); m=np.full(len(v),SATIN); d=np.min([c[:,0]-X0,X1-c[:,0],c[:,1]-Y0,Y1-c[:,1]],0); side=np.abs(N[:,2])<.3; j=joint(n)
    if n in PAINT: m[:]=PAINT[n][1]
    elif n.startswith("hw_"): m[:]=HW.get(n[3:],(0,0,0,BOARD))[3]
    elif n.startswith(BOUGHT): m[:]=SATIN if n in("heat_shrink","cable_tie") else METAL
    elif n=="ir_window": m[:]=SMOKE
    elif n=="disc_lid": m[N[:,2]>.9]=GRAIN
    elif n.startswith("mc_door"): m[:]=FINE
    elif n=="base": m[(c[:,2]<ZS)&(N[:,2]<.99)]=FINE
    elif n=="upper_shell":
        m[side&(d>.3)&(d<5)&(c[:,2]<ZL)&(c[:,0]<X1-5)&(c[:,1]>Y0+5)]=FINE                     # bottom of the grooves
        m[(c[:,2]>ZL-.05)&(v[:,:,0].max(1)<XS+.05)&(v[:,:,2].min(1)>ZL-.05)]=GLOSS                      # left panel
    return m
def weld(m,n,crease=np.cos(np.radians(32))):   # smooth normals with a crease angle, unique vertices, sharp edges
    e=m.to_mesh(); V=np.asarray(e.vert_properties)[:,:3].astype(float); F=np.asarray(e.tri_verts).astype(np.int64); V,i=np.unique(V.round(3),axis=0,return_inverse=True); F=i.reshape(-1)[F]
    F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,2]!=F[:,0])]; A=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); a=np.linalg.norm(A,axis=1); k=a>1e-9; F,A,a=F[k],A[k],a[k]; N=A/a[:,None]; mt=material(n,V[F],N)
    c=F.ravel(); f=np.repeat(np.arange(len(F)),3); o=np.argsort(c,kind="stable"); s=np.searchsorted(c[o],np.arange(len(V)+1)); deg=np.diff(s)[c]   # corner x neighbour face pairs
    p=np.repeat(np.arange(len(c)),deg); q=f[o[np.arange(deg.sum())-np.repeat(np.cumsum(deg)-deg,deg)+np.repeat(s[c],deg)]]; ok=(N[f[p]]*N[q]).sum(1)>crease; S=np.zeros((len(c),3))
    for x in range(3): S[:,x]=np.bincount(p[ok],A[q[ok],x],len(c))
    S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-12; R=np.c_[np.round((V[c]-O)*100),mt[f],np.round(S*127)].astype(np.int64); R,ix=np.unique(R,axis=0,return_inverse=True); ix=ix.reshape(-1)
    E=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); h=E[:,0]*len(V)+E[:,1]; o=np.argsort(h); h=h[o]; t=np.tile(np.arange(len(F)),3)[o]; w=np.flatnonzero(h[1:]==h[:-1]); w=w[(N[t[w]]*N[t[w+1]]).sum(1)<np.cos(np.radians(25))]
    k=h[w]//len(V); cx=((V[F[t[w+1]]].mean(1)-V[k])*N[t[w]]).sum(1)<0; w=np.r_[w[cx],w[~cx]]   # convex first: only they catch the light
    at=np.zeros(len(V),np.int64); at[c]=ix; vb=np.zeros(len(R),[("p","<i2",4),("n","i1",4)]); vb["p"]=R[:,:4]; vb["n"][:,:3]=R[:,4:]
    return vb,ix.astype("<u4"),at[np.c_[h[w]//len(V),h[w]%len(V)]].ravel().astype("<u4"),int(cx.sum())*2
def main():
    _,M=load(); M.update(extras.build(M)); parts=[]; vb,ib,lb=[],[],[]; nv=ni=nl=0
    for n,m in M.items():
        if n in PAINT and PAINT[n][0] in M: continue
        v,i,l,x=weld(m,n)
        for k,(own,_) in PAINT.items():
            if own==n and k in M: a,q,r,_=weld(M[k],k); i,l=np.r_[i,q+len(v)].astype("<u4"),np.r_[l,r+len(v)].astype("<u4"); v=np.r_[v,a]
        b=np.array(m.bounding_box()); lab,use,col,off,note=info(n,b[2]); hw=n.startswith("hw_"); pr=not hw and not n.startswith(BOUGHT)
        parts.append(dict(n=n,l=lab,use=use,g=2 if hw else 3 if not pr else 0 if n in("base","upper_shell","disc_lid") else 1,hw=int(hw),pr=int(pr),c=col,o=off,j=joint(n),note=note,vol=round(m.volume()/1000,2),lo=(b[:3]-O).round(3).tolist(),hi=(b[3:]-O).round(3).tolist(),v0=nv,nv=len(v),i0=ni,ni=len(i),l0=nl,nl=len(l),nx=x,op=1,glass=int(n=="ir_window")))
        vb.append(v); ib.append(i+nv); lb.append(l+nv); nv+=len(v); ni+=len(i); nl+=len(l)
    hy,hz=g("HY",92.7),g("HZ",18.6); dy,dz=g("DAX",(-53.6,19.9)); cx,cy=P.disc_center
    J=dict(lid=[hy-O[1],hz-O[2]],mc=[dy-O[1],dz-O[2]],disc=[cx-O[0],cy-O[1]],eject=1.6,power=1.2,spring=[extras.SPRING[1]-O[1],extras.SPRING[1]-extras.SPRING[0]],slack=[extras.SLACK[1]-O[1],extras.SLACK[1]-extras.SLACK[0]])
    D=b"".join(x.tobytes() for x in vb)+b"".join(x.tobytes() for x in ib)+b"".join(x.tobytes() for x in lb)
    h=pathlib.Path(__file__).with_name("viewer_template.html").read_text(encoding="utf-8")
    for k,x in dict(PARTS=parts,JOINTS=J,COUNTS=[nv,ni,nl]).items(): h=h.replace(f"__{k}__",json.dumps(x,ensure_ascii=False))
    o=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else ROOT/"viewer.html"); o.write_text(h.replace("__DATA__",base64.b64encode(D).decode()).replace("</title>"," with drive bay</title>" if HDD else "</title>",1),encoding="utf-8"); print(len(parts),"parts",ni//3,"triangles",nv,"vertices",nl//2,"edges",o.stat().st_size//1024,"KB")
if __name__=="__main__": main()
