"""Pecas divididas: soma dos volumes, encaixe sem bater, dentes com material e emendas longe dos parafusos."""
import itertools,numpy as np
from build import *
from build import _mani
W,_=load(); bad=0; V={n:_mani(W[n]) for n in("base","carcaca_superior","tampa_disco")}
for n,c,l in(("base",3,2),("carcaca_superior",3,2),("tampa_disco",3,2),("base",2,2),("carcaca_superior",2,2),("tampa_disco",1,2),("base",2,1),("carcaca_superior",2,1)):
    q=pedacos(n,V[n],c,l); t=sum(m.volume() for m in q.values()); bate=max([(a^b).volume() for a,b in itertools.combinations(q.values(),2)] or [0]); ok=bate<.01 and t/V[n].volume()>.985; bad+=not ok; print("OK  " if ok else "RUIM",n,f"{c}x{l}",len(q),"pedacos | volume %.1f%% | batida %.3f mm3"%(100*t/V[n].volume(),bate))
for n in V:
    for e,c,ds in(("x",XM,DENTES[n][0]),("y",YM,DENTES[n][1]),("e",36.2 if n=="base" else 34.05,() if n=="tampa_disco" else (-5,32,58) if n=="base" else (-30,2,45,78))):
        if not ds: continue
        v=[]
        for t in ds:
            b=(c+.2,c+3.8,t-3,t+3) if e!="y" else (t-3,t+3,c+.2,c+3.8); v.append(round((V[n]^_mani(box(*b,-50,50))).volume()/21.6,1))
        print(n,"linha",e,"espessura media em cada dente (mm):",dict(zip(ds,v)))
        # cada pedaco precisa de um dente >=0,9 mm; os mais finos (>=0,6) so alinham, a cola e que segura
        g={}; [g.setdefault((t>34)+(t>XM) if e=="y" else t>YM,[]).append(w) for t,w in zip(ds,v)]
        if min(v)<.6 or min(map(max,g.values()))<.9: bad+=1; print("   DENTE FRACO")
pts=P.pcb_screws+P.pcb_pins+P.dampers+P.case_screws+[P.psu_screw]
print("menor distancia de um poste ate a emenda: x=100 %.1f | y=20 %.1f | x=36 %.1f"%(min(abs(a-XM) for a,_ in pts),min(abs(b-YM) for _,b in pts),min(abs(a-36.2) for a,_ in pts))); print("FALHAS",bad)
