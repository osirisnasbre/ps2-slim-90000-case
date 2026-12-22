"""python viewer.py -> ../visualizador.html (arquivo unico, sem internet). Nomes novos de peca entram sozinhos, com padroes."""
import base64,json,pathlib,re,sys,numpy as np,case
from parameters import P
from model import load
g=lambda n,d:getattr(case,n,d)
X0,X1,Y0,Y1,ZB,ZT=[g(n,d) for n,d in zip("X0 X1 Y0 Y1 ZB ZT".split(),(-62.5,167.5,-57,95,-6,22))]; ZS,ZL,XS=g("ZS",6.6),g("ZL",19.7),g("XS",33.9)
C=np.array([115.,76.,14.]); O=np.array([X0,Y0,ZB])+C                                    # centro da cena; cotas externas = cena + C
SATIN,GRAIN,FINE,GLOSS,METAL,BOARD,SMOKE,DISC=range(8)
SUP,SEM="Imprima com suporte.","Sem suporte."
# nome: (rotulo, para que serve, cor, afastamento x y z ao separar, nota de impressao)
K1,K2,K3="#1b1c1d","#2b2d2f","#b9bcc0"
T={"base":("Parte de baixo","O fundo do console. Segura a placa, a fonte e o leitor.",K1,(0,0,0),"Fundo na mesa. Suporte só na aba direita."),
 "carcaca_superior":("Parte de cima","Cobre o console. O lado esquerdo é brilhante; o disco fica no lado direito.",K1,(0,0,125),"Face visível na mesa. "+SUP),
 "tampa_disco":("Tampa do disco","Abre para colocar e tirar o disco.","#191a1b",(0,0,185),"Face visível na mesa. "+SUP),
 "botao_eject":("Botão de abrir a tampa","Aperte para soltar a tampa do disco.","#1a1b1c",(0,-34,125),SEM),"botao_power_reset":("Botão liga/reset","Liga, desliga e reinicia o console.","#1a1b1c",(0,-34,125),SEM),
 "porta_mc_1":("Portinha do Memory Card 1","Abre para dentro quando você encaixa o cartão.",K1,(0,-34,125),SEM),"porta_mc_2":("Portinha do Memory Card 2","Abre para dentro quando você encaixa o cartão.",K1,(0,-34,125),SEM),
 "janela_ir":("Janela do controle remoto","Plástico escuro por onde passa o sinal do controle remoto.","#14080a",(0,-34,0),"Filamento translúcido escuro."),
 "corredica_eject":("Trava da tampa","Segura a tampa fechada. O botão empurra e ela solta.",K2,(0,-14,104),SEM),"suporte_eject":("Suporte da trava","Mantém a trava e a mola no lugar.",K2,(0,0,92),SEM),
 "eixos":("Pinos da dobradiça","A tampa gira neles.",K3,(0,28,155),"Não imprime: aço de 2 mm."),"paraf_gabinete":("Parafusos da carcaça","Prendem a parte de baixo na parte de cima.",K3,(0,0,-28),"Não imprime."),
 "paraf_suporte":("Parafusos do suporte da trava","Prendem o suporte da trava na parte de cima.",K3,(0,0,80),"Não imprime."),"paraf_chave":("Parafuso que aciona o sensor da tampa","Avisa o console que a tampa está fechada.",K3,(0,0,165),"Não imprime.")}
HW=dict(pcb=("Placa-mãe","A placa principal, onde ficam os chips do console.","#0d3a22",BOARD),shield=("Blindagem metálica da placa-mãe","Protege contra interferência e espalha o calor.","#a9adb0",METAL),
 psu_pcb=("Placa da fonte de energia","Transforma a energia da tomada na que o console usa. Guarda carga mesmo desligada.","#6b4a1f",BOARD),psu_parts=("Componentes da fonte","As peças montadas na placa da fonte.","#3a3d42",BOARD),psu_solder=("Soldas da fonte","Os pontos de solda da placa da fonte.","#9a9da0",METAL),
 fan=("Ventoinha","Puxa o ar quente para fora.","#17181a",SATIN),drive_plate=("Chassi do leitor de disco","A base de metal que segura o leitor.","#8f9498",METAL),spindle=("Motor que gira o disco","O disco encaixa nele e gira.","#74787c",METAL),
 lens_carriage=("Lente do leitor (laser)","Lê o disco. Anda do centro até a borda.","#26282b",SATIN),guide_rod=("Trilho da lente","A lente desliza por ele.","#c4c7ca",METAL),lead_screw=("Rosca que move a lente","Gira e empurra a lente.","#c4c7ca",METAL),sled_motor=("Motor que move a lente do leitor","Gira a rosca que leva a lente pelo disco.","#85898d",METAL),
 bumper=("Batente do leitor","Limita até onde a lente anda.","#202224",SATIN),dampers=("Borrachas antivibração","Seguram a vibração do disco girando.","#35373b",BOARD),battery=("Bateria do relógio (CR2032)","Guarda a data, a hora e os ajustes.","#c9ccd0",METAL),
 ctrl_block=("Entradas de controle e Memory Card","Onde você liga os controles e os cartões de memória.","#232426",SATIN),usb1=("Porta USB 1","Para acessórios USB.","#8e9296",METAL),usb2=("Porta USB 2","Para acessórios USB.","#8e9296",METAL),av=("Saída de vídeo (AV)","Leva imagem e som para a TV.","#1c1d1f",SATIN),
 optical_out=("Saída de áudio digital","Leva o som por cabo óptico para um home theater.","#1c1d1f",SATIN),rj45=("Porta de rede","Liga o console à internet por cabo.","#c3c5c4",METAL),inlet=("Tomada de energia","Onde entra o cabo de força.","#1d1e20",SATIN),
 sensor_pcb=("Placa do botão liga/desliga e do controle remoto","Recebe o toque do botão e o sinal do controle remoto.","#0d3a22",BOARD),disc=("Disco (CD/DVD)","O disco do jogo, para ver o encaixe e o giro.","#c8cbd0",DISC))
