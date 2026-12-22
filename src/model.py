"""Solids + meshes, cached by a hash of the sources."""
import os,sys,pathlib,hashlib,json,numpy as np,manifold3d as m3,cadquery as cq
H=pathlib.Path(__file__).parent; HDD=os.environ.get("PS2_HDD","").strip()=="1"      # PS2_HDD=1: version with the drive bay (hdd.py)
ROOT=H.resolve().parent/("hdd_version" if HDD else "")
def mani(w):
    r=None
    for s in w.solids().vals():
        v,f=s.tessellate(.03,.15); v=np.array([p.toTuple() for p in v]).round(4); f=np.array(f); v,i=np.unique(v,axis=0,return_inverse=True); f=i.reshape(-1)[f]
        f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; me=m3.Mesh(v.astype(np.float32),f.astype(np.uint32)); me.merge(); m=m3.Manifold(me); r=m if r is None else r+m
    return r
def _m(k,w):
    try: return mani(w)
    except Exception as e: raise RuntimeError(f"{k}: {e}; valid {[x.isValid() for x in w.solids().vals()]}")
def _save(job,d):   # base and upper are the slow ones
    import case,hardware
    W={"base":lambda:{"base":case.foot_holes(case.base())},"upper":lambda:{"upper_shell":case.upper()},"rest":lambda:{**case.parts(),**case.fasteners(),**{"hw_"+k:v for k,v in hardware.build().items()}}}[job]()
    for k,w in W.items(): cq.Compound.makeCompound(w.solids().vals()).exportBrep(f"{d}/{k}.brep")
    return list(W)
def load(hdd=HDD):
    src=b"".join((H/f).read_bytes() for f in("parameters.py","util.py","hardware.py","case.py"))+((H/"measured.json").read_bytes() if (H/"measured.json").exists() else b"")
    if hdd: src+=(H/"hdd.py").read_bytes()
    d=pathlib.Path(H/"cache"/hashlib.sha1(src).hexdigest()[:10]); n=d/"n.json"
    if n.exists(): W={k:cq.importers.importBrep(str(d/f"{k}.brep")) for k in json.loads(n.read_text())}
    elif hdd:
        import hdd as h
        W=h.apply(load(False)[0]); d.mkdir(parents=True,exist_ok=True)
        for k,w in W.items(): cq.Compound.makeCompound(w.solids().vals()).exportBrep(str(d/f"{k}.brep"))
        n.write_text(json.dumps(list(W)))
    else:
        import case,hardware
        d.mkdir(parents=True,exist_ok=True)
        names=[_save(j,str(d)) for j in("base","upper","rest")]   # one at a time: in parallel this ran an 8 GB PC out of memory
        n.write_text(json.dumps(sum(names,[]))); return load()
    return W,{k:_m(k,w) for k,w in W.items()}
