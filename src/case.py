"""Replica da carcaca do PS2 Slim SCPH-900xx: base, carcaca superior, tampa do disco, botoes, portas de Memory Card.
Referencial do hardware: S4 da placa = (0,0), topo da placa z=0. Cotas externas: measure_exterior.py / measure_features.py (la, externo = X+62.05, Y+58.5, Z+5.8)."""
import math
from parameters import P,BR,K
from util import *
X0,X1,Y0,Y1,ZB,ZT=-62.05,167.95,-58.5,93.5,-5.25,21.65  # 230 x 152 x 26,9; com os pes de 1,1 mm = 28,0
ZF,ZS,ZL,DK=-3.8,7.05,19.65,19.3                         # piso, emenda base/superior, face inferior da tampa, deck sob a tampa
Z2,Z1B,Z1T=9.3,13.35,15.45                               # topo da nervura de baixo; nervura de cima
F=P.fit; XS=34.1; XL=34.95                               # borda do painel brilhante; borda da tampa
CX,CY=P.disc_center; WR=61.9; WF,WT=13.15,1.15             # compartimento do disco: cotas de measure_bay.py
FG=[(58.6,-24.1),(143.5,-24.4)]; ZG=11.1                 # rebaixos redondos para os dedos
HY,HZ,HR=90.9,18.3,2.2                                   # dobradica
LK=[(61.6,68.0),(146.6,161.2)]                           # olhais da tampa
SK=[(55.6,61.3),(68.3,74.0),(140.6,146.3),(161.5,164.8)] # olhais da carcaca
DOORS=[(-57.7,-15.45),(-8.75,33.35)]; DAX=(-54.6,19.9)   # portas MC: x0 x1; eixo y z
HK=(61.,65.); LS=(159.0,-48.4)                           # gancho da trava; parafuso que aperta a chave da tampa
BSC=[(37.8,-50.1),(69.6,-49.9)]                          # parafusos do suporte da trava
EJ,PW=(38.45,59.8),(140.5,162.55)                        # vaos dos botoes
IR=(138.4,145.85)
def label(t,xl,xr,z0,z1,y,dep,rear=False,kind="bold"):
    """texto com a altura/largura medidas, dep mm para cada lado do plano y"""
    w=cq.Workplane("XY").text(t,10,1,font="Liberation Sans",kind=kind,combine=False); b=w.combine().val().BoundingBox(); a=(xr-xl)/b.xlen; h=(z1-z0)/b.ylen; q=-1 if rear else 1
    M=cq.Matrix([[q*a,0,0,(xr+b.xmin*a if rear else xl-b.xmin*a)],[0,0,-q*2*dep,y+q*dep],[0,h,0,z0-b.ymin*h]])
    return compound([cq.Workplane(obj=v.transformGeometry(M)) for v in w.solids().vals()])
def xz(pts,y,dep): return cq.Workplane("XZ",origin=(0,y+dep,0)).polyline(pts).close().extrude(2*dep)
def sym_eject(d=.3): # original: so o contorno; aqui cheio, para o bico de 0,4
    x,y=48.95,Y0; return compound([xz([(x-1.2,14.05),(x+1.2,14.05),(x,15.15)],y,d),box(x-1.2,x+1.2,y-d,y+d,13.25,13.7)])
def sym_power(d=.3):
    y=Y0; cx,cz=157.5,14.1; r=ycyl(y-d,y+d,cx,cz,1.0).cut(ycyl(y-1,y+1,cx,cz,.55)).cut(box(cx-.6,cx+.6,y-1,y+1,cz,16))
    return compound([box(153.2,153.65,y-d,y+d,13.2,15.1),xz([(154.2,13.2),(154.65,13.2),(155.65,15.1),(155.2,15.1)],y,d),r,box(cx-.22,cx+.22,y-d,y+d,cz,cz+1.1)])
