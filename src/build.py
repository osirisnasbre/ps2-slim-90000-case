"""python build.py  -> STL, 3MF, STEP and plate drawings in ../  (run check.py first)"""
import pathlib,zipfile,json,shutil,numpy as np,cadquery as cq,manifold3d as m3
from model import load,mani as _mani,HDD,ROOT; import case as c; from case import P; from util import *
R=ROOT; U,D,FR=("X",180),None,("X",90)
O=dict(base=(D,1),upper_shell=(U,1),disc_lid=(U,1),mc_door_1=(FR,1),mc_door_2=(FR,1),eject_button=(FR,1),power_reset_button=(FR,1),lid_latch=(U,1),latch_bracket=(U,1),ir_window=(FR,1))
HB=("hdd_body","hdd_drawer"); TW=("support_1","support_2")
if HDD: O.update({n:(D,1) for n in HB+TW})
def mani(w): m=_mani(w); b=m.bounding_box(); return m.translate((-b[0],-b[1],-b[2]))   # sit on the bed, using the mesh
def orient(w,o):
    if o: w=w.rotate((0,0,0),(1,0,0) if o[0]=="X" else (0,1,0),o[1])
    b=cq.Compound.makeCompound(w.vals()).BoundingBox(); return w.translate((-b.xmin,-b.ymin,-b.zmin))
def mesh(m): e=m.to_mesh(); return np.asarray(e.vert_properties)[:,:3],np.asarray(e.tri_verts)
def stl(p,m):
    v,f=mesh(m); t=v[f]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    r=np.zeros(len(f),np.dtype([("n","<3f4"),("v","<9f4"),("a","<u2")])); r["n"]=n; r["v"]=t.reshape(-1,9); p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b"PS2 Slim 90000 replica, mm".ljust(80)+np.uint32(len(f)).tobytes()+r.tobytes())
