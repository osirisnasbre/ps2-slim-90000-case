"""Independent check of the GH-072 holes: another board, another picture, another ruler.
Picture: bare GH-072-42, top layer, by Mister M (bitbuilt.net, thread "BOARD SCAN PS2 90006-90010"), measured in the browser, not copied here.
Ruler: the vias around the main chip sit on its 1.00 mm ball grid. They give the scale and also the tilt of the picture (it is not a flat scan)."""
import numpy as np
from scipy.optimize import least_squares
from parameters import P
VIAS=np.array([list(map(float,v.split(","))) for v in """1834.6,1227.7,28.5,0 1369.7,1244.7,0.5,1 1858.5,1251.8,30,1.5 1875.3,1252.7,31,1.5 1834.6,1260.7,28.5,2 1369.2,1278.0,0.5,3 1402.6,1278.7,2.5,3 1386.3,1344.3,1.5,7 1875.1,1351.8,31,7.5 1361.6,1368.6,0,8.5 1840.6,1369.3,29,8.5 1394.5,1384.4,2,9.5 1858.4,1386.4,30,9.5 1858.5,1402.3,30,10.5 1377.5,1417.6,1,11.5 1858.2,1419.5,30,11.5 1874.8,1419.3,31,11.5 1411.4,1434.3,3,12.5 1858.3,1436.0,30,12.5 1874.7,1436.3,31,12.5 1858.5,1452.3,30,13.5 1874.9,1452.5,31,13.5 1361.1,1467.5,0,14.5 1858.3,1468.7,30,14.5 1874.8,1468.1,31,14.5 1361.1,1484.3,0,15.5 1393.6,1484.7,2,15.5 1858.4,1485.6,30,15.5 1874.8,1485.4,31,15.5 1874.8,1501.7,31,16.5 1858.5,1502.0,30,16.5 1858.6,1518.6,30,17.5 1410.5,1533.1,3,18.5 1858.6,1535.3,30,18.5 1360.8,1550.4,0,19.5 1410.9,1582.8,3,21.5 1377.9,1615.8,1,23.5 1360.5,1616.2,0,23.5 1658.5,1617.3,18,23.5 1575.4,1618.1,13,23.5 1708.6,1618.4,21,23.5 1791.7,1618.9,26,23.5 1741.3,1619.3,23,23.5 1774.4,1619.1,25,23.5 1600.0,1627.0,14.5,24 1525.4,1633.4,10,24.5 1642.1,1634.3,17,24.5 1675.7,1634.6,19,24.5 1741.6,1635.2,23,24.5 1774.4,1635.3,25,24.5 1791.6,1635.6,26,24.5 1824.4,1636.2,28,24.5 1716.8,1644.3,21.5,25 1757.6,1652.0,24,25.5 1774.4,1652.0,25,25.5 1807.5,1652.1,27,25.5 1824.4,1653.3,28,25.5 1451.2,1658.1,5.5,26 1484.3,1659.0,7.5,26 1500.9,1658.6,8.5,26 1517.5,1658.7,9.5,26 1616.9,1659.7,15.5,26 1550.4,1660.0,11.5,26 1633.1,1660.1,16.5,26""".split()])      # pixel u,v; grid x,y in mm
HOLES=dict(S1=(954.5,257.04),S2=(2937.93,249),S3=(2038.97,773.56),S4=(948.07,1432.28),S5=(2309.13,1517.34),S6=(2941.35,1502.74),S7=(1627.4,1767.82),pin=(2938.78,2053.58),gnd=(2050.96,285.99),front=(1988.67,2044.31))
def mm(p,uv): d=(np.asarray(uv,float)-(1630,1420))/1000; return np.c_[d[:,0]*p[0]-d[:,1]*p[1],d[:,0]*p[1]+d[:,1]*p[0]]/(1+d@p[4:6])[:,None]+p[2:4]
fit=lambda V:least_squares(lambda p:(mm(p,V[:,:2])-V[:,2:]).ravel(),[60.,0,15,15,0,0],loss="soft_l1",f_scale=.02,x_scale=[1,.1,1,1,.01,.01]).x
if __name__=="__main__":
    M={**{f"S{i+1}":q for i,q in enumerate(P.pcb_screws)},"pin":P.pcb_pins[0],"gnd":P.gnd_hole,"front":P.pcb_front_hole}
    p=fit(VIAS); dist=lambda p,a,b:float(np.hypot(*np.diff(mm(p,[HOLES[a],HOLES[b]]),axis=0)[0])); rng=np.random.default_rng(0)
    B=[fit(VIAS[rng.integers(0,len(VIAS),len(VIAS))]) for _ in range(60)]; worst=0
    print(len(VIAS),"vias, rms %.3f mm"%np.sqrt(((mm(p,VIAS[:,:2])-VIAS[:,2:])**2).sum(1).mean())); print("pair         picture  +-     model   difference")
    for a,b in(("S1","S2"),("S4","S6"),("S1","S4"),("S2","S6"),("S2","pin"),("S1","S6"),("S2","S4"),("gnd","front"),("S4","S7"),("S5","S6"),("S1","gnd"),("S3","S5")):
        d,s,m=dist(p,a,b),np.std([dist(q,a,b) for q in B]),float(np.hypot(*np.subtract(M[a],M[b]))); worst=max(worst,abs(d-m)); print(f"{a:5s}-{b:5s} {d:8.2f} {s:5.2f} {m:8.2f} {d-m:8.2f}")
    print("largest difference %.2f mm"%worst)
