"""Bottom: iFixit photo of the SCPH-90004 (mHx1oItFaVOkNJF5) scaled to 1900 px; homography from the base corners. Result in hardware coordinates."""
import numpy as np
S=[(1770,138),(262,122),(205,1200),(1827,1203)]; D=[(-61.9,93),(149.7,93),(149.7,-53),(-61.9,-53)]
A=[]
for (u,v),(x,y) in zip(S,D): A+=[[u,v,1,0,0,0,-x*u,-x*v,-x],[0,0,0,u,v,1,-y*u,-y*v,-y]]
H=np.linalg.svd(np.array(A,float))[2][-1].reshape(3,3)
def m(u,v): q=H@[u,v,1]; return (q[:2]/q[2]).round(1)
if __name__=="__main__":
    for n,p in dict(RR=(313,195),RC=(852,278),RL=(1700,214),FR=(348,987),FC=(876,1069),FL=(1735,940),grille_a=(1370,344),grille_b=(1458,770),peFR=(257,1140),peFL=(1745,1146),q1=(275,158),q2=(336,217)).items(): print(n,m(*p))