PAINT=dict(tinta_eject=("botao_eject",8),tinta_power=("botao_power_reset",9),tinta_reset=("botao_power_reset",10))   # pintura dos simbolos: vira parte do botao
def joint(n):
    if "eject" in n and "suporte" not in n: return "eject"
    if "power" in n or "reset" in n: return "power"
    if (k:=re.search(r"mc_?(\d)",n)): return "mc"+k[1]
    return "lid" if re.match("tampa_disco|paraf_chave",n) else "disc" if n=="hw_disc" else ""
def info(n,z0):
    j=joint(n); like={"eject":"botao_eject","power":"botao_power_reset","mc1":"porta_mc_1","mc2":"porta_mc_2","lid":"tampa_disco"}.get(j); nice=re.sub("^hw_","",n).replace("_"," ").capitalize()
    if n.startswith("hw_"): l,q,c,_=HW.get(n[3:],(nice,"","#3a3d42",BOARD)); return l,q,c,(0,0,24+3*(z0-ZB)),"Peça original do console. O desenho é simplificado."
    if n in T: return T[n]
    k=re.sub(r"\D","",n)
    if n.startswith("tampinha"): return (f"Pezinho {int(k)-6}","Apoia o console na mesa.") [:2]+("#151617",(0,0,-52),SEM) if int(k)>6 else (f"Tampinha de parafuso {k}","Esconde o parafuso e serve de pé.","#151617",(0,0,-52),SEM)
    if n.startswith("anel"): return f"Anel de ajuste do leitor {k}","Acerta a altura do disco.",K2,(0,0,20),"Troque a altura se o disco raspar."
    return nice,"",K1,T[like][3] if like else (0,0,125 if z0>=ZS else 0),""
def material(n,v,N):   # material por triangulo; v = vertices (t,3,3), N = normais
    c=v.mean(1); m=np.full(len(v),SATIN); d=np.min([c[:,0]-X0,X1-c[:,0],c[:,1]-Y0,Y1-c[:,1]],0); side=np.abs(N[:,2])<.3; j=joint(n)
    if n in PAINT: m[:]=PAINT[n][1]
    elif n.startswith("hw_"): m[:]=HW.get(n[3:],(0,0,0,BOARD))[3]
    elif n.startswith(("paraf","eixos")): m[:]=METAL
    elif n=="janela_ir": m[:]=SMOKE
    elif n=="tampa_disco": m[N[:,2]>.9]=GRAIN
    elif n.startswith("porta_mc"): m[:]=FINE
    elif n=="base": m[(c[:,2]<ZS)&(N[:,2]<.99)]=FINE
    elif n=="carcaca_superior":
        m[side&(d>.3)&(d<5)&(c[:,2]<ZL)&(c[:,0]<X1-5)&(c[:,1]>Y0+5)]=FINE                     # fundo das ranhuras
        m[(c[:,2]>ZL-.05)&(v[:,:,0].max(1)<XS+.05)&(v[:,:,2].min(1)>ZL-.05)]=GLOSS                      # painel esquerdo
    return m
