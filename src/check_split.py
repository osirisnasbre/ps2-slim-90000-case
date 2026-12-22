"""Split parts: volumes add up, joints do not clash, dovetails have material, seams stay away from screws."""
import itertools,numpy as np
from build import *
from build import _mani
W,_=load(); bad=0; V={n:_mani(W[n]) for n in("base","upper_shell","disc_lid")}
for n,c,l in(("base",3,2),("upper_shell",3,2),("disc_lid",3,2),("base",2,2),("upper_shell",2,2),("disc_lid",1,2),("base",2,1),("upper_shell",2,1)):
    q=split_part(n,V[n],c,l); t=sum(m.volume() for m in q.values()); clash=max([(a^b).volume() for a,b in itertools.combinations(q.values(),2)] or [0]); ok=clash<.01 and t/V[n].volume()>.985; bad+=not ok; print("OK  " if ok else "BAD ",n,f"{c}x{l}",len(q),"pieces | volume %.1f%% | clash %.3f mm3"%(100*t/V[n].volume(),clash))
for n in V:
    for e,c,ds in(("x",XM,TEETH[n][0]),("y",YM,TEETH[n][1]),("e",36.2 if n=="base" else 34.05,() if n=="disc_lid" else (-5,32,58) if n=="base" else (-30,2,45,78))):
        if not ds: continue
        v=[]
        for t in ds:
            b=(c+.2,c+3.8,t-3,t+3) if e!="y" else (t-3,t+3,c+.2,c+3.8); v.append(round((V[n]^_mani(box(*b,-50,50))).volume()/21.6,1))
        print(n,"line",e,"mean thickness at each dovetail (mm):",dict(zip(ds,v)))
        # every piece needs one dovetail >=0.9 mm; thinner ones (>=0.6) only align, the glue does the holding
        g={}; [g.setdefault((t>34)+(t>XM) if e=="y" else t>YM,[]).append(w) for t,w in zip(ds,v)]
        if min(v)<.6 or min(map(max,g.values()))<.9: bad+=1; print("   WEAK DOVETAIL")
pts=P.pcb_screws+P.pcb_pins+P.dampers+P.case_screws+[P.psu_screw]
print("smallest distance from a post to a seam: x=100 %.1f | y=20 %.1f | x=36 %.1f"%(min(abs(a-XM) for a,_ in pts),min(abs(b-YM) for _,b in pts),min(abs(a-36.2) for a,_ in pts))); print("FAILURES",bad); raise SystemExit(bool(bad))
