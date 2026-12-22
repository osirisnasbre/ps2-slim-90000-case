"""Confere a eletronica numa foto de cima (iFixit, 1900 px): a bateria CR2032 (20,0 mm, IEC 60086) e a regua. Nada aqui usa a escala do modelo."""
import numpy as np
from parameters import P
S=[(586,335),(1421,327),(1049,550),(591,835),(1165,861),(1431,853),(882,972)]                       # parafusos S1..S7
A=[]
for (u,v),(x,y) in zip(S,P.pcb_screws): A+=[[u,v,1,0,0,0,-x*u,-x*v,-x],[0,0,0,u,v,1,-y*u,-y*v,-y]]
T=np.linalg.svd(np.array(A,float))[2][-1].reshape(3,3); m=lambda u,v:(lambda r:r[:2]/r[2])(T@[u,v,1.])
r=np.array([m(*s) for s in S])-P.pcb_screws; print("parafusos: residuo rms %.2f mm"%np.sqrt((r**2).sum(1).mean()))
D=350.; up=lambda z:1-z/D                                                                          # celular a ~35 cm (chute; 10 cm a mais mudam 0,4%)
w=lambda a,b,z:np.linalg.norm(m(*a)-m(*b))*up(z)
for n,a,b,z,ref in(("bateria CR2032 (horizontal)",(1032,993),(1173,993),4.5,20.0),("bateria CR2032 (vertical)",(1102,922),(1102,1066),4.5,20.0),("USB 1 largura",(902,1150),(996,1150),2.2,P.usb[0][1]-P.usb[0][0]),("USB 2 largura",(1077,1150),(1171,1150),2.2,P.usb[1][1]-P.usb[1][0]),
    ("USB entre centros",(949,1150),(1124,1150),2.2,P.usb[1][0]-P.usb[0][0]),("rede largura",(869,250),(990,250),13,P.rj45[1]-P.rj45[0]),("video largura (corpo de metal)",(584,240),(722,240),9.6,None),("placa: largura",(573,960),(1457,960),0,P.pcb_outline[7][0]-P.pcb_outline[0][0])):
    v=w(a,b,z); print(f"{n:32s} foto {v:6.2f}  "+(f"modelo {ref:6.2f}  dif {v-ref:+.2f} mm ({100*(v/ref-1):+.1f}%)" if ref else ""))
for n,p,z in(("USB frente/fundo",[(949,1200),(949,1085)],2.2),("video frente/fundo",[(650,162),(650,290)],9.6),("rede frente/fundo",[(930,150),(930,345)],13),("optica frente/fundo",[(797,155),(797,290)],10.8),("bloco controles cantos",[(112,1115),(838,1062)],14),("bateria centro",[(1102,994)],4.5)): 
    c=m(950,712); print(n,[(c+(m(*q)-c)*up(z)).round(1).tolist() for q in p])
