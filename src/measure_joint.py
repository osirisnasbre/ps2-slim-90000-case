"""Ajuste conjunto dos furos da placa GH-072: 3 fotos + reguas de norma. Da posicao e margem (1 sigma) de cada furo."""
import numpy as np
from scipy.optimize import least_squares
from measure_pitch import F,MM,G
# reguas extras na GH-072: distancia total em mm, 2 pontos em pixels, sigma relativo (USB-A: pinos externos 7,0; conector 2,0; SOP-8 1,27)
EX=[(7.,(3457,3780),205.1,0,.006),(7.,(4186,3780),203.7,0,.006),(10.,(4691,3644),290.5,0,.005),(3.81,(3295,1013),110.8,0,.01),(3.81,(3295,865),111.1,0,.01),(3.81,(2143,1827),110.3,1,.01),(3.81,(2269,1827),110.2,1,.01)]
# contorno e pinos USB da GH-072 em pixels
CT=dict(dir_tras=(5577,374),dir_frente=(5590,3898),esq_tras=(1880,256),dente=(1914,3343),r1=(681,3343),r2=(581,3519),r3=(301,3519),t1=(3938,251),t2=(4018,537),t3=(4280,673),t4=(4661,673),t5=(4661,376),usb1=(3457,3780),usb2=(4186,3780))
N=["S1","S2","S3","S4","S5","S6","S7","gnd","pino","frente","grande"]; I={n:i for i,n in enumerate(N)}
IFX=dict(S1=(586,335),S2=(1421,327),S3=(1049,550),S4=(591,835),S5=(1165,861),S6=(1431,853),S7=(882,972),gnd=(1053,347),pino=(1431,1081),frente=(1035,1082))   # foto iFixit, 1900 px
V=[(f["h"],f["r"],np.array(f["c"]),3000.,.0015) for f in F.values()]+[(IFX,[],np.array((950,712)),1000.,.0022)]
g0=np.array([G.get(n,(61.,-36.) if n=="frente" else (71.,-8.)) for n in N],float)
def cam(p):                                         # escala, giro, x, y, inclinacao(2): pixels quadrados, sem cisalhamento
    a,b=p[0],p[1]; return np.array([[a,b,p[2]],[b,-a,p[3]],[p[4],p[5],1.]])
def proj(p,X,c,L):
    q=np.c_[X/100,np.ones(len(X))]@cam(p).T; q=q[:,:2]/q[:,2:]; r2=(q**2).sum(1,keepdims=True); return c+L*q*(1+p[6]*r2)
def inv(p,uv,c,L):
    q=(np.asarray(uv,float)-c)/L; u=q.copy()
    for _ in range(12): u=q/(1+p[6]*(u**2).sum(1,keepdims=True))
    X=np.c_[u,np.ones(len(u))]@np.linalg.inv(cam(p)).T; return X[:,:2]/X[:,2:]*100
def res(z,col=True,drop=()):
    X=z[:22].reshape(-1,2); o=[X[3]/.01,[(X[0,0])/(.1 if col else .01)]]      # origem S4; coluna S1-S4 define o eixo Y
    if col: o.append(np.array([X[1,0]-X[5,0],X[8,0]-X[5,0]])/.1)               # S2, S6 e pino na mesma coluna (projeto de placa)
    for k,(h,R,c,L,s) in enumerate(V):
        p=z[22+7*k:29+7*k]; n=[i for i in h if i in I]
        o.append(((proj(p,X[[I[i] for i in n]],c,L)-np.array([h[i] for i in n]))/(s*L)).ravel()); o.append([p[6]/.02,p[4]/.05,p[5]/.05])
        for a,px,u,v,vert in R:
            if a[0] in drop: continue
            d=np.array([0,px*5]) if vert else np.array([px*5,0]); q=inv(p,np.array([[u,v]-d,[u,v]+d]),c,L); o.append([(np.linalg.norm(q[0]-q[1])/(10*MM[a[0]])-1)/.003])
    p=z[22:29]; _,_,c,L,_=V[0]
    for mm,m,px,v,sg in EX: d=np.array([0,px/2]) if v else np.array([px/2,0]); q=inv(p,np.array([m-d,m+d]),c,L); o.append([(np.linalg.norm(q[0]-q[1])/mm-1)/sg])
    return np.concatenate([np.ravel(i) for i in o])
def ini(X,uv):
    A=[];b=[]
    for (x,y),(u,v) in zip(X/100,uv): A+=[[x,y,1,0],[-y,x,0,1]]; b+=[u,v]
    return np.r_[np.linalg.lstsq(np.array(A),np.array(b),rcond=None)[0],0,0,0]
def solve(z0=None,**k):
    if z0 is not None: return least_squares(res,z0,kwargs=k,x_scale='jac',max_nfev=12)
    z=[g0.ravel()]
    for h,R,c,L,s in V: n=[i for i in h if i in I]; z.append(ini(g0[[I[i] for i in n]],(np.array([h[i] for i in n])-c)/L))
    return least_squares(res,np.concatenate(z),kwargs=k,x_scale="jac",max_nfev=40)
if __name__=="__main__":
    s=solve(); X=s.x[:22].reshape(-1,2); dof=len(s.fun)-len(s.x); q=2*s.cost/dof; C=np.linalg.inv(s.jac.T@s.jac)*max(q,1); sd=np.sqrt(np.diag(C))[:22].reshape(-1,2)
    alt=[solve(s.x,**k).x[:22].reshape(-1,2) for k in (dict(col=False),dict(drop="v"),dict(drop="m"),dict(drop="t"),dict(drop="a"),dict(drop="q"))]
    print("chi2/gl %.2f, %s, %d passos"%(q,s.status,s.nfev))
    for i,n in enumerate(N):
        r=np.ptp([X[i]]+[a[i] for a in alt],axis=0); m=np.array(G[n]) if n in G else None
        print(f"{n:7s} {X[i].round(2)}  +-{sd[i].round(2)}  varia {r.round(2)} trocando regua"+(f"  modelo {m.round(2)} dif {(X[i]-m).round(2)}" if m is not None else ""))
    Y=inv(s.x[22:29],np.array(list(CT.values())),V[0][2],V[0][3])
    for n,y in zip(CT,Y): print("  ",n,y.round(2))