def sym_reset(d=.3): return label("RESET",142.0,148.6,13.35,15.0,Y0,d)
def usb_icon(y,d):
    x,z=62.8,-3.4; w=.24; g=lambda *p:xz(p,y,d)
    return fuse(box(x-w,x+w,y-d,y+d,z+.5,z+5.2),ycyl(y-d,y+d,x,z+.6,.7),g((x-.65,z+4.9),(x+.65,z+4.9),(x,z+6)),g((x,z+1.4),(x,z+2.05),(x-1.4,z+3.45),(x-1.4,z+4),(x-1.9,z+4),(x-1.9,z+3.2)),g((x,z+2.1),(x,z+2.75),(x+1.4,z+4.15),(x+1.4,z+4.5),(x+1.9,z+4.5),(x+1.9,z+3.95)),ycyl(y-d,y+d,x-1.65,z+4.1,.5),box(x+1.15,x+2.1,y-d,y+d,z+4.3,z+5.2))
def rwin(x0,x1,y0,y1,z0,z1,r): return box(x0,x1,y0,y1,z0,z1).edges("|Y").fillet(r)
def ports():
    """recortes de conectores: mesmos cortes na base e na superior."""
    r=[]
    for n in("inlet","av","optical_out","rj45"): c=getattr(P,n); r.append(rwin(c[0]-.25,c[1]+.25,88,97,c[2]-.25,c[3]+.25,.4))
    r+=[box(P.av[0]-.25,P.optical_out[1]+.25,88,92,-.3,6)]
    r+=[box(a,b,-54,-50.5,-4.3,ZS-.05) for a,b in((-57.65,-16.6),(-8.55,32.25))]           # controles 1 e 2
    r+=[rwin(a,b,-54,-50.5,-3.2,2.3,.9) for a,b in((43.25,56.3),(68.35,81.5))]             # USB
    return fuse(*r)
def usb_pocket(): return compound([box(u[0]-.4,u[1]+.4,-51.8,-50.9,u[2]-.7,9) for u in P.usb])   # corpo do USB entra na parede
def rear_lip(dx=0.,dz=0.): # degrau de encaixe base/superior: metade interna da parede
    a=box(-60.9-dx,148.6,-52.0-dx,92.0+dx,ZS-.01,ZS+1.6+dz).cut(box(-60.1+dx,147.7-dx,-51.0+dx,91.0-dx,0,20))
    return a.cut(box(-37,74,-54,-50,0,20)).cut(box(-58.4,-14,-54,-50,0,20)).cut(box(136,149,-60,-50,0,20)).cut(box(146.,149,-60,99,0,20))
