"""python build.py  -> STL, 3MF e STEP em ../  (antes rode check.py)"""
import pathlib,zipfile,json,shutil,numpy as np,cadquery as cq,manifold3d as m3
from model import load,mani as _mani; import case as c; from case import P; from util import *
R=pathlib.Path(__file__).resolve().parent.parent; U,D,FR=("X",180),None,("X",90)
O=dict(base=(D,1),carcaca_superior=(U,1),tampa_disco=(U,1),porta_mc_1=(FR,1),porta_mc_2=(FR,1),botao_eject=(FR,1),botao_power_reset=(FR,1),corredica_eject=(U,1),suporte_eject=(U,1),janela_ir=(FR,1))
def mani(w): m=_mani(w); b=m.bounding_box(); return m.translate((-b[0],-b[1],-b[2]))   # encosta na mesa pela malha
def orient(w,o):
    if o: w=w.rotate((0,0,0),(1,0,0),o[1])
    b=cq.Compound.makeCompound(w.vals()).BoundingBox(); return w.translate((-b.xmin,-b.ymin,-b.zmin))
def mesh(m): e=m.to_mesh(); return np.asarray(e.vert_properties)[:,:3],np.asarray(e.tri_verts)
def stl(p,m):
    v,f=mesh(m); t=v[f]; n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]); n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
    r=np.zeros(len(f),np.dtype([("n","<3f4"),("v","<9f4"),("a","<u2")])); r["n"]=n; r["v"]=t.reshape(-1,9); p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(b"replica PS2 Slim 90000, mm".ljust(80)+np.uint32(len(f)).tobytes()+r.tobytes())
