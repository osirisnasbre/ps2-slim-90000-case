"""Escala da placa-mae pelos pinos dos chips (norma JEDEC: 0,5 / 0,4 / 0,65 / 0,635 mm), em 2 fotos de topo do acervo
github.com/atherismods/PS2-Motherboard-Photos (GH-070-42 e GH-072-42). Medidas em pixels feitas no navegador, sub-pixel.
Modelo da foto: escala + inclinacao (2) + distorcao radial k1, so com as reguas; os furos NAO entram no ajuste."""
import numpy as np
from scipy.optimize import least_squares
from parameters import P
MM=dict(q=.5,a=.5,v=.4,t=.65,m=.635)
F={"GH-072":dict(c=(2826,2188),
 r=[["qR",14.7,5277,2254,1],["qL",14.69,4425,2254,1],["qT",14.72,4862,1818,0],["qB",14.72,4862,2674,0],["aR",14.69,4257,1270,1],["aL",14.71,4035,1270,1],["aT",14.73,4144,1166,0],["aB",14.75,4144,1382,0],["vT",11.69,5118,528,0],["vB",11.65,5118,745,0],["vL",11.66,4998,637,1],["vR",11.62,5237,637,1],["mT",18.81,5093,3047,0],["mB",18.76,5093,3278,0],["tT",19.15,3822,1802,0],["tB",19.1,3822,1951,0]],
 h=dict(S1=(1979.56,679.28),S2=(5469.55,663.93),S3=(3907.4,1589.05),S4=(1997.97,2769.95),S5=(4385.65,2896),S6=(5478.3,2859.2),S7=(3196.22,3346.03),gnd=(3931.27,718.37),frente=(3824.99,3817.57),pino=(5478.52,3812.9),grande=(4104.04,2879.28))),
 "GH-070":dict(c=(2818,2231),
 r=[["qR",14.69,5129,2298,1],["qL",14.67,4272,2298,1],["qT",14.75,4726,1871,0],["qB",14.71,4726,2725,0],["aR",14.68,3953,1193,1],["aL",14.68,3736,1193,1],["aT",14.67,3850,1083,0],["aB",14.7,3850,1303,0],["vL",11.66,4764,839,1],["vR",11.64,4980,839,1],["vT",11.63,4869,722,0],["vB",11.56,4869,975,0],["mT",18.81,5084,3153,0],["mB",18.76,5084,3386,0],["tT",19.05,3686,1952,0],["tB",19.06,3686,2115,0]],
 h=dict(S1=(1983.45,788.23),S4=(1997.65,2881.09),gnd=(3931.45,834.62),frente=(3829.61,3933.45),RR=(5468.65,365.64),RF1=(5482.23,3724.03),RF2=(5479.3,3925.88),grande=(4109.21,3004.3)))}
def to(p,uv,c):                                    # pixel -> mm (y para tras)
    n=(np.asarray(uv,float)-c)/3000; r2=(n**2).sum(-1,keepdims=True); n=n*(1+p[3]*r2); return n/(p[0]*(1+n@np.array(p[1:3])))[...,None]*[1,-1]*100
def fit(f,drop=()):
    R=[r for r in f["r"] if r[0][0] not in drop]
    def res(p):
        o=[]
        for n,px,u,v,vert in R:
            d=np.array([0,px*5]) if vert else np.array([px*5,0]); a,b=to(p,[np.array([u,v])-d,np.array([u,v])+d],f["c"]); o.append((np.linalg.norm(a-b)/(10*MM[n[0]])-1)/.003)
        return np.r_[o,p[1]/.03,p[2]/.03,p[3]/.02]
    return least_squares(res,[1.02,0,0,0]),len(R)
def rigid(a,b): ca,cb=a.mean(0),b.mean(0); U,_,V=np.linalg.svd((a-ca).T@(b-cb)); return lambda x:(x-ca)@(U@V)+cb
G=dict(zip("S1 S2 S3 S4 S5 S6 S7".split(),P.pcb_screws),gnd=P.gnd_hole,pino=P.pcb_pins[0])
D=lambda h,a,b:float(np.linalg.norm(h[a]-h[b]))
if __name__=="__main__":
    out={}
    for k,f in F.items():
        s,n=fit(f); e=s.fun[:n]*.3; H={i:to(s.x,np.array([v]),f["c"])[0] for i,v in f["h"].items()}; out[k]=H
        alt=[{i:to(fit(f,d)[0].x,np.array([v]),f["c"])[0] for i,v in f["h"].items()} for d in ("v","m","t","a","q")]
        print(k,"parametros",s.x.round(4),"reguas: residuo rms %.2f%%"%np.sqrt((e**2).mean()))
        for a,b in (("S1","S4"),("S4","gnd"),("S1","gnd"),("S4","frente"),("gnd","frente"),("S4","grande")): print(f"  {a}-{b}: {D(H,a,b):7.2f}  (sem um tipo de chip: {min(D(x,a,b) for x in alt):.2f} a {max(D(x,a,b) for x in alt):.2f})")
    H=out["GH-072"]; n=[i for i in H if i in G]; A=np.array([H[i] for i in n]); B=np.array([G[i] for i in n]); T=rigid(A,B); O=T(H["S4"][None])[0]
    print("\nGH-072: medido na foto x modelo"); X=T(A)
    for i,x,g in zip(n,X,B): print(f"  {i:5s} {x.round(2)}  modelo {g.round(2)}  dif {(x-g).round(2)}")
    print("  rms %.2f mm; modelo/foto %.4f"%(np.sqrt(((X-B)**2).sum(1).mean()),np.mean([D(G if 0 else {k:np.array(v) for k,v in G.items()},a,b)/D(H,a,b) for a in n for b in n if a<b])))
