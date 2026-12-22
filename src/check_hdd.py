"""HDD version only (PS2_HDD=1): outer size, drawer travel, click, driver access, screw grip, cable hole and level."""
import sys,numpy as np,manifold3d as m3
from model import load,mani; import hdd as h; from hdd import P,ZB,box,cyl
W,M=load(); F=[]
def ok(t,c,v=""): print("ok " if c else "BAD",t,v); c or F.append(t)
def vol(a,names): return max(((a^M[n]).volume(),n) for n in names)
b=M["hdd_body"].slice(h.ZB-1).bounds(); q=M["hdd_body"].bounding_box(); s=(b[2]-b[0],b[3]-b[1],h.ZB-q[2]); ok("same outer size as the concept",np.abs(np.subtract(s,(105.86,145.0,18.2))).max()<.05,np.round(s,2))
DR=("hdd_drawer","hw_hdd","screws_hdd_drive"); fix=[n for n in M if n not in DR]; D=M[DR[0]]+M[DR[1]]+M[DR[2]]; T=np.arange(0,125,2.5); mv=lambda m,d:m.translate((0,-d,0))
v=[vol(mv(D,d),fix) for d in T]; ok("drawer closed: no contact",v[0][0]<.05,round(v[0][0],3))
k=[(mv(D,d)^M["hdd_body"]).decompose() for d in T[1:]]; dp=max([p.bounding_box()[3]-p.bounding_box()[0] for q in k for p in q]); ok("drawer out: only the two bumps rub",{n for a,n in v if a>.05}=={"hdd_body"} and dp<.5,"%.2f mm each"%dp)
e=D-m3.Manifold.cube((200,4,30)).translate((-90,63.8,-28)); w=max(vol(mv(e,d),fix) for d in T); ok("drawer without bumps slides freely",w[0]<.05,w)
ok("click holds",vol(mv(D,1.5),["hdd_body"])[0]>.3)
def grip(n,x,y,z0,l,part,least):
    ok(f"driver reaches {n}",vol(mani(cyl(x,y,-160,z0-2.3,3.1)),M)[0]<.05); g=(mani(cyl(x,y,z0,z0+l,1.5))^M[part]).bounding_box(); ok(f"{n} M3 x {l} grips",g[5]-g[2]>=least,"%.1f mm"%(g[5]-g[2]))
for i,(x,y) in enumerate(h.LONG): grip(f"long screw {i+1}",x,y,h.SEAT,35,"upper_shell",3.3)
for i,(x,y) in enumerate(h.LIP): grip(f"lip screw {i+1}",x,y,h.H(-3.9),8,"base",5)
for i in h.SUP: grip(f"support screw {i+1}",*P.case_screws[i],ZB-h.HEAD,h.LEN,"upper_shell",5)
x0,x1,y0,y1=h.HOLE; w=vol(mani(box(x0+.2,x1-.2,y0+.2,y1-.2,-14,4)),M); ok("cable hole clear up to the electronics",w[0]<.05,(w,"%.1f x %.1f mm"%(x1-x0,y1-y0)))
w=vol(mani(box(-7.4,-3.8,-18,90,-3.7,3)),M); ok("wire path from the hole to the front of the motherboard",w[0]<.05,(w,"3.6 x 6.7 mm"))
lo={n:round(M[n].bounding_box()[2],2) for n in("hdd_body","support_1","support_2")}; ok("level on the table",len(set(lo.values()))==1 and min(m.bounding_box()[2] for m in M.values())>=min(lo.values())-.01,lo)
print("FAILURES",len(F),F); sys.exit(bool(F))