def mf(p,items):
    o=[];b=[]
    for i,(n,m,x,y) in enumerate(items,1):
        v,f=mesh(m); o.append(f'<object id="{i}" type="model" name="{n}"><mesh><vertices>'+"".join('<vertex x="%.4f" y="%.4f" z="%.4f"/>'%tuple(a) for a in v)+"</vertices><triangles>"+"".join('<triangle v1="%d" v2="%d" v3="%d"/>'%tuple(a) for a in f)+"</triangles></mesh></object>"); b.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x:.3f} {y:.3f} 0"/>')
    p.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(p,"w",zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml",'<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr("_rels/.rels",'<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="r0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr("3D/3dmodel.model",'<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+"".join(o)+"</resources><build>"+"".join(b)+"</build></model>")
def pack(items,bed,gap=12.,mg=8.):
    """fileiras, da mais funda para a mais rasa; conjunto centralizado. gap folgado: cabe aba de 5 mm em volta de cada peca."""
    bx,by=bed; rows=[[]]; w=0
    for n,m in sorted(items,key=lambda i:(-round(i[1].bounding_box()[4]),i[0])):
        b=m.bounding_box(); assert b[3]<=bx-10 and b[4]<=by-10,(n,b,bed)
        if rows[-1] and w+b[3]>bx-2*mg: rows.append([]); w=0
        rows[-1].append((n,m,b[3],b[4])); w+=b[3]+gap
    H=[max(r[3] for r in q) for q in rows]; y=(by-sum(H)-gap*(len(rows)-1))/2; assert y>=5,("mesa cheia",bed); out=[]
    for q,h in zip(rows,H):
        x=(bx-sum(r[2] for r in q)-gap*(len(q)-1))/2
        for n,m,a,d in q: out.append((n,m,x,y+(h-d)/2)); x+=a+gap
        y+=h+gap
    return out
NOME=dict(base="Parte de baixo",base_E="Parte de baixo, lado esquerdo",base_D="Parte de baixo, lado direito",carcaca_superior="Parte de cima",carcaca_superior_E="Parte de cima, lado esquerdo",carcaca_superior_D="Parte de cima, lado direito",tampa_disco="Tampa do disco",porta_mc_1="Portinha 1",porta_mc_2="Portinha 2",botao_eject="Botão abrir",botao_power_reset="Botão liga/reset",corredica_eject="Trava",suporte_eject="Suporte da trava",janela_ir="Janela",gabarito="Gabarito",cupom="Cupom de furos")
def guia(p,bed,mesas):
    """desenho das mesas vistas de cima (frente da impressora embaixo)"""
    from PIL import Image,ImageDraw,ImageFont
    f=lambda s:ImageFont.truetype("DejaVuSans.ttf",s); bx,by=bed; k=600/max(bed); w0,h0=bx*k,by*k; C=3 if len(mesas)<9 else 5; rows=-(-len(mesas)//C); I=Image.new("RGB",(C*660+20,rows*750+20),"white"); d=ImageDraw.Draw(I)
    for i,(arq,tit,sup,items) in enumerate(mesas):
        ox,oy=30+i%C*660,90+i//C*750; d.text((ox,oy-68),f"{i+1}. {tit}",font=f(27),fill="#111"); d.text((ox,oy-32),sup,font=f(19),fill="#b34700" if sup.startswith("Com") else "#2d6a2d"); d.rectangle((ox,oy,ox+w0,oy+h0),fill="#f1f2f4",outline="#777",width=2)
        for g in range(50,bx,50): d.line((ox+g*k,oy,ox+g*k,oy+h0),fill="#dcdfe3")
        for g in range(50,by,50): d.line((ox,oy+h0-g*k,ox+w0,oy+h0-g*k),fill="#dcdfe3")
        for n,m,x,y in items:
            P_=[np.asarray(q) for q in m.project().to_polygons()]; ar=lambda q:np.dot(q[:,0],np.roll(q[:,1],-1))-np.dot(q[:,1],np.roll(q[:,0],-1))
            for q in sorted(P_,key=lambda q:-abs(ar(q))): d.polygon([(ox+(x+a)*k,oy+h0-(y+b)*k) for a,b in q],fill="#4d7ea8" if ar(q)>0 else "#f1f2f4")
        for n,m,x,y in items:
            b=m.bounding_box(); t="reserva" if "_reserva" in n else NOME.get(n) or (n[1:] if n[0]=="=" else None) or (n.split("_")[1].replace("mm","").replace(".",",") if n[:4]=="anel" else n.split("_")[-1])
            if t:
                big_=max(b[3],b[4])>90; F=f(20 if big_ else 13); w=d.textlength(t,font=F); cx,cy=ox+(x+b[3]/2)*k,oy+h0-(y+b[4]/2)*k; ty=cy-12 if big_ else cy+b[4]/2*k+3; d.rectangle((cx-w/2-4,ty-1,cx+w/2+4,ty+(25 if big_ else 17)),fill="white"); d.text((cx-w/2,ty),t,font=F,fill="#111")
        d.text((ox,oy+h0+6),f"frente da impressora   |   {arq}",font=f(17),fill="#555")
    I.save(p)
def left(up,g=0.):
    xs=34.05 if up else 36.2; p=[(-99,-99),(36.2+g,-99),(36.2+g,-51.58)]+([(xs+g,-51.58)] if up else [])
    for y in((-30,2,45,78) if up else(-5,32,58)): p+=[(xs+g,y-3-g),(xs+4+g,y-4.5-g),(xs+4+g,y+4.5+g),(xs+g,y+3+g)]
    return prism(p+[(xs+g,199),(-99,199)],-50,50)
def corte(eixo,c,dentes,g=0.):
    """tudo antes da linha x=c ou y=c, com rabos de andorinha de 4 mm em `dentes`"""
    p=[(-99,-99),(c+g,-99)]
    for t in dentes: p+=[(c+g,t-3-g),(c+4+g,t-4.5-g),(c+4+g,t+4.5+g),(c+g,t+3+g)]
    p+=[(c+g,199),(-99,199)]
    if eixo=="y": p=[(b,a) for a,b in p][::-1]
    return m3.Manifold.extrude(m3.CrossSection([p]),100).translate((0,0,-50))
XM,YM=100.,20.         # linhas de divisao extras: longe de postes e parafusos
DENTES=dict(base=((-30,2,50,75),(-45,-25,12,60,82,120,140)),carcaca_superior=((-35,-13),(-45,-20,10,55,70,134,151)),tampa_disco=((-35,-10,50,75),(50,76,124,150)),gabarito=((-30,2,50,75),(-45,-25,12,60,82,120,138)))
def pedacos(n,m,cols,lin):
    """divide a peca (na posicao de montagem): cols 1/2/3 colunas, lin 1/2 linhas -> {sufixo: malha}"""
    dx,dy=DENTES[n]; q={"":m}
    if n!="tampa_disco" and cols>1:
        up=n=="carcaca_superior"; a,b=[_mani(left(up,g)) for g in(0,.12)] if n!="gabarito" else [corte("x",36.2,(-5,32,58),g) for g in(0,.12)]; q={"esquerda":m^a,"direita":m-b}
    if cols>2:
        k="direita" if "direita" in q else ""; r=q.pop(k); q["meio" if k else "esquerda"]=r^corte("x",XM,dx); q["direita"]=r-corte("x",XM,dx,.12)
    if lin>1: q={(k+" "+f).strip():v for k,w in q.items() for f,v in(("frente",w^corte("y",YM,dy)),("trás",w-corte("y",YM,dy,.12)))}
    out={}
    for k,w in q.items():
        c=sorted(w.decompose(),key=lambda x:-x.volume()); assert all(x.volume()<5 for x in c[1:]),(n,k,[round(x.volume(),1) for x in c]); out[k]=c[0]
    return out
def big(w): s=sorted(w.solids().vals(),key=lambda s:-s.Volume()); assert all(q.Volume()<5 for q in s[1:]),[q.Volume() for q in s]; return cq.Workplane(obj=s[0])
def template(base,linhas=()):
    """gabarito: fundo vazado + todos os postes, para conferir com a placa/fonte/leitor antes da base inteira."""
    b=base.intersect(box(-59.5,147.2,-50.6,90.6,-5.0,30)).cut(box(-59.5,147.2,-50.6,90.6,-5.1,-3.9).cut(box(-59,147,-50,90,-9,9))); pts=P.pcb_screws+P.pcb_pins+P.dampers+P.case_screws+[P.psu_screw]
    h=[box(x,x+17,y,y+17,-9,40) for x in range(-55,140,22) for y in range(-46,80,22) if all(not(x-6<a<x+23 and y-6<q<y+23) for a,q in pts) and all(not(a-9<(x if e=="x" else y)+8.5<a+9+5) for e,a in linhas)]
    return big(b.cut(compound(h)))
def coupon():
    k=box(0,66,0,22,0,8)
    for i,d in enumerate((1.6,1.7,1.8,1.9,2.0,2.1)): k=k.cut(cyl(6+10.5*i,6,1,9,d/2))
    for i,d in enumerate((2.2,2.3,2.4,2.5,2.6,2.7)): k=k.cut(cyl(6+10.5*i,16,1,9,d/2))
    return k
if __name__=="__main__":
    W,_=load(); M={}
    for n,(o,_q) in O.items(): M[n]=mani(orient(W[n],o)); stl(R/f"STL/{n}.stl",M[n])
    small=[(n,M[n]) for n in O if n not in("base","carcaca_superior","tampa_disco","janela_ir")]+[(n+"_reserva",M[n]) for n in("botao_eject","botao_power_reset","corredica_eject","suporte_eject")]
    for i in range(8): m=mani(orient(W[f"tampinha_{i+1}"],D)); small.append((f"tampinha_{i+1}",m)); stl(R/f"STL/tampinhas/tampinha_{i+1}.stl",m)
    for h in(.5,1.0,1.5): stl(R/f"STL/anel_amortecedor_{h}mm_x4.stl",mani(orient(c.shim(0,h),D)))
    small+=[(f"anel_{h}mm_{i}",mani(orient(c.shim(0,h),D))) for h in(.5,1.0,1.5) for i in range(4)]
    T=mani(orient(template(W["base"]),D)); K=mani(coupon()); stl(R/"STL/teste/gabarito_encaixe.stl",T); stl(R/"STL/teste/cupom_furos.stl",K)
    TD=template(W["base"],(("x",36.2),("x",XM),("y",YM)))                                # gabarito cheio nas linhas de divisao
    vira=lambda m,o:(lambda q:q.translate(tuple(-v for v in q.bounding_box()[:3])))(m.rotate((180,0,0)) if o else m)
    fonte=dict(base=(_mani(W["base"]),0),carcaca_superior=(_mani(W["carcaca_superior"]),1),tampa_disco=(_mani(W["tampa_disco"]),1),gabarito=(_mani(TD),0))
    shutil.rmtree(R/"STL/cama_220",ignore_errors=True); shutil.rmtree(R/"STL/divididas",ignore_errors=True); S={}
    def div(n,c,l):
        if (n,c,l) not in S:
            S[n,c,l]={k:vira(m,fonte[n][1]) for k,m in pedacos(n,fonte[n][0],c,l).items()}
            for k,m in S[n,c,l].items(): stl(R/f"STL/divididas/{n}_{c}x{l}/{(k or 'inteira').replace(' ','_').replace('á','a')}.stl",m)
        return S[n,c,l]
    shutil.rmtree(R/"3MF",ignore_errors=True)                                            # so arquivos gerados por este script
    for f in (R/"imagens").glob("mesas_*.png"): f.unlink()
    cs,ss="Com suporte","Sem suporte"; J=[("janela_ir",M["janela_ir"]),("janela_ir_reserva",M["janela_ir"])]; TIT=dict(base="Parte de baixo",carcaca_superior="Parte de cima",tampa_disco="Tampa do disco",gabarito="Gabarito"); ARQ=dict(base="baixo",carcaca_superior="cima",tampa_disco="tampa",gabarito="teste")
    # mesa: (colunas, linhas) de cada peca; None = inteira
    MESAS={(120,120):((3,2),(3,2),(3,2),(3,2)),(150,150):((2,2),(2,2),(1,2),(2,2)),(180,180):((2,1),(2,1),None,(2,1)),(220,220):((2,1),(2,1),None,None),(250,210):(None,)*4,(256,256):(None,)*4,(300,300):(None,)*4,(350,350):(None,)*4,(400,400):(None,)*4}
    for bed,(db,dc,dt,dg) in MESAS.items():
        G=[]; cama=f"{bed[0]}x{bed[1]}"
        def add(n,d,sup):
            if d is None: G.append((ARQ[n],TIT[n],sup(""),[(n,M[n])])); return
            for k,m in div(n,*d).items(): G.append((ARQ[n]+"_"+k.replace(" ","_").replace("á","a"),f"{TIT[n]}, {k}",sup(k),[("="+k,m)]))
        if dg is None: G.append(("teste","Gabarito e cupom (imprima primeiro)",ss,[("gabarito",T),("cupom",K)]))
        else: add("gabarito",dg,lambda k:ss); G.append(("teste_cupom","Cupom de furos",ss,[("cupom",K)]))
        add("base",db,lambda k:ss if "esquerda" in k or "meio" in k else cs); add("carcaca_superior",dc,lambda k:cs if not k or "esquerda" in k else cs+" e jangada (raft)"); add("tampa_disco",dt,lambda k:ss)
        falta=list(small); lote=0                                                       # pecas pequenas: quantas mesas precisar
        while falta:
            for q in range(len(falta),0,-1):
                try: pack(falta[:q],bed); break
                except AssertionError: pass
            lote+=1; G.append((f"pecas_pequenas_{lote}" if lote>1 or q<len(falta) else "pecas_pequenas","Peças pequenas (com aba de 5 mm)",ss,falta[:q])); falta=falta[q:]
        G.append(("janela","Janela do controle (translúcido)",ss,J))
        Q=[(f"{i:02d}_{a}.3mf",t,u,pack(it,bed)) for i,(a,t,u,it) in enumerate(G,1)]
        for a,t,u,it in Q: mf(R/f"3MF/mesa_{cama}/{a}",it)
        guia(R/f"imagens/mesas_{cama}.png",bed,Q); print(cama,len(Q),"mesas")
    (R/"STEP").mkdir(exist_ok=True)
    for n in O: cq.exporters.export(W[n],str(R/f"STEP/{n}.step"))
    A=cq.Assembly(name="PS2_90000_replica")
    for n,w in W.items():
        if not n.startswith("hw_"): A.add(w,name=n)
    A.export(str(R/"STEP/montagem.step"))
    for n,m in {**M,"gabarito":T,**{f"{n} {c}x{l} {k}":m for (n,c,l),q in S.items() for k,m in q.items()}}.items(): b=m.bounding_box(); print(f"{n:22s} {b[3]:.1f} x {b[4]:.1f} x {b[5]:.1f} mm  {m.volume()/1e3:.1f} cm3")
