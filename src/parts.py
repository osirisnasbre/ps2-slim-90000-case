"""python parts.py -> ../PARTS.md, ../PARTS.pt-BR.md and ../images/parts/*.png: everything that is NOT 3D printed.
The pictures are drawings made here, to scale within each picture, not photos."""
import pathlib,numpy as np,manifold3d as m3,vtk
from model import load; from render import actor; from viewer import HW
R=pathlib.Path(__file__).resolve().parent.parent; C,B=m3.Manifold.cylinder,lambda x,y,z:m3.Manifold.cube((x,y,z),True)
STEEL,BLACK,GREY=(.72,.74,.77),(.16,.16,.18),(.55,.57,.6); rgb=lambda h:tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def screw(l,csk=False,d=3.,head=5.6,h=2.4,p=.5):
    n=int((l-(1.7 if csk else 0))/p); s=m3.Manifold.batch_boolean([C(p,d/2-.3,d/2,24).translate((0,0,i*p)) for i in range(n)]+[C(n*p,d/2-.29,d/2-.29,24)],m3.OpType.Add).translate((0,0,-n*p))
    k=C(1.65,d/2,5.5/2,48) if csk else C(h*.45,head/2,head/2,48)+m3.Manifold.sphere(head/2,48).scale((1,1,h*.55/(head/2))).translate((0,0,h*.45)).trim_by_plane((0,0,1),h*.45)
    t=1.65 if csk else h; x=sum((C(1.6,.12,.42,4).scale((sx,sy,1)) for sx,sy in((4.2,1.1),(1.1,4.2))),m3.Manifold()); return [((s+k-x.translate((0,0,t-1.55))).rotate((0,-50,0)),STEEL)]
def tube(P,r,n=10): return m3.Manifold.batch_boolean([m3.Manifold.batch_hull([m3.Manifold.sphere(r,n).translate(tuple(a)),m3.Manifold.sphere(r,n).translate(tuple(b))]) for a,b in zip(P,P[1:])],m3.OpType.Add)
def spring(): t=np.linspace(0,7*2*np.pi,150); return [(tube(np.c_[t/(14*np.pi)*6,1.9*np.cos(t),1.9*np.sin(t)],.2,8),STEEL)]
def drive(): return [(B(69.85,100.2,7),STEEL),(B(58,66,.3).translate((0,12,3.6)),(.2,.32,.5)),(B(34,4,3).translate((-10,-49.2,0)),BLACK)]
def adapter(): return [(B(70,19,9),BLACK),(B(36,5,3).translate((-10,11.5,0)),(.3,.3,.33)),(tube(np.array([(22,-9,0),(22,-22,0),(8,-34,0),(-20,-38,0)]),1.9),BLACK)]
def cable():
    o=[(tube(np.array([(-30,0,0),(-10,3,0),(10,0,0),(20,0,0)]),1.9,16),BLACK)]
    for i,c in enumerate(((.8,.1,.1),(.92,.92,.92),(.1,.55,.2),(.05,.05,.05))): o.append((tube(np.array([(20,(i-1.5)*.7,0),(27,(i-1.5)*3,0),(36,(i-1.5)*4,0)]),.55),c))
    return o
def shrink(): return [((C(22,2.4,2.4,48)-C(30,2,2,48).translate((0,0,-1))).rotate((0,90,0)).translate((0,i*7,0)),(.12,.12,.14)) for i in range(3)]
def flat(): return [(B(60,14,.3),(.88,.88,.9)),(B(6,14,.6).translate((-30,0,0)),(.15,.35,.7)),(B(6,14,.6).translate((30,0,0)),(.15,.35,.7))]
def shot(name,items,az=-35,el=32):
    r=vtk.vtkRenderer(); r.SetBackground(1,1,1); [r.AddActor(actor(m,c)) for m,c in items]; w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(480,320); w.SetMultiSamples(8); w.AddRenderer(r)
    a,e=np.radians([az,el]); k=r.GetActiveCamera(); k.SetParallelProjection(1); k.SetFocalPoint(0,0,0); k.SetPosition(np.cos(e)*np.sin(a),-np.cos(e)*np.cos(a),np.sin(e)); k.SetViewUp(0,0,1); r.ResetCamera(); k.Zoom(1.25); r.ResetCameraClippingRange()
    w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); q=vtk.vtkPNGWriter(); p=R/"images/parts"; p.mkdir(parents=True,exist_ok=True); q.SetFileName(str(p/f"{name}.png")); q.SetInputConnection(g.GetOutputPort()); q.Write()