def base():
    b=box(X0,149.7,-52.8,93.2,ZB,ZS).edges("|Z").fillet(1.3).faces("<Z").edges().fillet(.6).cut(box(-60.1,147.7,-51,91,ZF,20))
    b=b.union(slab(140,X1,-52.8,Y1,ZS-.01,Z2).intersect(box(147.7,X1,-60,Y1,0,20))).union(rear_lip())
    b=b.union(box(147.7,162.6,-52.8,-50.4,9.2,10.2).cut(box(150,160,-60,-40,10.2,20)))      # nervura que trava a frente da aba
    sh=P.damper_top_z-P.damper_h-P.shim_nominal; zp=P.psu_top_z-P.psu_pcb_t; a=[]; c=[]
    for x,y in P.pcb_screws: a.append(cyl(x,y,ZF-.5,-P.pcb_t,2.9)); c.append(cyl(x,y,ZB+.8,1,P.screw_pilot_d/2))
    for x,y in P.pcb_pins: a+=[cyl(x,y,ZF-.5,-P.pcb_t,2.6),cyl(x,y,-P.pcb_t-.1,.8,P.pcb_pin_d/2)]
    for x,y in P.dampers: a+=[cyl(x,y,ZF-.5,sh,4.0),cyl(x,y,sh-.1,P.damper_top_z-.2,P.damper_pin_d/2)]
    x,y=P.psu_screw; a.append(cyl(x,y,ZF-.5,zp,3.6)); c.append(cyl(x,y,zp-8,zp+1,P.screw_pilot_d/2))
    top=[zp,zp,-P.pcb_t,3.,3.,-P.pcb_t]
    for (x,y),z,s in zip(P.case_screws,top,P.seat_z):
        a.append(cyl(x,y,ZF-.5,z,4.4 if z>10 else 3.9).cut(cyl(*P.dampers[3],sh-.1,20,4.75))); c+=[cyl(x,y,ZB-1,30,1.65),cyl(x,y,ZB-1,s,3.1 if z>10 else 2.95)]
    for x,y in P.case_screws[:2]: a.append(box(-60.2,x,y-1,y+1,ZF-.5,3))                     # liga o poste da fonte a parede
    y=P.sensor_pcb_y                                                                       # berco da placa power/IR
    for x in(132.0,): a+=[box(x,x+4,y-1.9,y-.15,ZF-.5,2),box(x,x+4,y+1.35,y+3.1,ZF-.5,2)]
    a+=[box(x,x+4,y-.2,y+1.4,ZF-.5,-3.1) for x in(132.,142.)]
    a+=[box(160,162.5,y-1.9,y-.15,9.2,11.8),box(154,157,y+1.35,y+3.1,9.2,11.7)]
    a+=[box(136.5,137.4,-51.1,-48.6,ZF-.5,5)]              # guia da janela IR
    b=fuse(b,*a)
    for q in c: b=b.cut(q)
    for x,y in P.case_screws+FEET: b=b.cut(box(x-4.35,x+4.35,y-4.35,y+4.35,ZB-1,ZB+.6))                 # rebaixo das tampinhas quadradas
    b=b.cut(box(-59.9,-7.0,-15,77,ZF-.3,ZF+.1).cut(cyl(*P.case_screws[1],-9,9,6.3)))   # folga extra sob a fonte
    b=b.cut(cyl(*P.case_screws[3],ZS-.06,9.5,4.1))
    b=b.cut(ports()).cut(compound([box(a,c,-54,-50.5,ZS-1,ZS+2) for a,c in((-57.65,-16.6),(-8.55,32.25))])).cut(usb_pocket()).cut(box(IR[0],IR[1],-54,-50.5,-4.15,9)).cut(box(IR[0]-.8,IR[1]+.85,-51.6,-50.2,ZF,9))
    # grades: fundo 3x15; laterais 3 fileiras. Junto da fonte (lado esquerdo) os furos sao cegos
    b=b.cut(compound([box(x-1.25,x+1.25,y-1.25,y+1.25,ZB-1,ZF+1) for x in(-5.9,-9.8,-13.7) for y in[5.0+4.02*i for i in range(15)]]))
    zs=[-3.05,.7,4.45]; f=lambda a,c,y:compound([box(a,c,y-1.15,y+1.15,z-1,z+1) for z in zs])
    yl=[-49.65+3.505*i for i in range(41)]; yr=[-49.9+3.4825*i for i in range(41)]          # 41 colunas x 3
    b=b.cut(compound([f(149,151,y) if not -40<y<78 else f(147,151,y) for y in yr if y>-48])).cut(f(148.6,151,yr[0]))
    b=b.cut(compound([f(-63,-61.1,y) if y>=-29 else f(-63,-59,y) for y in yl if y>-48])).cut(f(-63,-61.1,yl[0]))
    t=[label("NETWORK",43.2,56.4,-3.95,-2.1,93.2,.3,True),label("DIGITAL OUT",23.6,38.9,-2.1,-.5,93.2,.3,True),label("(OPTICAL)",25.6,37.0,-4.3,-2.6,93.2,.3,True),label("AV MULTI OUT",1.7,19.8,-4.0,-2.1,93.2,.3,True),usb_icon(-52.8,.3)]
    for q in t: b=b.cut(q)
    return b
FEET=[(143.4,-45.4),(-51.4,-45.7)]
def slab(x0,x1,y0,y1,z0,z1,rf=1.2,rr=1.5): # nervura com cantos redondos e quinas quebradas
    w=box(x0,x1,y0,y1,z0,z1); w=w.edges("|Z").edges("<Y").fillet(rf).edges("|Z").edges(">Y").fillet(rr); return w.faces("<Z or >Z").edges().chamfer(.3)
