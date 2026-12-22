"""python pack.py -> ../dist/*.zip for the release: one small ZIP per bed size and version, and one with the CAD files. Run build.py for both versions first."""
import pathlib,zipfile
R=pathlib.Path(__file__).resolve().parent.parent; D=R/"dist"; D.mkdir(exist_ok=True); [f.unlink() for f in D.glob("*.zip")]
DOC=[R/f for f in("README.md","README.pt-BR.md","PARTS.md","PARTS.pt-BR.md","LICENSE")]+[f for f in (R/"images").rglob("*.png") if not f.name.startswith("plates_")]
def save(name,files):
    with zipfile.ZipFile(D/f"{name}.zip","w",zipfile.ZIP_DEFLATED) as z: [z.write(f,f"{name}/{f.relative_to(R).as_posix()}") for f in sorted(set(files))]
    print(f"{name}.zip  {(D/f'{name}.zip').stat().st_size/1e6:.1f} MB")
for v,r in(("normal",R),("with-drive-bay",R/"hdd_version")):
    for b in sorted((r/"3MF").iterdir()):
        n=b.name[4:]; own=[] if r==R else [*r.glob("*.md"),r/"images/hdd_version.png"]
        save(f"PS2-90000_{v}_bed-{n.replace('_','-')}",DOC+own+[*b.glob("*.3mf"),r/f"images/plates_{n}.png"])
save("PS2-90000_CAD_STL-and-STEP",DOC[:5]+[f for d in(R,R/"hdd_version") for k in("STL","STEP") for f in (d/k).rglob("*") if f.is_file()])