def weld(m,n,crease=np.cos(np.radians(32))):   # normais suaves com angulo de quebra, vertices unicos, arestas vivas
    e=m.to_mesh(); V=np.asarray(e.vert_properties)[:,:3].astype(float); F=np.asarray(e.tri_verts).astype(np.int64); V,i=np.unique(V.round(3),axis=0,return_inverse=True); F=i.reshape(-1)[F]
    F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,2]!=F[:,0])]; A=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); a=np.linalg.norm(A,axis=1); k=a>1e-9; F,A,a=F[k],A[k],a[k]; N=A/a[:,None]; mt=material(n,V[F],N)
    c=F.ravel(); f=np.repeat(np.arange(len(F)),3); o=np.argsort(c,kind="stable"); s=np.searchsorted(c[o],np.arange(len(V)+1)); deg=np.diff(s)[c]   # pares canto x face vizinha
    p=np.repeat(np.arange(len(c)),deg); q=f[o[np.arange(deg.sum())-np.repeat(np.cumsum(deg)-deg,deg)+np.repeat(s[c],deg)]]; ok=(N[f[p]]*N[q]).sum(1)>crease; S=np.zeros((len(c),3))
    for x in range(3): S[:,x]=np.bincount(p[ok],A[q[ok],x],len(c))
    S/=np.linalg.norm(S,axis=1,keepdims=True)+1e-12; R=np.c_[np.round((V[c]-O)*100),mt[f],np.round(S*127)].astype(np.int64); R,ix=np.unique(R,axis=0,return_inverse=True); ix=ix.reshape(-1)
    E=np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); h=E[:,0]*len(V)+E[:,1]; o=np.argsort(h); h=h[o]; t=np.tile(np.arange(len(F)),3)[o]; w=np.flatnonzero(h[1:]==h[:-1]); w=w[(N[t[w]]*N[t[w+1]]).sum(1)<np.cos(np.radians(25))]
    k=h[w]//len(V); cx=((V[F[t[w+1]]].mean(1)-V[k])*N[t[w]]).sum(1)<0; w=np.r_[w[cx],w[~cx]]   # convexas primeiro: so elas pegam luz
    at=np.zeros(len(V),np.int64); at[c]=ix; vb=np.zeros(len(R),[("p","<i2",4),("n","i1",4)]); vb["p"]=R[:,:4]; vb["n"][:,:3]=R[:,4:]
    return vb,ix.astype("<u4"),at[np.c_[h[w]//len(V),h[w]%len(V)]].ravel().astype("<u4"),int(cx.sum())*2
def main():
    _,M=load(); parts=[]; vb,ib,lb=[],[],[]; nv=ni=nl=0
    for n,m in M.items():
        if n in PAINT and PAINT[n][0] in M: continue
        v,i,l,x=weld(m,n)
        for k,(own,_) in PAINT.items():
            if own==n and k in M: a,q,r,_=weld(M[k],k); i,l=np.r_[i,q+len(v)].astype("<u4"),np.r_[l,r+len(v)].astype("<u4"); v=np.r_[v,a]
        b=np.array(m.bounding_box()); lab,use,col,off,note=info(n,b[2]); hw=n.startswith("hw_"); pr=not hw and not n.startswith(("paraf","eixos"))
        parts.append(dict(n=n,l=lab,use=use,g=2 if hw else 3 if not pr else 0 if n in("base","carcaca_superior","tampa_disco") else 1,hw=int(hw),pr=int(pr),c=col,o=off,j=joint(n),note=note,vol=round(m.volume()/1000,2),lo=(b[:3]-O).round(3).tolist(),hi=(b[3:]-O).round(3).tolist(),v0=nv,nv=len(v),i0=ni,ni=len(i),l0=nl,nl=len(l),nx=x,op=1,glass=int(n=="janela_ir")))
        vb.append(v); ib.append(i+nv); lb.append(l+nv); nv+=len(v); ni+=len(i); nl+=len(l)
    hy,hz=g("HY",92.7),g("HZ",18.6); dy,dz=g("DAX",(-53.6,19.9)); cx,cy=P.disc_center
    J=dict(lid=[hy-O[1],hz-O[2]],mc=[dy-O[1],dz-O[2]],disc=[cx-O[0],cy-O[1]],eject=1.6,power=1.2)
    D=b"".join(x.tobytes() for x in vb)+b"".join(x.tobytes() for x in ib)+b"".join(x.tobytes() for x in lb)
    h=pathlib.Path(__file__).with_name("viewer_template.html").read_text()
    for k,x in dict(PARTS=parts,JOINTS=J,COUNTS=[nv,ni,nl]).items(): h=h.replace(f"__{k}__",json.dumps(x,ensure_ascii=False))
    o=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else "../visualizador.html"); o.write_text(h.replace("__DATA__",base64.b64encode(D).decode())); print(len(parts),"pecas",ni//3,"triangulos",nv,"vertices",nl//2,"arestas",o.stat().st_size//1024,"KB")
if __name__=="__main__": main()
