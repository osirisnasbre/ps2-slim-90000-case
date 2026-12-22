"""Da para montar? Tira cada peca pelo caminho de montagem (ao contrario) e acusa qualquer batida. Tambem testa o curso dos botoes e a passagem do cartao."""
import sys,numpy as np
from model import load; import case as c; from case import P; import manifold3d as m3
W,M=load(); F=[]; HW=lambda *n:["hw_"+i for i in n]
def path(t,names,obst,pts,step=.25,tol=.05):
    p=np.zeros(3); worst=0,None
    for q in map(np.array,pts):
        for k in np.linspace(0,1,max(2,int(np.abs(q-p).max()/step)+1)):
            for n in names:
                a=M[n].translate(tuple(p+(q-p)*k)); A=np.array(a.bounding_box())
                for o in obst:
                    B=np.array(M[o].bounding_box())
                    if (A[:3]<B[3:]).all() and (B[:3]<A[3:]).all():
                        v=(a^M[o]).volume()
                        if v>worst[0]: worst=v,f"{n} x {o} em {(p+(q-p)*k).round(2).tolist()}"
        p=q.astype(float)
    print("ok " if worst[0]<=tol else "BATE",t,"" if worst[0]<=tol else f"{worst[0]:.2f} mm3 {worst[1]}",flush=True)
    if worst[0]>tol: F.append(t)
U=["carcaca_superior"]; up=[(0,0,25)]; board=HW("pcb","shield","ctrl_block","usb1","usb2","av","optical_out","rj45","battery"); psu=HW("psu_pcb","psu_parts","psu_solder","inlet"); drv=HW("drive_plate","spindle","lens_carriage","guide_rod","lead_screw","sled_motor","bumper","dampers")
path("placa-mae na base",board,["base"],up,1); path("fonte",psu,["base"]+board,up,1); path("ventoinha",HW("fan"),["base"],up,1); path("leitor",drv,["base","anel_1","anel_2","anel_3","anel_4"],up,1); path("placa do power",HW("sensor_pcb"),["base","janela_ir"],up,1); path("janela IR",["janela_ir"],["base"],up,1)
path("botao eject",["botao_eject"],U,[(0,2.05,0),(0,2.05,-3.8),(0,7.6,-3.8),(0,7.6,-14)]); path("botao power",["botao_power_reset"],U,[(0,2.05,0),(0,2.05,-3.8),(0,7.6,-3.8),(0,7.6,-14)])
path("curso do eject",["botao_eject"],U,[(0,1.9,0)]); path("curso do power",["botao_power_reset"],U,[(0,1.0,0)])
for i in(1,2): path(f"porta {i} (pressao de 0,05)",[f"porta_mc_{i}"],U,[(0,2.3,0),(0,2.3,-1.5),(0,5.2,-3),(0,5.2,-20)],tol=.6)
path("trava ja encaixada no suporte",["suporte_eject","corredica_eject"],U+["botao_eject"],[(0,0,-1.3),(0,2.1,-1.3),(0,2.1,-3.3),(0,4.2,-3.3),(0,4.2,-14)])
sup=U+["botao_eject","botao_power_reset","porta_mc_1","porta_mc_2","corredica_eject","suporte_eject","paraf_suporte"]; path("fechar parte de cima",sup,["base","janela_ir"]+board+psu+drv+HW("sensor_pcb"),up,.5)
r=lambda m,t,y,z:m.translate((0,-y,-z)).rotate((t,0,0)).translate((0,y,z))
for i in(1,2):
    x0,x1=c.DOORS[i-1]; d=r(M[f"porta_mc_{i}"],90,*c.DAX).bounding_box()[2]; x=(x0+x1)/2; k=m3.Manifold.cube((41.4,12,8)).translate((x-20.7,-58,10.45)); v=(k^M["carcaca_superior"]).volume(); print(f"cartao {i}: vao livre {d-10.4:.2f} mm, invade {v:.2f}"); (d-10.4<8.05 or v>.05) and F.append(f"cartao {i}")
print("FALHAS",len(F),F); sys.exit(bool(F))
