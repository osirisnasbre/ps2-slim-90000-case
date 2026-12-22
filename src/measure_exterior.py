"""Cotas externas do SCPH-90001: ajuste em bloco das 4 fotos (Wikimedia, dominio publico, Evan-Amos: Sony-PlayStation-2-90001-Console-{FL,FR,BL,BR}).
X 0..230 esq->dir, Y 0..152 frente->tras, Z 0..28 baixo->cima. Escala: dimensoes oficiais da Sony (priori +-0,5 mm em profundidade e altura)."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
W,H=4300,2500
# niveis incognitos: nome -> (chute, sigma da priori)
LV=dict(D=(152,.5),zt=(28,.3),z1=(25.6,3),r1t=(22,3),r1b=(19.5,3),r2t=(15.3,3),r2b=(12.6,3),zb=(0,.3),xbl=(.5,2),xbr=(212,3),yfb=(4,3),ybr=(151,3),xgr=(227.5,3),yg=(151,3))
L="zt z1 r1t r1b r2t r2b".split()
def col(x,y,us,ls=L): return [(u,(x,y,l)) for u,l in zip(us,ls) if u]
F4=["zt","z1","r1t","r2b"]
V={"FL":col(0,0,[(329,1150),(329,1171),(330,1221),(330,1319)],F4)+col(230,0,[(3166,1961),(3165,1991),(3160,2040),(3154,2136)],F4)+col(230,"D",[(4010,1012),(4012,1036),(4010,1085),(4009,1108),(4005,1155),(4004,1180)])+
        [((1278,272),(0,"D","zt")),((361,1424),("xbl","yfb","zb")),((2950,2176),("xbr","yfb","zb"))],
   "FR":col(0,0,[(1206,1955),(1209,1981),(1213,2030),(1214,2130)],F4)+col(0,"D",[(289,1005),(289,1024),(289,1072),(289,1094),(291,1143),(291,1165)])+col(230,0,[(3989,1168),(3989,1191),(3987,1241),(3984,1335)],F4)+
        [((2977,276),(230,"D","zt")),((1180,2235),("xbl","yfb","zb")),((300,1310),("xbl","ybr","zb")),((293,1173),("xbl","ybr","r2b")),((3725,1494),("xbr","yfb","zb"))],
   "BL":col(230,"D",[(1204,1935),(1205,1960),(1204,2010),(1205,2036),(1206,2082),(1206,2107)])+col(230,0,[(282,978),(283,1002),(285,1053),(288,1148)],F4)+col(0,"D",[(3977,1155),(3978,1173),(3977,1221),(3977,1246),(3975,1292),(3974,1320)])+
        [((2972,256),(0,0,"zt")),((3968,1458),("xbl","ybr","zb")),((3973,1325),("xbl","ybr","r2b")),((1435,2185),("xbr","ybr","zb")),((1232,1990),("xgr","yg","r1t"))],
   "BR":col(0,"D",[(3163,1940),(3162,1965),(3160,2015),(3159,2040),(3157,2087),(3156,2118)])+col(230,"D",[(340,1150),(341,1170),(339,1217),(339,1245),(338,1292),(338,1316)])+col(0,0,[(4014,985),(4014,1005),(4008,1055),(4003,1150)],F4)+
        [((1284,262),(230,0,"zt")),((3152,2252),("xbl","ybr","zb")),((556,1378),("xbr","ybr","r2b")),((558,1510),("xbr","ybr","zb")),((371,1220),("xgr","yg","r1t"))]}
N=list(LV); K=list(V); G0=np.array([LV[n][0] for n in N],float); GS=np.array([LV[n][1] for n in N])
def proj(c,g,X):   # c: rotvec3 t3 cx cy ; g: f(px/1e4), k1
    q=R.from_rotvec(c[:3]).apply(X)+c[3:6]; p=q[:,:2]/q[:,2:]; r2=(p**2).sum(1,keepdims=True)*100; return p*(1+g[1]*r2/100)*g[0]*1e4+[W/2+c[6]*100,H/2+c[7]*100]
def P3(x,k): d=dict(zip(N,x[-len(N):])); return np.array([[d.get(a,a) for a in p] for _,p in V[k]],float)
def split(x): return {k:x[8*i:8*i+8] for i,k in enumerate(K)},x[32:34]
UV={k:np.array([u for u,_ in V[k]],float) for k in K}
def res(x):
    C,g=split(x); return np.concatenate([((proj(C[k],g,P3(x,k))-UV[k])/2).ravel() for k in K]+[(x[-len(N):]-G0)/GS,[C[k][j]/3 for k in K for j in(6,7)],[g[1]/.3]])
def look(yaw,el,d):
    a,e=np.radians([yaw,el]); C=np.array([115,76,10])+d*np.array([np.cos(e)*np.sin(a),-np.cos(e)*np.cos(a),np.sin(e)]); z=(np.array([115,76,10])-C)/d; x=np.cross(z,[0,0,1]);x/=np.linalg.norm(x); m=np.array([x,np.cross(z,x),z]); return np.r_[R.from_matrix(m).as_rotvec(),-m@C,0,0]
def solve():
    best=None
    for f in(.8,1.6,3.):
        d=f*1e4/13; g=least_squares(res,np.r_[look(35,40,d),look(-35,40,d),look(145,40,d),look(-145,40,d),f,0,G0],x_scale="jac",loss="soft_l1",max_nfev=600)
        if best is None or g.cost<best.cost: best=g
    return best
def hit(c,g,uv,axis,val):
    X=least_squares(lambda q:proj(c,g,np.insert(q,axis,val)[None])[0]-uv,np.delete([115.,76.,14.],axis)).x; return np.insert(X,axis,val).round(2)
if __name__=="__main__":
    s=solve(); x=s.x; C,g=split(x); np.savez("cams.npz",x=x)
    J=np.linalg.pinv(s.jac.T@s.jac); sd=np.sqrt(np.diag(J))[-len(N):]
    for k in K:
        e=proj(C[k],g,P3(x,k))-UV[k]; print(k,"rms %.1f px"%np.sqrt((e**2).sum(1).mean()),"centro",C[k][6:].round(2)*100,"pior",[(V[k][i][1],e[i].round(0).tolist()) for i in np.argsort(-(e**2).sum(1))[:3]])
    print("f %.0f px k1 %.3f"%(g[0]*1e4,g[1])); print({n:(round(v,2),round(q,2)) for n,v,q in zip(N,x[-len(N):],sd)})