def mf(p,items):
    o=[];b=[]
    for i,(n,m,x,y) in enumerate(items,1):
        v,f=mesh(m); o.append(f'<object id="{i}" type="model" name="{n}"><mesh><vertices>'+"".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>'%tuple(a) for a in v)+"</vertices><triangles>"+"".join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(a) for a in f)+"</triangles></mesh></object>"); b.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x:.3f} {y:.3f} 0"/>')
    p.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(p,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels",'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model",'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+"".join(o)+"</resources><build>"+"".join(b)+"</build></model>")
def pack(items,bed,gap=12.,mg=8.):
    """rows, deepest first, centred on the bed. The wide gap leaves room for a 5 mm brim around every part."""
    bx,by=bed; rows=[[]]; w=0
    for n,m in sorted(items,key=lambda i:(-round(i[1].bounding_box()[4]),i[0])):
        b=m.bounding_box(); assert b[3]<=bx-10 and b[4]<=by-10,(n,b,bed)
        if rows[-1] and w+b[3]>bx-2*mg: rows.append([]); w=0
        rows[-1].append((n,m,b[3],b[4])); w+=b[3]+gap
    H=[max(r[3] for r in q) for q in rows]; y=(by-sum(H)-gap*(len(rows)-1))/2; assert y>=5,("bed full",bed); out=[]
    for q,h in zip(rows,H):
        x=(bx-sum(r[2] for r in q)-gap*(len(q)-1))/2
        for n,m,a,d in q: out.append((n,m,x,y+(h-d)/2)); x+=a+gap
        y+=h+gap
    return out
LABEL=dict(base="Bottom shell",upper_shell="Upper shell",disc_lid="Disc lid",mc_door_1="Card door 1",mc_door_2="Card door 2",eject_button="Eject button",power_reset_button="Power/reset",lid_latch="Latch",latch_bracket="Latch bracket",ir_window="Window",fit_template="Fit template",hole_coupon="Hole coupon",hdd_body="Drive bay",hdd_drawer="Drawer",support_1="Support",support_2="Support")
def draw_plates(p,bed,plates):
    """drawing of the plates seen from above (front of the printer at the bottom)"""
    from PIL import Image,ImageDraw,ImageFont
    f=lambda s:ImageFont.truetype("DejaVuSans.ttf",s); bx,by=bed; k=600/max(bed); w0,h0=bx*k,by*k; C=3 if len(plates)<9 else 5; rows=-(-len(plates)//C); I=Image.new("RGB",(C*660+20,rows*750+20),"white"); d=ImageDraw.Draw(I)
    for i,(file,title,sup,items) in enumerate(plates):
        ox,oy=30+i%C*660,90+i//C*750; d.text((ox,oy-68),f"{i+1}. {title}",font=f(27),fill="#111"); d.text((ox,oy-32),sup,font=f(19),fill="#b34700" if sup.startswith("With") else "#2d6a2d"); d.rectangle((ox,oy,ox+w0,oy+h0),fill="#f1f2f4",outline="#777",width=2)
        for g in range(50,bx,50): d.line((ox+g*k,oy,ox+g*k,oy+h0),fill="#dcdfe3")
        for g in range(50,by,50): d.line((ox,oy+h0-g*k,ox+w0,oy+h0-g*k),fill="#dcdfe3")
        for n,m,x,y in items:
            P_=[np.asarray(q) for q in m.project().to_polygons()]; ar=lambda q:np.dot(q[:,0],np.roll(q[:,1],-1))-np.dot(q[:,1],np.roll(q[:,0],-1))
            for q in sorted(P_,key=lambda q:-abs(ar(q))): d.polygon([(ox+(x+a)*k,oy+h0-(y+b)*k) for a,b in q],fill="#4d7ea8" if ar(q)>0 else "#f1f2f4")
        for n,m,x,y in items:
            b=m.bounding_box(); t="spare" if "_spare" in n else LABEL.get(n) or (n[1:] if n[0]=="=" else None) or (n.split("_")[1].replace("mm","") if n[:4]=="ring" else n.split("_")[-1])
            if t:
                big_=max(b[3],b[4])>90; F=f(20 if big_ else 13); w=d.textlength(t,font=F); cx,cy=ox+(x+b[3]/2)*k,oy+h0-(y+b[4]/2)*k; ty=cy-12 if big_ else cy+b[4]/2*k+3; d.rectangle((cx-w/2-4,ty-1,cx+w/2+4,ty+(25 if big_ else 17)),fill="white"); d.text((cx-w/2,ty),t,font=F,fill="#111")
        d.text((ox,oy+h0+6),f"front of the printer   |   {file}",font=f(17),fill="#555")
    I.save(p)
def left(up,g=0.):
    xs=34.05 if up else 36.2; p=[(-99,-99),(36.2+g,-99),(36.2+g,-51.58)]+([(xs+g,-51.58)] if up else [])
    for y in((-30,2,45,78) if up else(-5,32,58)): p+=[(xs+g,y-3-g),(xs+4+g,y-4.5-g),(xs+4+g,y+4.5+g),(xs+g,y+3+g)]
    return prism(p+[(xs+g,199),(-99,199)],-50,50)
def cut_half(axis,c,teeth,g=0.):
    """everything before the line x=c or y=c, with 4 mm dovetails at `teeth`"""
    p=[(-99,-99),(c+g,-99)]
    for t in teeth: p+=[(c+g,t-3-g),(c+4+g,t-4.5-g),(c+4+g,t+4.5+g),(c+g,t+3+g)]
    p+=[(c+g,199),(-99,199)]
    if axis=="y": p=[(b,a) for a,b in p][::-1]
    return m3.Manifold.extrude(m3.CrossSection([p]),100).translate((0,0,-50))
XM,YM=100.,20.         # extra split lines: away from posts and screws
TEETH=dict(base=((-30,2,50,75),(-45,-25,12,60,82,120,140)),upper_shell=((-35,-13),(-45,-20,10,55,70,134,151)),disc_lid=((-35,-10,50,75),(50,76,124,150)),fit_template=((-30,2,50,75),(-45,-25,12,60,82,120,138)))
def split_part(n,m,cols,rows_):
    """split a part (in assembly position): cols 1/2/3, rows 1/2 -> {suffix: mesh}"""
    dx,dy=TEETH[n]; q={"":m}
    if n!="disc_lid" and cols>1:
        up=n=="upper_shell"; a,b=[_mani(left(up,g)) for g in(0,.12)] if n!="fit_template" else [cut_half("x",36.2,(-5,32,58),g) for g in(0,.12)]; q={"left":m^a,"right":m-b}
    if cols>2:
        k="right" if "right" in q else ""; r=q.pop(k); q["middle" if k else "left"]=r^cut_half("x",XM,dx); q["right"]=r-cut_half("x",XM,dx,.12)
    if rows_>1: q={(k+" "+f).strip():v for k,w in q.items() for f,v in(("front",w^cut_half("y",YM,dy)),("back",w-cut_half("y",YM,dy,.12)))}
    out={}
    for k,w in q.items():
        c=sorted(w.decompose(),key=lambda x:-x.volume()); assert all(x.volume()<5 for x in c[1:]),(n,k,[round(x.volume(),1) for x in c]); out[k]=c[0]
    return out
def big(w): s=sorted(w.solids().vals(),key=lambda s:-s.Volume()); assert all(q.Volume()<5 for q in s[1:]),[q.Volume() for q in s]; return cq.Workplane(obj=s[0])
def template(base,lines=()):
    """fit template: open floor + every post, to check the board/PSU/drive before printing the whole base."""
    b=base.intersect(box(-59.5,147.2,-50.6,90.6,-5.0,30)).cut(box(-59.5,147.2,-50.6,90.6,-5.1,-3.9).cut(box(-59,147,-50,90,-9,9))); pts=P.pcb_screws+P.pcb_pins+P.dampers+P.case_screws+[P.psu_screw]
    h=[box(x,x+17,y,y+17,-9,40) for x in range(-55,140,22) for y in range(-46,80,22) if all(not(x-6<a<x+23 and y-6<q<y+23) for a,q in pts) and all(not(a-9<(x if e=="x" else y)+8.5<a+9+5) for e,a in lines)]
    return big(b.cut(compound(h)))
def coupon():
    k=box(0,66,0,22,0,8)
    for i,d in enumerate((1.6,1.7,1.8,1.9,2.0,2.1)): k=k.cut(cyl(6+10.5*i,6,1,9,d/2))
    for i,d in enumerate((2.2,2.3,2.4,2.5,2.6,2.7)): k=k.cut(cyl(6+10.5*i,16,1,9,d/2))
    return k
if __name__=="__main__":
    W,_=load(); M={}
    for n,(o,_q) in O.items(): M[n]=mani(orient(W[n],o)); stl(R/f"STL/{n}.stl",M[n])
    small=[(n,M[n]) for n in O if n not in("base","upper_shell","disc_lid","ir_window")+HB]+[(n+"_spare",M[n]) for n in("eject_button","power_reset_button","lid_latch","latch_bracket")]
    for i in range(8):
        if i in(0,1,7) and HDD: continue                                                  # under the drive bay
        m=mani(orient(W[k] if (k:=f"foot_cover_{i+1}") in W else c.cover(i),D)); small.append((f"foot_cover_{i+1}",m)); stl(R/f"STL/foot_covers/foot_cover_{i+1}.stl",m)
    for h in(.5,1.0,1.5): stl(R/f"STL/ring_{h}mm_x4.stl",mani(orient(c.shim(0,h),D)))
    small+=[(f"ring_{h}mm_{i}",mani(orient(c.shim(0,h),D))) for h in(.5,1.0,1.5) for i in range(4)]
    T=mani(orient(template(W["base"]),D)); K=mani(coupon()); stl(R/"STL/test/fit_template.stl",T); stl(R/"STL/test/hole_coupon.stl",K)
    TD=template(W["base"],(("x",36.2),("x",XM),("y",YM)))                                # template kept solid along the split lines
    flip=lambda m,o:(lambda q:q.translate(tuple(-v for v in q.bounding_box()[:3])))(m.rotate((180,0,0)) if o else m)
    source=dict(base=(_mani(W["base"]),0),upper_shell=(_mani(W["upper_shell"]),1),disc_lid=(_mani(W["disc_lid"]),1),fit_template=(_mani(TD),0))
    shutil.rmtree(R/"STL/split",ignore_errors=True); S={}
    def div(n,c,l):
        if (n,c,l) not in S:
            S[n,c,l]={k:flip(m,source[n][1]) for k,m in split_part(n,source[n][0],c,l).items()}
            for k,m in S[n,c,l].items(): stl(R/f"STL/split/{n}_{c}x{l}/{(k or 'whole').replace(' ','_')}.stl",m)
        return S[n,c,l]
    shutil.rmtree(R/"3MF",ignore_errors=True)                                            # only files generated by this script
    for f in (R/"images").glob("plates_*.png"): f.unlink()
    (R/"images").mkdir(parents=True,exist_ok=True); cs,ss="With supports","No supports"; J=[("ir_window",M["ir_window"]),("ir_window_spare",M["ir_window"])]; TITLE=dict(base="Bottom shell",upper_shell="Upper shell",disc_lid="Disc lid",fit_template="Fit template"); FILE=dict(base="bottom",upper_shell="upper",disc_lid="lid",fit_template="test")
    # bed: (columns, rows) for each part; None = in one piece
    BEDS={(120,120):((3,2),(3,2),(3,2),(3,2)),(150,150):((2,2),(2,2),(1,2),(2,2)),(180,180):((2,1),(2,1),None,(2,1)),(220,220):((2,1),(2,1),None,None),(250,210):(None,)*4,(256,256):(None,)*4,(300,300):(None,)*4,(350,350):(None,)*4,(400,400):(None,)*4}
    for bed,(db,dc,dt,dg) in BEDS.items():
        G=[]; bed_name=f"{bed[0]}x{bed[1]}"
        def add(n,d,sup):
            if d is None: G.append((FILE[n],TITLE[n],sup(""),[(n,M[n])])); return
            for k,m in div(n,*d).items(): G.append((FILE[n]+"_"+k.replace(" ","_"),f"{TITLE[n]}, {k}",sup(k),[("="+k,m)]))
        if dg is None: G.append(("test","Fit template and coupon (print first)",ss,[("fit_template",T),("hole_coupon",K)]))
        else: add("fit_template",dg,lambda k:ss); G.append(("test_coupon","Hole coupon",ss,[("hole_coupon",K)]))
        add("base",db,lambda k:ss if "left" in k or "middle" in k else cs); add("upper_shell",dc,lambda k:cs if not k or "left" in k else cs+" and a raft"); add("disc_lid",dt,lambda k:ss)
        if HDD:
            for n in HB:
                t=dict(hdd_body="Drive bay",hdd_drawer="Drive drawer")[n]; u=cs if n=="hdd_body" else ss; q={"":M[n]}
                if M[n].bounding_box()[4]>bed[1]-10:
                    k=(24 if n=="hdd_body" else 8)+52.3; z=lambda m:m.translate(tuple(-v for v in m.bounding_box()[:3])); ts=(18,48,82) if n=="hdd_body" else (18,41,66)
                    q=dict(front=z(M[n]^cut_half("y",k,ts)),back=z(M[n]-cut_half("y",k,ts,.12)))
                    for e,m in q.items(): stl(R/f"STL/split/{n}_1x2/{e}.stl",m); S[n,1,2]=q
                for e,m in q.items(): G.append((n+("_"+e if e else ""),t+(", "+e if e else ""),u,[("="+e if e else n,m)]))
        todo=list(small); batch=0                                                       # small parts: as many plates as needed
        while todo:
            for q in range(len(todo),0,-1):
                try: pack(todo[:q],bed); break
                except AssertionError: pass
            batch+=1; G.append((f"small_parts_{batch}" if batch>1 or q<len(todo) else "small_parts","Small parts (with a 5 mm brim)",ss,todo[:q])); todo=todo[q:]
        G.append(("ir_window","Remote window (translucent)",ss,J))
        Q=[(f"{i:02d}_{a}.3mf",t,u,pack(it,bed)) for i,(a,t,u,it) in enumerate(G,1)]
        for a,t,u,it in Q: mf(R/f"3MF/bed_{bed_name}/{a}",it)
        draw_plates(R/f"images/plates_{bed_name}.png",bed,Q); print(bed_name,len(Q),"plates")
    (R/"STEP").mkdir(parents=True,exist_ok=True)
    for n in O: cq.exporters.export(W[n],str(R/f"STEP/{n}.step"))
    A=cq.Assembly(name="PS2_90000_replica"+("_hdd" if HDD else ""))
    for n,w in W.items():
        if not n.startswith("hw_"): A.add(w,name=n)
    A.export(str(R/"STEP/assembly.step"))
    for n,m in {**M,"fit_template":T,**{f"{n} {c}x{l} {k}":m for (n,c,l),q in S.items() for k,m in q.items()}}.items(): b=m.bounding_box(); print(f"{n:22s} {b[3]:.1f} x {b[4]:.1f} x {b[5]:.1f} mm  {m.volume()/1e3:.1f} cm3")
