"""Reads the generated 3MF files: closed mesh, part resting on the bed, inside the area, not touching its neighbour."""
import zipfile,numpy as np,xml.etree.ElementTree as ET
from collections import Counter
from model import ROOT
q="{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"; bad=0
for p in sorted((ROOT/"3MF").rglob("*.3mf")):
    bed=np.array(p.parent.name.split("_")[1].split("x"),float); r=ET.fromstring(zipfile.ZipFile(p).read("3D/3dmodel.model")); M={}; B=[]; closed=True
    for o in r.iter(q+"object"):
        M[o.get("id")]=np.array([[float(v.get(k)) for k in "xyz"] for v in o.iter(q+"vertex")]); c=Counter()
        for t in o.iter(q+"triangle"):
            a=[int(t.get(k)) for k in("v1","v2","v3")]
            for i in range(3): c[a[i],a[i-1]]+=1
        closed&=all(c[b,a]==n for (a,b),n in c.items())
    for i in r.iter(q+"item"): t=np.array(i.get("transform").split(),float)[9:]; v=M[i.get("objectid")]+t; B.append((v.min(0),v.max(0)))
    d=min([max(max(a[0][k]-b[1][k],b[0][k]-a[1][k]) for k in(0,1)) for i,a in enumerate(B) for b in B[:i]] or [99]); lo=min(min(min(a[0][:2]),min(bed-a[1][:2])) for a in B)
    ok=closed and d>=10 and lo>=5 and max(abs(a[0][2]) for a in B)<.01; bad+=not ok
    if "larger" in p.parent.name:          # centred on a 256 mm Bambu bed, a part + 5 mm brim must miss the 18 x 28 mm cutter corner
        s=(256-bed)/2; q_=[a for a in B if a[0][0]+s[0]-5<18 and a[0][1]+s[1]-5<28]; bad+=bool(q_); q_ and print("BAD  cutter corner",p.name)
    print("OK  " if ok else "BAD ",p.parent.name,f"{p.name:32s} {len(B):2d} parts | free border {lo:.0f} mm"+(f" | between parts {d:.0f} mm" if len(B)>1 else ""))
print("FAILURES",bad); raise SystemExit(bool(bad))
