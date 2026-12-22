"""Assembly interference, lid opening, latch, card doors, disc. Exits with an error if anything fails."""
import itertools,sys,json,numpy as np,manifold3d as m3
from model import load; import case as c; from parameters import P; from hardware import LENS_AT
W,M=load(); F=[]; bb=lambda m:(np.array(m.bounding_box()[:3]),np.array(m.bounding_box()[3:]))
def near(a,b): p,q=bb(a),bb(b); return bool((p[0]<q[1]).all() and (q[0]<p[1]).all())
vol=lambda a,b:(a^b).volume() if near(a,b) else 0.
def hit(t,a,b,n1,n2):
    v=vol(a,b)
    if v>.05: l,h=bb(a^b); F.append(f"{t}: {n1} x {n2} {v:.2f} mm3 {l.round(1).tolist()} {h.round(1).tolist()}")
SELF={("screws_case","upper_shell"),("screws_bracket","upper_shell"),("screw_lid_switch","disc_lid"),("screws_hdd_long","upper_shell"),("screws_hdd_lip","base"),("screws_support","upper_shell"),("screws_hdd_drive","hw_hdd")}
for n in M:
    if not n.startswith("hw_") and not n.startswith(("screw","paint")) and n!="hinge_pins":
        k=W[n].solids().size(); ok=all(s.isValid() for s in W[n].solids().vals())
        if k!=1 or not ok: F.append(f"{n}: {k} solids {[round(s.Volume(),1) for s in W[n].solids().vals()]} valid={ok}")
for a,b in itertools.combinations(M,2):
    if a=="base" and b[:10]=="foot_cover" and vol(M[a],M[b])<.15: continue        # press-fit ribs of the feet, on purpose
    if {a,b} in({"hdd_body","screws_hdd_long"},{"support_1","screws_support"},{"support_2","screws_support"}) and vol(M[a],M[b])<3.1: continue   # .3 mm printed skin that the screw breaks, on purpose
    if a[:3]==b[:3]=="hw_" or (b,a) in SELF or (a,b) in SELF or "hw_disc" in(a,b) and "hw_spindle" in(a,b): continue
    hit("assembled",M[a],M[b],a,b)
rot=lambda m,t,y,z:m.translate((0,-y,-z)).rotate((-t,0,0)).translate((0,y,z))
G=["disc_lid","screw_lid_switch"]; pr=M["lid_latch"].translate((0,1.6,0)); stop=None
for t in [*np.arange(0,8,.5),*np.arange(8,100,3.)]:
    for g in G:
        m=rot(M[g],float(t),c.HY,c.HZ)
        for n in M:
            if n in G or n=="hinge_pins" or (n=="lid_latch" and t==0): continue
            if n=="upper_shell" and t>90:
                if vol(m,M[n])>.05: stop=stop or float(t); 
                continue
            hit(f"lid {t:.1f} deg",m,pr if n=="lid_latch" else M[n],g,n)
m=rot(M["disc_lid"],103,c.HY,c.HZ); L=m.to_mesh(); 
if vol(m,M["upper_shell"])<=.05: F.append("lid has no stop up to 103 deg")
lock=max(vol(rot(M["disc_lid"],t,c.HY,c.HZ),M["lid_latch"]) for t in(.3,.6,1.)); 
if lock<1: F.append(f"latch does not hold ({lock:.2f})")
for n in M:
    if n not in("lid_latch",): hit("latch pressed",pr,M[n],"lid_latch",n)
for i in(1,2):
    for t in range(0,91,6):
        d=rot(M[f"mc_door_{i}"],-float(t),*c.DAX)
        for n in("upper_shell","hw_ctrl_block","base","latch_bracket"): hit(f"door {t} deg",d,M[n],f"mc_door_{i}",n)
ax,rd=1.2,1.1; env=m3.Manifold.cylinder(1.2+2*ax,60+rd,60+rd,200).translate((*P.disc_center,P.disc_seat_z-ax))-m3.Manifold.cylinder(40,22,22).translate((*P.disc_center,0))
for n in M:
    if n not in("hw_disc","hw_spindle","hw_lens_carriage"): hit("disc spinning",env,M[n],"disc+margin",n)
    if n in("upper_shell","base"): [hit(f"lens {dy}",M["hw_lens_carriage"].translate((0,dy,0)),M[n],"lens",n) for dy in np.linspace(21.5-LENS_AT,58-LENS_AT,10).round(1)]
    if n=="upper_shell": hit("remove disc",m3.Manifold.cylinder(30,60.3,60.3,200).translate((*P.disc_center,14.7)),M[n],"disc",n)
b=np.array([bb(M[n]) for n in("base","upper_shell","disc_lid")]); print("outer size",(b[:,1].max(0)-b[:,0].min(0)).round(2),"latch",round(lock,1),"stop near",stop)
print("minimum closed lid/shell gap %.2f"%M["disc_lid"].min_gap(M["upper_shell"],2)); print("FAILURES",len(F)); print("\n".join(F[:70])); sys.exit(bool(F))
