"""python parts.py -> ../PARTS.md and ../images/parts/*.png: everything that is NOT 3D printed.
The pictures are drawings made here, to scale within each picture, not photos."""
import pathlib,numpy as np,manifold3d as m3,vtk
from model import load; from render import actor; from viewer import HW; from PIL import Image,ImageDraw; from util import font
MM=dict(screw_m3x5="5 mm",screw_m3x8="8 mm",screw_m3x12="12 mm",screw_m3x16="16 mm",screw_m3x30="30 mm",screw_m3x4_countersunk="4 mm",rod_2x109="109 mm",spring="10 mm",screw_case="13 mm")   # written on the picture
R=pathlib.Path(__file__).resolve().parent.parent; C,B=m3.Manifold.cylinder,lambda x,y,z:m3.Manifold.cube((x,y,z),True)
STEEL,BLACK,GREY=(.72,.74,.77),(.16,.16,.18),(.55,.57,.6); rgb=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def screw(l,csk=False,d=3.,head=5.6,h=2.4,p=.5):
    n=int((l-(1.7 if csk else 0))/p); s=m3.Manifold.batch_boolean([C(p,d/2-.3,d/2,24).translate((0,0,i*p)) for i in range(n)]+[C(n*p,d/2-.29,d/2-.29,24)],m3.OpType.Add).translate((0,0,-n*p))
    k=C(1.65,d/2,5.5/2,48) if csk else C(h*.45,head/2,head/2,48)+m3.Manifold.sphere(head/2,48).scale((1,1,h*.55/(head/2))).translate((0,0,h*.45)).trim_by_plane((0,0,1),h*.45)
    t=1.65 if csk else h; x=sum((C(1.6,.12,.42,4).scale((sx,sy,1)) for sx,sy in((3.4,1.),(1.,3.4))),m3.Manifold()); x=x.translate((0,0,t-1.55)); return [((s+k-x).rotate((0,-50,0)),STEEL),((k^x).rotate((0,-50,0)),(.25,.26,.28))]
def tube(P,r,n=10): return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([m3.Manifold.sphere(r,n).translate(tuple(a)),m3.Manifold.sphere(r,n).translate(tuple(b))]) for a,b in zip(P,P[1:])],m3.OpType.Add)
def spring(): t=np.linspace(0,7*2*np.pi,150); return [(tube(np.c_[t/(14*np.pi)*6,1.9*np.cos(t),1.9*np.sin(t)],.2,8),STEEL)]
def drive(): return [(B(69.85,100.2,7),STEEL),(B(58,66,.3).translate((0,12,3.6)),(.2,.32,.5)),(B(34,4,3).translate((-10,-49.2,0)),BLACK)]
def adapter(): return [(B(70,19,9),BLACK),(B(36,5,3).translate((-10,11.5,0)),(.3,.3,.33)),(tube(np.array([(22,-9,0),(22,-22,0),(8,-34,0),(-20,-38,0)]),1.9),BLACK)]
def cable():
    o=[(tube(np.array([(-30,0,0),(-10,3,0),(10,0,0),(20,0,0)]),1.9,16),BLACK)]
    for i,c in enumerate(((.8,.1,.1),(.92,.92,.92),(.1,.55,.2),(.05,.05,.05))): o.append((tube(np.array([(20,(i-1.5)*.7,0),(27,(i-1.5)*3,0),(36,(i-1.5)*4,0)]),.55),c))
    return o
def shrink(): return [((C(22,2.4,2.4,48)-C(30,2,2,48).translate((0,0,-1))).rotate((0,90,0)).translate((0,i*7,0)),(.12,.12,.14)) for i in range(3)]
def spool(): return [((C(60,100,100,64)-C(62,28,28,48).translate((0,0,-1))-(C(52,101,101,64)-C(54,88,88,64).translate((0,0,-1))).translate((0,0,4))).rotate((90,0,0)),(.2,.2,.22)),((C(50,87,87,64)-C(52,60,60,64).translate((0,0,-1))).translate((0,0,5)).rotate((90,0,0)),(.35,.4,.48))]
def pad(): return [(B(30,30,.8),(.55,.68,.8))]
def flat(): return [(B(60,14,.3),(.88,.88,.9)),(B(6,14,.6).translate((-30,0,0)),(.15,.35,.7)),(B(6,14,.6).translate((30,0,0)),(.15,.35,.7))]
def shot(name,items,az=-35,el=32):
    r=vtk.vtkRenderer(); r.SetBackground(1,1,1); [r.AddActor(actor(m,c)) for m,c in items]; w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(480,320); w.SetMultiSamples(8); w.AddRenderer(r)
    a,e=np.radians([az,el]); k=r.GetActiveCamera(); k.SetParallelProjection(1); k.SetFocalPoint(0,0,0); k.SetPosition(np.cos(e)*np.sin(a),-np.cos(e)*np.cos(a),np.sin(e)); k.SetViewUp(0,0,1); r.ResetCamera(); k.Zoom(1.25); r.ResetCameraClippingRange()
    w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); q=vtk.vtkPNGWriter(); p=R/"images/parts"; p.mkdir(parents=True,exist_ok=True); q.SetFileName(str(p/f"{name}.png")); q.SetInputConnection(g.GetOutputPort()); q.Write()
    if name in MM: f=p/f"{name}.png"; I=Image.open(f).convert("RGB"); ImageDraw.Draw(I).text((14,8),MM[name],font=font(40,True),fill="#1f5fc4"); I.save(f)