def bay(g,z0,z1):
    """contorno do compartimento do disco, crescido g mm (g=parede). Desvia da ventoinha e do motor da lente."""
    r=lambda x0,x1,y0,y1:box(x0-g,x1+g,y0-g,y1+g,z0,z1)
    o=fuse(cyl(CX,CY,z0,z1,64.4+g).intersect(r(62,134.6,-60,-30)),r(42.2,100,-44.4,-18.6).edges("|Z and <X and <Y").fillet(4.5+g),r(100,157.9,-42.9,-18.6).edges("|Z and >X and <Y").fillet(4.5+g),r(43.8,155.3,20,65.5))
    x,y,r0=P.fan; return o.cut(cyl(x,y,z0-1,z1+1,r0+1.6-g)).cut(box(126.3+g,170,61.9+g,95,z0-1,z1+1)).union(cyl(CX,CY,z0,z1,WR+g))
def slot(z0,z1): return fuse(cyl(CX,CY,z0,z1,15.8),box(88.9,117.3,CY,69,z0,z1),box(79.5,118.5,68.8,87.5,z0,z1).edges("|Z and >Y").fillet(1.5))   # abertura em forma de fechadura
def well():
    c=[cyl(*p,WF-3.5,WF,17.6) for p in FG]; w=bay(1.2,ZG-WT,DK); w=w.cut(box(30,170,-60,95,0,WF-WT).cut(fuse(*c)))
    h=bay(0,WF,30); h=h.union(fuse(*[cyl(*p,ZG,WF+.1,16.4) for p in FG]).intersect(bay(0,ZG-1,WF+1)))
    return w.cut(box(75.8,146.5,-7.5,90,0,12.4)),h
