"""Compartimento do disco: cotas tiradas da foto do usuario (500x281 px, console aberto, visto de cima). Precisao ~1 px = 0,6 mm."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
X0,X1,Y0,Y1,ZT,ZB1,XS,DK=-62.05,167.95,-58.5,93.5,21.65,15.45,34.1,19.3
A=[((X0,Y1,ZT),(107.5,64)),((XS,Y1,ZT),(231,65)),((XS,Y0,ZT),(216,261)),((X0,Y0,ZT),(46.5,256.5)),((X1,Y0,ZB1),(453.5,269.5)),((38.45,Y0,ZB1),(224,263)),((59.8,Y0,ZB1),(262,264)),((162.55,Y0,ZB1),(443,267.5))]
def proj(c,X): q=R.from_rotvec(c[:3]).apply(np.atleast_2d(np.array(X,float))-[50,17,20])+[c[3],c[4],c[5]*100]; return q[:,:2]/q[:,2:]*c[6]*1000+[250,140.5]
P3,UV=np.array([a for a,_ in A]),np.array([b for _,b in A],float)
def edge(c): a,b=proj(c,[(X1,Y0,ZB1),(X1,Y1,ZB1)]); t=(b-a)/np.linalg.norm(b-a); return [float(t[0]*(p[1]-a[1])-t[1]*(p[0]-a[0])) for p in((405,73),(420,130))]
best=min((least_squares(lambda c:np.r_[(proj(c,P3)-UV).ravel(),edge(c),(c[6]-.6)/.5],[np.pi-t,0,0,0,0,f*6,f],x_scale="jac",max_nfev=500) for t in(.3,.6,.9) for f in(.4,.8,1.5)),key=lambda s:s.cost); c=best.x
def at(uv,z): return least_squares(lambda p:proj(c,(*p,z))[0]-uv,[100,10]).x.round(1).tolist()
def circ(pts): p=np.array(pts); s=np.linalg.lstsq(np.c_[2*p,np.ones(len(p))],(p**2).sum(1),rcond=None)[0]; return s[:2].round(1).tolist(),round(float(np.sqrt(s[2]+s[:2]@s[:2])),1)
if __name__=="__main__":
    print("rms px",np.sqrt(((proj(c,P3)-UV)**2).sum(1).mean()).round(2),"f",c[6].round(2),(proj(c,P3)-UV).round(1).tolist())
    for z in(10.6,11.8,13.,15.,DK):
        print("z",z,"arco poco",circ([at(p,z) for p in((282,247),(300,254),(320,258),(340,258),(360,255),(380,248),(392,241))]),"furo",circ([at(p,z) for p in((300,169),(308,179),(317,185),(326,186),(336,184),(343,178),(347,170))]))
    zf=11.8
    for n,z,pts in(("circulo esq",zf,[(240,198),(250,190),(262,187.5),(275,192),(285,204),(286,213),(280,226),(271,236)]),("circulo dir",zf,[(371,213),(374,202),(382,193),(391,191),(403,194),(416,201),(376,226),(390,238)])): print(n,circ([at(p,z) for p in pts]))
    for n,z,pts in(("fenda",zf,[(294,80),(340,80),(342,98),(303,99),(305,151),(298,163),(341,100),(345,140)]),("canto esq",DK,[(231,175),(238,198),(232,232),(240,238),(270,238)]),("canto dir",DK,[(421,177),(424,200),(431,236),(424,241),(394,240)]),("fundo canto",zf,[(238.5,200),(238,235),(414,203),(419,238)]),
      ("etiqueta",zf,[(293,222),(366,224),(367,239),(294,238)]),("tras fundo",zf,[(240,101),(270,101),(284,98),(292,91),(343,95),(362,102),(398,102)]),("esq dentes",DK,[(240,132),(233,152)]),("dir dentes",DK,[(403,130),(414,156)]),
      ("deck",DK,[(264,249),(273,258),(285,247),(285,258),(381,251),(391,259),(402,250),(404,260),(431,244),(440,252),(220,258),(448,261),(222,236)]),("moldura",DK,[(240,70),(232,100),(398,72)])): print(n,"z",z,[at(p,z) for p in pts])