def covers(M):
    """map of the square covers, console upside down (rear at the top)"""
    import case as c; k=5; W,H=1190,900; I=Image.new("RGB",(W,H),"white"); d=ImageDraw.Draw(I); F=lambda s:font(s,True); T=lambda p:[(20+(c.X1-x)*k,70+(c.Y1-y)*k) for x,y in p]
    ar=lambda q:np.dot(q[:,0],np.roll(q[:,1],-1))-np.dot(q[:,1],np.roll(q[:,0],-1))
    for q in sorted(map(np.asarray,M["base"].project().to_polygons()),key=lambda q:-abs(ar(q))): d.polygon(T(q),fill="#4a4d52" if ar(q)>0 else "white")
    for i,(x,y) in enumerate(c.P.case_screws+c.FEET):
        d.rectangle([v for p in T([(x+4.25,y+4.25),(x-4.25,y-4.25)]) for v in p],fill="#ffb020" if i in(2,5,6) else "#4da3ff"); (u,v),=T([(x,y)]); d.text((u,v),str(i+1),font=F(30),fill="black",anchor="mm")
    d.text((W/2,35),"REAR  (console upside down)",font=F(24),fill="#111",anchor="mm"); d.text((W/2,H-38),"FRONT",font=F(24),fill="#111",anchor="mm"); I.save(R/"images/covers.png")
_,M=load(False); hw=lambda *n:[(M["hw_"+i],rgb(HW[i][2])) for i in n]
def size(*n): b=np.array([M["hw_"+i].bounding_box() for i in n]); return "≈ "+" × ".join(f"{v:.0f}" for v in b[:,3:].max(0)-b[:,:3].min(0))+" mm"
PCB=("pcb","ctrl_block","usb1","usb2","av","optical_out","rj45","battery"); DRV=("drive_plate","spindle","lens_carriage","guide_rod","lead_screw","sled_motor","bumper","dampers"); PSU=("psu_pcb","psu_parts","psu_solder","inlet")
nm="not measured"; org="from the SCPH-90000"
# image, items, name, model, size, qty normal, qty with drive, use
pan=lambda l,n,h,use:(f"screw_m3x{l}",screw(l),f"Pan head screw M3 × {l}","ISO 7045 or DIN 7985, Phillips",f"3 × {l} mm, head up to 6 mm",n,h,use)
BUY=[pan(5,1,1,"disc lid switch. Not longer than 6 mm: the lid would not close"),
 pan(8,2,4,"latch bracket (2), lip of the drive bay (2)"),
 pan(12,"0–6","0–2","closes the case, only if you do not have the original screws"),
 pan(16,0,2,"removable feet"),
 pan(30,0,2,"hold the bay and the case together. Exactly 30 mm. A hex socket head (DIN 912) also fits"),
 ("screw_m3x4_countersunk",screw(4,True),"Countersunk screw M3 × 4","ISO 7046 or DIN 965, Phillips","3 × 4 mm in total, head 5.5 mm",0,4,"drive to drawer. Longer ones can damage the drive"),
 ("rod_2x109",[(C(109,1,1,48).rotate((0,90,0)),STEEL)],"Steel rod","2 mm steel rod, or a 2.0 mm bicycle spoke, cut","2 × 109 mm",1,1,"lid hinge"),
 ("spring",spring(),"Ballpoint pen spring","any common pen","4 to 5 mm wide, cut to about 10 mm",1,1,"eject button. It must be slightly compressed when fitted"),
 ("filament",spool(),"PETG or ASA filament","any brand. Not PLA","estimate: 240–300 g of PETG, plus 50 g for the test",1,1,"everything printed. The drive version takes about 360–430 g, plus the test"),
 ("filament_window",[(m,(.25,.05,.08)) for m,_ in spool()],"Dark translucent filament","dark red or smoke PETG","a few grams",1,1,"remote control window. With ordinary filament the remote does not work"),
 ("thermal_pad",pad(),"Thermal pad","any silicone thermal pad","30 × 30 × 0.5 mm","0–1","0–1","only if you separate the metal shield from the motherboard"),
 ("drive",drive(),"2.5\" SATA SSD or HDD","any brand, with 4 threaded holes underneath. Read the power warning in the drive guide first","100.2 × 69.85 mm, up to 9.5 mm thick",0,1,"stores the games"),
 ("adapter",adapter(),"USB–SATA adapter for 2.5\" drives","measure before buying. One to look at: [StarTech USB3S2SAT3CB](https://www.startech.com/en-us/products/usb3s2sat3cb), listed as 43.5 mm wide and 9 mm high. Not tested","up to 66 × 36 × 9 mm, including the bend of the cable",0,1,"connects the drive to USB"),
 ("usb_cable",cable(),"Thin USB 2.0 cable, 4 wires","any flexible one with its outer jacket","up to 3 mm thick, about 500 mm",0,1,"adapter to motherboard, soldered"),
 ("heat_shrink",shrink(),"Heat-shrink tubing","any, or insulating tape","2 to 4 mm wide, about 100 mm",0,1,"insulates the solder joints")]