def upper():
    u=fuse(box(X0+.7,XS,Y0+2.5,92.5,ZS,ZL+.1),box(XS-.1,X1-2.5,Y0+2.5,89.5,ZS,DK),box(XS-.1,X1-2.5,89.4,91.9,ZS,18.5),                    # miolo recuado (fundo dos sulcos)
        box(X0+.7,X1-2.5,91.8,92.8,Z2-.1,Z1B+.1),slab(X0,X1,Y0,Y1,ZS,Z2),slab(X0,X1,Y0,Y1,Z1B,Z1T),                                       # nervuras
        box(X0,X1,Y0,Y0+2,ZS,Z1T).edges("|Z").edges("<Y").fillet(.8),box(X0+.7,X1-2.5,Y0+.9,Y0+2.6,ZS,Z1T),                               # barra da frente
        box(-45.65,60.55,92.4,Y1,Z2-.4,Z1B+.4))                                                                                          # trecho liso atras
    p=box(X0,XS,Y0,Y1,ZL,ZT); p=p.edges("|Z and <X").edges("<Y").fillet(1.2).edges("|Z and <X").edges(">Y").fillet(2.5); u=u.union(p.faces(">Z").edges().chamfer(.4))
    cav=[box(X0+2.3,XS,Y0-1,Y0+2.5,9.4,ZL).edges("|Y and <Z").fillet(2.4),box(147.55,170,-53.0,97,0,Z2+.02),
         box(-60.1,32.3,-54,91,0,ZL),box(32.2,162.9,-53.4,87.2,8.2,17.8),box(32.2,162.9,85,90.4,0,14.9),box(35.4,162.9,-56.5,-51,8.2,14.4),box(-60.1,147.6,-51.05,91,0,8.3),box(147,162.9,-56.5,90,8.2,14.4)]
    for q in cav: u=u.cut(q)
    u=u.union(yz([(Y0+.01,9.35),(-55.9,10.35),(-55.9,9.35)],X0+3.1,XS-.8))                      # rampa sob as portas
    w,h=well(); u=u.union(w.intersect(box(35,164.5,-56,90.0,0,30)))
    a=[]
    for i,(x,y) in enumerate(P.case_screws):
        z0=[P.psu_top_z+.05]*2+[.2]+[3.1]*2+[.2]; a.append(cyl(x,y,z0[i],(ZL if i<2 else ZG-.1 if i>3 else 18),3.8 if i not in(2,5) else 3.3))
        if i<2: a.append(cyl(x,y,P.psu_top_z-P.psu_pcb_t+.1,P.psu_top_z+1,2.1))               # espiga que centra a placa da fonte
    for i,(x,y) in enumerate(P.dampers): a.append(cyl(x,y,P.damper_top_z+.3,(WF-.5 if i<2 else 18),4.4).cut(cyl(x,y,0,P.damper_top_z+1,P.damper_pin_d/2+.5)))
    for x,y in BSC: a.append(cyl(x,y,11.6,18.2,2.9))
    a+=[box(x,x+1.4,-53.7,-46.2,14.5,18) for x in(41.6,54.0)]                                # teto da corredica
    for x0,x1 in SK: a+=[xcyl(x0,x1,HY,HZ,HR).cut(box(0,200,92.95,99,0,30)),box(x0,x1,88,HY,16.0,HZ),box(x0,x1,88,HY+1.2,15.3,17.6)]
    for x0,x1 in DOORS: a+=[box(x0-2.2,x0-.05,-54.9,-52.9,17.4,ZL+.1),box(x1+.05,min(x1+2.2,XS),-54.9,-52.9,17.4,ZL+.1),box(x1+.05,min(x1+2.2,34.9),-54.9,-52.9,17.4,DK)]   # mancais das portas
    u=fuse(u,*a).cut(h.intersect(box(0,163.8,-55.5,89.4,0,40))).cut(slot(0,30))
    d=[]
    for i,(x,y) in enumerate(P.case_screws): d.append(cyl(x,y,0,(18.4,18.4,11.0,14.0,10.5,10.5)[i],P.case_pilot_d/2))
    for x,y in BSC: d.append(cyl(x,y,0,17.4,P.case_pilot_d/2))
    for x0,x1 in DOORS:                                                                    # vao; furo do pino com entrada de pressao por tras; rebaixo da lingueta
        d+=[rwin(x0,x1,-57,-52.8,10.4,ZL-.02,.6),box(x0,x1,-56.15,-43.6,10.4 if 0 else ZL-.3,20.7),box(x0-1.95,min(x1+1.95,XS),-52.95,-50,16,20.7),box(x0,min(x1+1.4,XS),-53,-43.6,10.4,ZL),box(x0+3.7,x1-3.7,-54.95,-53,9.2,10.5)]
        for a0,a1 in((x0-1.95,x0+.1),(x1-.1,x1+1.4)): d+=[xcyl(a0,a1,*DAX,.95),box(a0,a1,DAX[0],-52,DAX[1]-.7,DAX[1]+.7)]
    d+=[box(XS,34.75,-55.55,-50,19.15,30),box(XS,34.75,-53.25,-50,14,30),box(55,147.5,90.3,91,0,8.8)]                                                      # pino da porta 2: passa pela fresta entre painel e tampa
    for x0,x1 in LK: d.append(xcyl(x0-.15,x1+.15,HY,HZ,HR+.45)); d.append(box(x0-.15,x1+.15,HY-HR-.45,97,HZ,30))
    d.append(xcyl(54,170,HY,HZ,P.rod_d/2+.05)); d.append(xcyl(74.2,140.4,HY,HZ,1.6)); d.append(xcyl(164.8,170,HY,HZ,1.6))
    d.append(rear_lip(.2,.2)); d.append(box(HK[0]-.7,HK[1]+.7,-54.9,-48.9,14,30)); d.append(box(LS[0]-3.1,LS[0]+3.1,LS[1]-3.1,LS[1]+3.1,14,30))
    d+=[cyl(P.fan[0],P.fan[1],0,17.8,P.fan[2]+.5),box(30,P.fan_outlet[1]+.5,60,90.4,0,17.6)]                  # folga da ventoinha de 13 mm
    d+=[box(128.3,143.8,63.1,78.8,0,17.8)]                         # folga do motor da lente
    d+=[box(127.7,132.7,-54.9,-50.8,DK-.7,30),box(66.4,73.1,-54.9,-49.3,DK-.3,30),box(133,139.7,-54.9,-49.6,DK-.3,30),box(78.9,123,-40.6,-30.7,WF-.3,WF+1)]   # detalhes do deck; rebaixo da etiqueta
    for x0,x1 in(EJ,PW): d+=[rwin(x0,x1,-60,-57,12.65,17,.5),box(x0,x1,-57.5,-53.8,12.65,17).cut(box(0,200,Y0+2.5,-50,14.65,30))]   # vaos dos botoes
    d+=[box(x0,x1,-56.1,-55.0,14.6,Z1T) for x0,x1 in(EJ,PW)]                                  # entrada e curso dos botoes
    d+=[ports(),box(150.9,155.5,-57.5,-52.5,12.65,15.0),box(-6,32.2,89,91.4,10.8,18.0)]
    e=[-8.65,-1.05,7.35,16.1,24.95,33.05]; d+=[box(p+.5*(j>0),q-.5*(j<4),89,97,12.5,19.2) for j,(p,q) in enumerate(zip(e,e[1:]))]            # exaustao
    d+=[label("AC IN",-37.4,-29.6,15.8,17.5,92.5,.3,True),label("~",-28.7,-25.9,16.2,17.1,92.5,.3,True),label("1",-36.8,-35.8,7.5,9.2,Y0,.3),label("2",11.4,12.8,7.5,9.2,Y0,.3)]
    for q in d: 
        if q is not None: u=u.cut(q)
    return u
