"""Postes da base na foto iFixit aFaNXpKZCMUpVJFp (1900 px). Camera resolvida pelos furos da placa (measure_joint) e pela borda externa da base; cada ponto e lido na altura indicada."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R_
from parameters import P
U=[(586,335),(1421,327),(1049,550),(591,835),(1165,861),(1431,853),(882,972),(1053,347),(1431,1081),(1035,1082)]
X=np.array([(*q,0.6 if i<7 else 0.) for i,q in enumerate(P.pcb_screws+[P.gnd_hole]+P.pcb_pins+[P.pcb_front_hole])],float); U=np.array(U,float); c=np.array((950,712.5))
def pj(p,X): q=R_.from_rotvec(p[:3]).apply(X)+p[3:6]; return c+p[6]*np.c_[q[:,0]/q[:,2],q[:,1]/q[:,2]]
def solve(f):
    r=lambda p:np.r_[(pj(np.r_[p,f],X)-U).ravel()]
    return least_squares(r,[np.pi,0,0,-60,20,f/7.])
def ray(p,uv,z):
    R=R_.from_rotvec(p[:3]).as_matrix(); C=-R.T@p[3:6]; d=R.T@np.array([(uv[0]-c[0])/p[6],(uv[1]-c[1])/p[6],1.]); return (C+d*(z-C[2])/d[2])[:2]
Q=dict(BL=((1096.7,240.1),1.7,P.dampers[2]),BR=((1528.8,238.2),1.7,P.dampers[3]),FR=((1539.9,860.4),1.7,P.dampers[1]),FL=((1098.2,862.1),1.7,P.dampers[0]),
 P3=((474,230.1),12.,P.psu_screw),RR=((1584,247.5),3.,P.case_screws[3]),FRc=((1514,1006.5),-2.,P.case_screws[4]))
if __name__=="__main__":
    for f in (1300,1500,1700,1900):      # iPhone 26 mm eq: ~1370 px em 1900; o corte da foto e desconhecido
        s=solve(f); p=np.r_[s.x,f]; C=-R_.from_rotvec(p[:3]).as_matrix().T@p[3:6]
        print("f",f,"camera",C.round(0),"rms px %.2f"%np.sqrt((s.fun**2).mean()*2)); print("   ",{k:(ray(p,uv,z).round(1).tolist(),"dif",(ray(p,uv,z)-np.array(m)).round(2).tolist()) for k,(uv,z,m) in Q.items()})

def fan_psu():
    """Foto iFixit geBowfmjUvcojxf6 (1700 px): ventoinha e fonte. Referencias: furos da placa, borrachas do leitor, face traseira dos conectores."""
    global c,X,U
    D=P.dampers
    X=np.array([(*P.gnd_hole,.3),(*P.pcb_screws[2],.6),(*P.pcb_screws[3],.6),(D[2][0],D[2][1],P.damper_top_z),(D[0][0],D[0][1],P.damper_top_z),(P.rj45[0],93.,13.),(P.rj45[1],93.,13.)]); U=np.array([(1225,467),(1222,745),(586,1134),(1298,319),(1300,1200),(987,220),(1155,220)],float); c=np.array((850,637.5))
    for f in (1500,1900,2300):
        s=least_squares(lambda p:(pj(np.r_[p,f],X)-U).ravel(),[np.pi,0,0,-40,30,f/9.5]); p=np.r_[s.x,f]; C=-R_.from_rotvec(p[:3]).as_matrix().T@p[3:6]; g=lambda u,v,z:ray(p,(u,v),z)
        print("f",f,"cam",C.round(),"rms px %.1f"%np.sqrt((s.fun**2).mean()*2))
        for z in (16.2,18.5): print("  ventoinha z",z,"largura %.1f comprimento %.1f"%(g(1050,600,z)[0]-g(533,600,z)[0],g(720,240,z)[1]-g(790,850,z)[1]),"esq/dir",g(533,600,z).round(1),g(1050,600,z).round(1),"frente",g(790,850,z).round(1),"boca",g(533,240,z).round(1),g(908,240,z).round(1))
        for z in (14.1,): print("  fonte z",z,"P1",g(70,327,z).round(1),"P3",g(451,313,z).round(1),"borda dir",g(498,700,z).round(1),"tras",g(420,268,z).round(1))
if __name__=="__main__": fan_psu()
