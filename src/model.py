"""Solidos + malhas, com cache por hash das fontes."""
import sys,pathlib,hashlib,json,numpy as np,manifold3d as m3,cadquery as cq
H=pathlib.Path(__file__).parent
def mani(w):
    r=None
    for s in w.solids().vals():
        v,f=s.tessellate(.03,.15); v=np.array([p.toTuple() for p in v]).round(4); f=np.array(f); v,i=np.unique(v,axis=0,return_inverse=True); f=i.reshape(-1)[f]
        f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; me=m3.Mesh(v.astype(np.float32),f.astype(np.uint32)); me.merge(); m=m3.Manifold(me); r=m if r is None else r+m
    return r
def _m(k,w):
    try: return mani(w)
    except Exception as e: raise RuntimeError(f"{k}: {e}; validos {[x.isValid() for x in w.solids().vals()]}")
def _save(job,d):   # base e superior sao as lentas: um processo para cada
    import case,hardware
    W={"base":lambda:{"base":case.foot_holes(case.base())},"upper":lambda:{"carcaca_superior":case.upper()},"rest":lambda:{**case.parts(),**case.fasteners(),**{"hw_"+k:v for k,v in hardware.build().items()}}}[job]()
    for k,w in W.items(): cq.Compound.makeCompound(w.solids().vals()).exportBrep(f"{d}/{k}.brep")
    return list(W)
def load():
    src=b"".join((H/f).read_bytes() for f in("parameters.py","util.py","hardware.py","case.py"))+((H/"measured.json").read_bytes() if (H/"measured.json").exists() else b"")
    d=pathlib.Path(H/"cache"/hashlib.sha1(src).hexdigest()[:10]); n=d/"n.json"
    if n.exists(): W={k:cq.importers.importBrep(str(d/f"{k}.brep")) for k in json.loads(n.read_text())}
    else:
        import case,hardware
        d.mkdir(parents=True,exist_ok=True)
        names=[_save(j,str(d)) for j in("base","upper","rest")]   # um de cada vez: em paralelo ja derrubou um PC de 8 GB
        n.write_text(json.dumps(sum(names,[]))); return load()
    return W,{k:_m(k,w) for k,w in W.items()}