def lid():
    l=box(XL,X1,Y0,Y1,ZL,ZT).edges("|Z and <X").fillet(.6).edges("|Z and >X").edges("<Y").fillet(1.2).edges("|Z and >X").edges(">Y").fillet(2.5).faces(">Z").edges().chamfer(.4)
    a=[cyl(CX,CY,ZL-1.0,ZL+.1,52).cut(cyl(CX,CY,0,30,50.4))]
    for x0,x1 in LK: a+=[xcyl(x0,x1,HY,HZ,HR),box(x0,x1,HY-HR,HY+1.3,HZ,ZL+.1)]
    for x0,x1 in SK: l=l.cut(xcyl(x0-.4,x1+.4,HY,HZ,HR+.35))
    x0,x1=HK                                                                               # gancho, dente para tras
    a.append(yz([(y-2.7,z) for y,z in((-50.9,ZL+.1),(-50.9,9.4),(-50.3,8.4),(-49.1,8.4),(-46.6,10.9),(-46.6,11.2),(-48.1,11.2),(-48.1,18.5),(-46.9,ZL+.1))],x0,x1))
    a.append(cyl(*LS,17.4,ZL+.1,2.6)); l=fuse(l,*a)
    for x0,x1 in LK: l=l.cut(xcyl(x0-1,x1+1,HY,HZ,P.rod_d/2+.12))
    return l.cut(cyl(*LS,17,ZT-.7,P.case_pilot_d/2))
def _cap(x0,x1,ft): # aba atras da frente segura o botao
    f=.35; return box(x0+f,x1-f,Y0,-57.1,13.0,Z1T-.05).edges("|Y").fillet(.4).union(box(x0+f,x1-f,-57.2,ft,13.0,14.35)).union(box(x0-1.0,min(x1+1.0,162.6),-56.3,ft,13.0,14.0))
def eject_button(): return _cap(*EJ,-55.25).cut(sym_eject())
def power_button():
    x,z=P.power_sw; return _cap(*PW,-55.25).union(box(x-1.6,x+1.6,-55.4,P.power_sw_y-.4,13.0,14.7)).cut(sym_power()).cut(sym_reset())
def slider(): # imprime de cabeca para baixo: face lisa na mesa, perna da mola para cima
    b=box(60,65,-50.4,-47.9,11.65,14.2).edges("|X and >Z and <Y").chamfer(.6)
    return fuse(box(41.2,60.2,-55.0,-47.9,11.65,14.2),b,box(46.2,50.8,-49.4,-47.9,4.9,11.8),ycyl(-48.0,-46.5,48.5,6.6,1.1))
