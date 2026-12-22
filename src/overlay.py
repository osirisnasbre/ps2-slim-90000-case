"""Modelo x fotos do original: contornos em vermelho sobre a foto e desvio da silhueta em mm. python overlay.py pasta_fotos pasta_saida [FL FR BL BR]"""
import sys,numpy as np
from PIL import Image
from render import load,shot
from scipy import ndimage as nd
import measure_exterior as me
I,O=sys.argv[1:3]; W,M=load(); cs,g=me.split(np.load("cams.npz")["x"])
for k in sys.argv[3:] or("FL","FR","BL","BR"):
    shot(M,f"{O}/o{k}.png",k,size=(4300,2500),ao=False); a=np.asarray(Image.open(f"{O}/o{k}.png").convert("RGB")); ph=np.asarray(Image.open(f"{I}/{k}.jpg").convert("RGB"))
    e=np.zeros(a.shape[:2],bool)
    for c in range(3): f=a[...,c].astype(np.float32); e|=np.hypot(nd.sobel(f,0),nd.sobel(f,1))>45
    fill=lambda m:nd.binary_fill_holes(nd.binary_opening(m,iterations=2)); A,B=fill((a<250).any(2)),fill((ph<128).all(2)); ea,eb=A&~nd.binary_erosion(A),B&~nd.binary_erosion(B)
    db,da=nd.distance_transform_edt(~B),nd.distance_transform_edt(B); d=np.where(B,-da,db)[ea]; px=g[0]*1e4/(me.R.from_rotvec(cs[k][:3]).apply([115,76,14])+cs[k][3:6])[2]
    print(k,"silhueta (mm, + = modelo maior): mediana %+.2f  |mediana| %.2f  |p90| %.2f  |p99| %.2f"%(np.median(d)/px,*np.percentile(abs(d),[50,90,99])/px),flush=True)
    p=(255*(ph/255.)**.5).astype(np.uint8); p[e]=(255,40,40); Image.fromarray(p).save(f"{O}/o{k}.png")