OWN=[("motherboard",hw(*PCB),"Motherboard with its connectors","GH-072",size("pcb"),1,1,"the console itself"),
 ("power_supply",hw(*PSU),"Internal power supply","Delta EADP-34CF A (Sony 1-474-119-11). Other versions exist",size("psu_pcb","psu_parts","psu_solder"),1,1,"mains voltage: unplug it, wait at least 10 minutes and still do not touch the board"),
 ("disc_drive",hw(*DRV),"Disc drive with laser",org,size(*DRV),1,1,"reads the discs"),
 ("fan",hw("fan"),"Fan","NMB BM5913","≈ 50 × 60 × 13 mm with the outlet",1,1,"cooling"),
 ("power_board",hw("sensor_pcb"),"Power button and remote control board",org,size("sensor_pcb"),1,1,"power button and remote control"),
 ("shield",hw("shield"),"Motherboard metal shield",org,size("shield"),1,1,"interference and heat"),
 ("battery",hw("battery"),"Clock battery","CR2032","20 × 3.2 mm",1,1,"date, time and settings"),
 ("flat_cables",flat(),"Flat cables",org,nm,"all","all","laser, motors and power board"),
 ("screw_case",screw(13,p=1.),"Original case screw",org,"13 mm long",6,2,"closes the case. The drive version uses 2: keep the other 4"),
 ("screw_fan",screw(8,d=2.2,head=4.,h=1.5,p=.7),"Original fan screw","Phillips #0",nm,3,3,"fan to metal shield"),
 ("drive_mounts",hw("dampers"),"Rubber drive mounts",org,"≈ 9 mm wide, 6 mm high",4,4,"hold the disc drive and absorb vibration"),
 ("screw_board",screw(4,d=2.2,head=4.,h=1.5,p=.7),"Original motherboard screw","Phillips #0",nm,7,7,"motherboard to base"),
 ("screw_psu",screw(8,d=2.2,head=4.5,h=1.7,p=.7),"Original power supply screw",org,nm,1,1,"power supply to base")]
TOP,HBUY,HOWN,HEAD,END=("# Parts that are not 3D printed\n\n[Back to the project](README.md)\n\nEverything you need besides the printed parts. The pictures are drawings made for this project, not photos: use them to recognise the part, and use the size column to buy it. Pictures are not to scale with each other.\n\n**Normal** is the case alone. **With drive** is the [version with the hard drive bay](hdd_version/README.md).",
 "## To buy",
 "## To take from your PS2\nSizes marked ≈ come from photos, not calipers. The screws without a size are used as they are.",
 "| Picture | Name | Model | Size | Normal | With drive | Used for |",
 "## Tools and supplies\n- Phillips #0 screwdriver (electronics) and #1 (case and M3 screws). The shaft of the #1 must be 6 mm or thinner.\n- Plastic spudger or guitar pick, tweezers.\n- 2 mm and 2.5 mm drill bits, turned by hand, to clean tight holes.\n- Glue: a drop for the hinge rod. Epoxy, if your case is printed in pieces.\n- Sandpaper, 220 and 400 grit. Double-sided tape, in case a square cover is loose.\n- File or cutting pliers, for the steel rod.\n- Drive version only: soldering iron, solder, flux, wire stripper, multimeter and one small cable tie.\n\nStainless, zinc plated and black screws all work.\n")
if __name__=="__main__":
    [f.unlink() for f in (R/"images/parts").glob("*.png")]
    for r in BUY+OWN: shot(r[0],r[1],*((25,38) if r[0] in("motherboard","power_supply","disc_drive","shield","drive","fan","drive_mounts") else (155,30) if r[0]=="adapter" else (-35,32)))
    row=lambda r:f"| <img src=\"images/parts/{r[0]}.png\" width=\"180\" alt=\"{r[2].replace(chr(34),'')}\"> | **{r[2]}** | {r[3]} | {r[4]} | {r[5] or '–'} | {r[6] or '–'} | {r[7]} |"
    (R/"PARTS.md").write_text("\n\n".join([TOP,*[h+"\n\n"+HEAD+"\n|---|---|---|---|---|---|---|\n"+"\n".join(map(row,t)) for h,t in((HBUY,BUY),(HOWN,OWN))],END]),encoding="utf-8")
    covers(M); print(len(BUY+OWN),"parts")