def bracket(): # segura a corredica e a mola; tambem de cabeca para baixo
    b=box(35.0,73.0,-53.1,-46.3,9.6,11.4).cut(box(45.7,51.3,-49.9,-45,0,20)).cut(box(HK[0]-.7,HK[1]+.7,-60,-48.9,0,20))
    b=fuse(b,box(43.4,45.6,-50.5,-38.9,4.9,9.7),box(51.4,53.6,-50.5,-38.9,4.9,9.7),box(43.4,53.6,-40.4,-38.9,4.9,9.7),ycyl(-41.8,-40.3,48.5,6.6,1.1))
    for x,y in BSC: b=b.cut(cyl(x,y,0,20,1.65))
    return b
def door(i):
    x0,x1=DOORS[i]; y,z=DAX; f=.3; d=rwin(x0+f,x1-f,-55.9,-54.7,10.65,z+.55,.5).union(xcyl(x0-1.75,x1+1.25,y,z,.75))
    d=d.union(box(x0+4,x1-4,-55.2,-54.05,10.9,12)).union(box(x0+4,x1-4,-54.8,-54.05,9.5,12))    # lingueta: batente por tras da barra
    return d.cut(label("MEMORY CARD",x0+9.8,x0+32.4,13.34,15.23,-55.9,.35))
def ir_window():
    w=box(IR[0]+.2,IR[1]-.2,-52.8,-51.4,-3.95,6.95).edges("|Y").fillet(.4).union(box(IR[0]-.6,IR[1]+.65,-51.5,-50.7,ZF+.1,6.95))
    return w.cut(label("R",139.95,142.0,-3.2,-1.0,-52.8,.3))
def cover(i): # pe/tampinha quadrada de 1,1 mm: encosta no rebaixo, com espiga onde o furo permite
    x,y=(P.case_screws+FEET)[i]; c=box(x-4.25,x+4.25,y-4.25,y+4.25,ZB-1.1,ZB+.55).edges("|Z").fillet(.8).faces("<Z").edges().chamfer(.3)
    t=min(P.seat_z[i]-2.15,ZB+2.6) if i<6 else ZB+1.9
    c=c.union(fuse(*[cyl(x+a*4.12,y+b*4.12,ZB+.05,ZB+.5,.35) for a,b in((1,0),(-1,0),(0,1),(0,-1))]))
    return c.union(cyl(x,y,ZB+.5,t,2.85 if i<6 else 2.0)) if t>ZB+.9 else c
def shim(i,h=None):
    x,y=P.dampers[i]; h=h or P.shim_nominal; z=P.damper_top_z-P.damper_h-P.shim_nominal; return cyl(x,y,z,z+h,4.4).cut(cyl(x,y,z-1,z+h+1,P.damper_pin_d/2+.25))
def foot_holes(b):
    for x,y in FEET: b=b.cut(cyl(x,y,ZB-1,ZF+1,2.05))
    return b
def parts():
    D=dict(tampa_disco=lid(),botao_eject=eject_button(),botao_power_reset=power_button(),corredica_eject=slider(),suporte_eject=bracket(),porta_mc_1=door(0),porta_mc_2=door(1),janela_ir=ir_window())
    for i in range(8): D[f"tampinha_{i+1}"]=cover(i)
    for i in range(4): D[f"anel_{i+1}"]=shim(i)
    return D
def fasteners():
    s=[cyl(x,y,z-2,z,2.75).union(cyl(x,y,z-.01,z+P.screw_l,1.25)) for (x,y),z in zip(P.case_screws,P.seat_z)]     # nucleo da rosca
    tin=lambda w:w.intersect(box(0,200,Y0,-50,0,30))
    return dict(tinta_eject=tin(sym_eject()),tinta_power=tin(sym_power()),tinta_reset=tin(sym_reset()),paraf_gabinete=compound(s),eixos=compound([xcyl(55.8,73.8,HY,HZ,P.rod_d/2),xcyl(140.8,164.6,HY,HZ,P.rod_d/2)]),paraf_suporte=compound([cyl(x,y,7.2,9.6,2.75).union(cyl(x,y,9.59,16.6,1.25)) for x,y in BSC]),
                paraf_chave=cyl(*LS,13.4,15.8,2.75).union(cyl(*LS,15.7,20.8,1.25)))