_,M=load(False); hw=lambda *n:[(M["hw_"+i],rgb(HW[i][2])) for i in n]
def size(*n): b=np.array([M["hw_"+i].bounding_box() for i in n]); return "≈ "+" × ".join(f"{v:.0f}" for v in b[:,3:].max(0)-b[:,:3].min(0))+" mm"
PCB=("pcb","ctrl_block","usb1","usb2","av","optical_out","rj45","battery"); DRV=("drive_plate","spindle","lens_carriage","guide_rod","lead_screw","sled_motor","bumper","dampers"); PSU=("psu_pcb","psu_parts","psu_solder","inlet")
nm=("not measured","não medido")
# image, items, (name en, pt), (model en, pt), (size en, pt), qty normal, qty HDD, (use en, pt)
BUY=[("screw_m3x8",screw(8),("Pan head screw M3 × 8","Parafuso M3 × 8, cabeça panela"),("ISO 7045, Phillips",)*2,("3 × 8 mm, head 5.6 mm","3 × 8 mm, cabeça de 5,6 mm"),3,5,("latch bracket (2), disc lid (1), drive bay lip (2)","suporte da trava (2), tampa (1), aba do slot (2)")),
 ("screw_m3x12",screw(12),("Pan head screw M3 × 12","Parafuso M3 × 12, cabeça panela"),("ISO 7045, Phillips",)*2,("3 × 12 mm, head 5.6 mm","3 × 12 mm, cabeça de 5,6 mm"),"0–6","0–2",("only if you do not have the original case screws","só se você não tiver os parafusos originais da case")),
 ("screw_m3x16",screw(16),("Pan head screw M3 × 16","Parafuso M3 × 16, cabeça panela"),("ISO 7045, Phillips",)*2,("3 × 16 mm, head 5.6 mm","3 × 16 mm, cabeça de 5,6 mm"),0,2,("removable supports","suportes removíveis")),
 ("screw_m3x35",screw(35),("Pan head screw M3 × 35","Parafuso M3 × 35, cabeça panela"),("ISO 7045, Phillips",)*2,("3 × 35 mm, head 5.6 mm","3 × 35 mm, cabeça de 5,6 mm"),0,2,("hold the bay and the case together","prendem o slot e a case juntos")),
 ("screw_m3x4_countersunk",screw(4,True),("Countersunk screw M3 × 4","Parafuso M3 × 4, cabeça escareada"),("ISO 7046, Phillips",)*2,("3 × 4 mm in total, head 5.5 mm","3 × 4 mm no total, cabeça de 5,5 mm"),0,4,("drive to drawer. Longer ones can damage the drive","disco na gaveta. Mais longo pode estragar o disco")),
 ("pin_2x18",[(C(18,1,1,48).rotate((0,90,0)),STEEL)],("Steel pin, short","Pino de aço curto"),("2 mm steel rod, cut","vareta de aço de 2 mm, cortada"),("2 × 18 mm",)*2,1,1,("lid hinge","dobradiça da tampa")),
 ("pin_2x24",[(C(24,1,1,48).rotate((0,90,0)),STEEL)],("Steel pin, long","Pino de aço longo"),("2 mm steel rod, cut","vareta de aço de 2 mm, cortada"),("2 × 24 mm",)*2,1,1,("lid hinge","dobradiça da tampa")),
 ("spring",spring(),("Ballpoint pen spring","Mola de caneta"),("any common pen","de qualquer caneta comum"),("about 4 mm wide, cut to 6 mm","cerca de 4 mm de diâmetro, cortada com 6 mm"),1,1,("eject button","botão de abrir")),
 ("drive",drive(),("2.5\" SATA SSD or HDD","SSD ou HD SATA de 2,5\""),("any brand; an SSD is better","qualquer marca; SSD é melhor"),("100.2 × 69.85 mm, 7 to 9.5 mm thick","100,2 × 69,85 mm, de 7 a 9,5 mm de espessura"),0,1,("stores the games","guarda os jogos")),
 ("adapter",adapter(),("USB–SATA adapter for 2.5\" drives","Adaptador USB–SATA para disco de 2,5\""),("for example [UGREEN SATA to USB 3.0](https://www.amazon.com/dp/B07Y825SB8), listed as 70 × 19 × 9 mm. Not tested","por exemplo [UGREEN SATA para USB 3.0](https://www.amazon.com/dp/B07Y825SB8), anunciado com 70 × 19 × 9 mm. Não testado"),("up to 70 × 38 × 12 mm, including the bend of the cable","até 70 × 38 × 12 mm, contando a curva do cabo"),0,1,("connects the drive to USB","liga o disco à USB")),
 ("usb_cable",cable(),("USB 2.0 cable, 4 wires","Cabo USB 2.0, 4 fios"),("any; the adapter's own cable also works if it is up to 4 mm thick","qualquer; o cabo do próprio adaptador serve se tiver até 4 mm"),("up to 4 mm thick, about 400 mm","até 4 mm de espessura, cerca de 400 mm"),0,1,("adapter to motherboard, soldered","do adaptador à placa, soldado")),
 ("heat_shrink",shrink(),("Heat-shrink tubing","Tubo termorretrátil"),("any, or insulating tape","qualquer, ou fita isolante"),("2 to 4 mm wide, about 100 mm","2 a 4 mm de diâmetro, cerca de 100 mm"),0,1,("insulates the solder joints","isola as soldas"))]
