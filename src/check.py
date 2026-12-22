"""Interferencias da montagem, abertura da tampa, trava, porta MC, disco. Sai com erro se algo falhar."""
import itertools,sys,json,numpy as np,manifold3d as m3
from model import load; import case as c; from parameters import P
W,M=load(); F=[]; bb=lambda m:(np.array(m.bounding_box()[:3]),np.array(m.bounding_box()[3:]))
def near(a,b): p,q=bb(a),bb(b); return bool((p[0]<q[1]).all() and (q[0]<p[1]).all())
vol=lambda a,b:(a^b).volume() if near(a,b) else 0.
def hit(t,a,b,n1,n2):
    v=vol(a,b)
    if v>.05: l,h=bb(a^b); F.append(f"{t}: {n1} x {n2} {v:.2f} mm3 {l.round(1).tolist()} {h.round(1).tolist()}")
SELF={("paraf_gabinete","carcaca_superior"),("paraf_suporte","carcaca_superior"),("paraf_chave","tampa_disco")}
for n in M:
    if not n.startswith("hw_") and not n.startswith(("paraf","tinta")) and n!="eixos":
        k=W[n].solids().size(); ok=all(s.isValid() for s in W[n].solids().vals())
        if k!=1 or not ok: F.append(f"{n}: {k} solidos {[round(s.Volume(),1) for s in W[n].solids().vals()]} valido={ok}")
for a,b in itertools.combinations(M,2):
    if a=="base" and b[:8]=="tampinha" and vol(M[a],M[b])<.15: continue        # nervura de pressao dos pes, de proposito
    if a[:3]==b[:3]=="hw_" or (b,a) in SELF or (a,b) in SELF or "hw_disc" in(a,b) and "hw_spindle" in(a,b): continue
    hit("montado",M[a],M[b],a,b)
rot=lambda m,t,y,z:m.translate((0,-y,-z)).rotate((-t,0,0)).translate((0,y,z))
G=["tampa_disco","paraf_chave"]; pr=M["corredica_eject"].translate((0,1.6,0)); stop=None
for t in [*np.arange(0,8,.5),*np.arange(8,100,3.)]:
    for g in G:
        m=rot(M[g],float(t),c.HY,c.HZ)
        for n in M:
            if n in G or n=="eixos" or (n=="corredica_eject" and t==0): continue
            if n=="carcaca_superior" and t>90:
                if vol(m,M[n])>.05: stop=stop or float(t); 
                continue
            hit(f"tampa {t:.1f} graus",m,pr if n=="corredica_eject" else M[n],g,n)
m=rot(M["tampa_disco"],103,c.HY,c.HZ); L=m.to_mesh(); 
if vol(m,M["carcaca_superior"])<=.05: F.append("tampa sem batente ate 103 graus")
lock=max(vol(rot(M["tampa_disco"],t,c.HY,c.HZ),M["corredica_eject"]) for t in(.3,.6,1.)); 
if lock<1: F.append(f"trava nao segura ({lock:.2f})")
for n in M:
    if n not in("corredica_eject",): hit("trava apertada",pr,M[n],"corredica_eject",n)
for i in(1,2):
    for t in range(0,91,6):
        d=rot(M[f"porta_mc_{i}"],-float(t),*c.DAX)
        for n in("carcaca_superior","hw_ctrl_block","base","suporte_eject"): hit(f"porta {t} graus",d,M[n],f"porta_mc_{i}",n)
ax,rd=1.2,1.1; env=m3.Manifold.cylinder(1.2+2*ax,60+rd,60+rd,200).translate((*P.disc_center,P.disc_seat_z-ax))-m3.Manifold.cylinder(40,22,22).translate((*P.disc_center,0))
for n in M:
    if n not in("hw_disc","hw_spindle","hw_lens_carriage"): hit("disco girando",env,M[n],"disco+margem",n)
    if n in("carcaca_superior","base"): [hit(f"lente {dy}",M["hw_lens_carriage"].translate((0,dy,0)),M[n],"lente",n) for dy in range(-24,1,4)]
    if n=="carcaca_superior": hit("tirar disco",m3.Manifold.cylinder(30,60.3,60.3,200).translate((*P.disc_center,14.7)),M[n],"disco",n)
b=np.array([bb(M[n]) for n in("base","carcaca_superior","tampa_disco")]); print("externo",(b[:,1].max(0)-b[:,0].min(0)).round(2),"trava",round(lock,1),"batente perto de",stop)
print("folga minima tampa/carcaca fechada %.2f"%M["tampa_disco"].min_gap(M["carcaca_superior"],2)); print("FALHAS",len(F)); print("\n".join(F[:70])); sys.exit(bool(F))
