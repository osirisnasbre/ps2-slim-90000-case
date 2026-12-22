"""Fatiador de mentira: camadas de 0,2 mm, bico 0,4. Aponta parede < 0,8 mm (2 linhas), ilhas que nascem no ar e area sem apoio (> 45 graus).
python check_impressao.py arquivo.stl ...   Nao substitui a previa do fatiador real."""
import sys,trimesh,numpy as np,manifold3d as m3
H,W=.2,.8; J=m3.JoinType.Miter
def grow(s,d): return s.offset(d,J,2.)
def bb(s): return [round(v,1) for v in s.bounds()]
def run(f):
    t=trimesh.load(f); t.merge_vertices(); m=m3.Manifold(m3.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32))); top=t.bounds[1][2]; prev=None; fino={}; ilha=[]; teto=[]; ar=0.; first=0
    for i in range(int(top/H)):
        z=(i+.5)*H; s=m.slice(z)
        for p in (s-grow(grow(s,-W/2+.01),W/2+.02)).decompose():
            b=p.bounds()
            if p.area()>.6 and max(b[2]-b[0],b[3]-b[1])>1.5: k=tuple(round(v/3) for v in b); fino.setdefault(k,[z,z,p.area(),bb(p)]); fino[k][1]=z
        if prev is None: first=s.area()
        else:
            for p in s.decompose():
                if p.area()>.3 and (p^prev).area()<.02: ilha.append((round(z,1),round(p.area(),1),bb(p)))
            for p in (s-grow(prev,H)).decompose():
                if p.area()>1: ar+=p.area(); teto.append((round(p.area()),round(z,1),bb(p)))
        prev=s
    print(f"{f.split('/')[-1]:28s} 1a camada {first:7.0f} mm2 | sem apoio {ar:7.0f} mm2 | ilhas {len(ilha)} | paredes finas {len(fino)}")
    for x in sorted(teto,reverse=True)[:5]: print('    sem apoio: area',x[0],'z',x[1],x[2])
    for x in ilha[:12]: print("    ilha z",x[0],"area",x[1],x[2])
    for z0,z1,a,b in sorted(fino.values(),key=lambda v:-(v[1]-v[0]+H)*v[2])[:10]: print(f"    fina z {z0:.1f}-{z1:.1f} area {a:.1f}",b)
for f in sys.argv[1:]: run(f)