OWN=[("motherboard",hw(*PCB),("Motherboard with its connectors","Placa-mãe com os conectores"),("GH-072",)*2,(size("pcb"),)*2,1,1,("the console itself","o próprio console")),
 ("power_supply",hw(*PSU),("Internal power supply","Fonte interna"),("from the SCPH-90000","do SCPH-90000"),(size("psu_pcb","psu_parts","psu_solder"),)*2,1,1,("mains voltage: unplug before touching","tensão da tomada: desligue antes de tocar")),
 ("disc_drive",hw(*DRV),("Disc drive with laser","Leitor de disco com o laser"),("from the SCPH-90000","do SCPH-90000"),(size(*DRV),)*2,1,1,("reads the discs","lê os discos")),
 ("fan",hw("fan"),("Fan","Ventoinha"),("NMB BM5913",)*2,("59 × 59 × 13 mm, plus the outlet","59 × 59 × 13 mm, mais a saída de ar"),1,1,("cooling","refrigeração")),
 ("power_board",hw("sensor_pcb"),("Power button and remote control board","Placa do botão e do controle remoto"),("from the SCPH-90000","do SCPH-90000"),(size("sensor_pcb"),)*2,1,1,("power button and remote control","botão de ligar e controle remoto")),
 ("shield",hw("shield"),("Motherboard metal shield","Chapa metálica da placa-mãe"),("from the SCPH-90000","do SCPH-90000"),(size("shield"),)*2,1,1,("interference and heat","interferência e calor")),
 ("battery",hw("battery"),("Clock battery","Bateria do relógio"),("CR2032",)*2,("20 × 3.2 mm","20 × 3,2 mm"),1,1,("date, time and settings","data, hora e configurações")),
 ("flat_cables",flat(),("Flat cables","Cabos flat"),("from the SCPH-90000","do SCPH-90000"),nm,"all / todos","all / todos",("laser, motors and power board","laser, motores e placa do botão")),
 ("screw_case",screw(13,p=1.),("Original case screw","Parafuso original da case"),("from the SCPH-90000","do SCPH-90000"),("13 mm long","13 mm de comprimento"),6,2,("closes the case","fecha a case")),
 ("screw_board",screw(6,d=2.2,head=4.,h=1.5,p=.7),("Original motherboard screw","Parafuso original da placa-mãe"),("Phillips #0",)*2,nm,7,7,("motherboard to base","placa-mãe na base")),
 ("screw_psu",screw(8,d=2.2,head=4.5,h=1.7,p=.7),("Original power supply screw","Parafuso original da fonte"),("from the SCPH-90000","do SCPH-90000"),nm,1,1,("power supply to base","fonte na base"))]
TX=[("PARTS.md","# Parts that are not 3D printed\n\n[Português](PARTS.pt-BR.md) · [Back to the project](README.md)\n\nEverything you need besides the printed parts. The pictures are drawings made for this project, not photos: use them to recognise the part, and use the size column to buy it. Pictures are not to scale with each other.\n\n**Normal** is the case alone. **With drive** is the [version with the hard drive bay](hdd_version/README.md).",
 "## To buy","## To take from your PS2\nSizes marked ≈ come from photos, not calipers. The screws without a size are used as they are.","| Picture | Name | Model | Size | Normal | With drive | Used for |",
 "## Tools\n- Phillips #0 and #2 screwdrivers.\n- Soldering iron and multimeter, only for the drive version.\n- File or pliers to cut the steel pins.\n- Epoxy glue, only if your bed is small and the case is printed in pieces.\n\nPan head screws can also be DIN 7985 (6 mm head), except the M3 × 12: its hole is 5.9 mm wide.\n"),
 ("PARTS.pt-BR.md","# Peças que não são impressas em 3D\n\n[English](PARTS.md) · [Voltar ao projeto](README.pt-BR.md)\n\nTudo o que você precisa além das peças impressas. As imagens são desenhos feitos para este projeto, não fotos: servem para reconhecer a peça. Para comprar, siga a coluna do tamanho. As imagens não estão em escala entre si.\n\n**Normal** é só a case. **Com HD** é a [versão com slot de HD](hdd_version/README.pt-BR.md).",
 "## Para comprar","## Para tirar do seu PS2\nTamanhos com ≈ vieram de fotos, não de paquímetro. Os parafusos sem medida são usados como estão.","| Imagem | Nome | Modelo | Tamanho | Normal | Com HD | Para quê |",
 "## Ferramentas\n- Chaves Phillips nº 0 e nº 2.\n- Ferro de solda e multímetro, só na versão com HD.\n- Lima ou alicate para cortar os pinos de aço.\n- Cola epóxi, só se a sua mesa for pequena e a case sair em pedaços.\n\nOs parafusos de cabeça panela também podem ser DIN 7985 (cabeça de 6 mm), menos o M3 × 12: o furo dele tem 5,9 mm.\n")]
if __name__=="__main__":
    for r in BUY+OWN: shot(r[0],r[1],*((25,38) if r[0] in("motherboard","power_supply","disc_drive","shield","drive","fan") else (155,30) if r[0]=="adapter" else (-35,32)))
    for l,(f,top,a,b,hd,end) in enumerate(TX):
        row=lambda r:f"| <img src=\"images/parts/{r[0]}.png\" width=\"180\" alt=\"{r[2][l].replace(chr(34),'')}\"> | **{r[2][l]}** | {r[3][l]} | {r[4][l]} | "+" | ".join((str(q).split(" / ")[l] if " / " in str(q) else str(q) if q else "–") for q in r[5:7])+f" | {r[7][l]} |"
        (R/f).write_text("\n\n".join([top,*[h+"\n\n"+hd+"\n|---|---|---|---|---|---|---|\n"+"\n".join(map(row,t)) for h,t in((a,BUY),(b,OWN))],end]))
    print(len(BUY+OWN),"parts")
