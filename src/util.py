import cadquery as cq
def font(size,bold=False):
    """DejaVu Sans for the drawings: the system's, or the copy that comes with matplotlib (Windows, macOS)"""
    from PIL import ImageFont; n=f"DejaVuSans{'-Bold' if bold else ''}.ttf"
    try: return ImageFont.truetype(n,size)
    except OSError: import matplotlib; return ImageFont.truetype(matplotlib.get_data_path()+"/fonts/ttf/"+n,size)
def box(x0,x1,y0,y1,z0,z1): return cq.Workplane("XY",origin=(x0,y0,z0)).box(x1-x0,y1-y0,z1-z0,centered=False)
def cyl(x,y,z0,z1,r): return cq.Workplane("XY",origin=(x,y,z0)).circle(r).extrude(z1-z0)
def prism(pts,z0,z1): return cq.Workplane("XY",origin=(0,0,z0)).polyline(pts).close().extrude(z1-z0)
def yz(pts,x0,x1): return cq.Workplane("YZ",origin=(x0,0,0)).polyline(pts).close().extrude(x1-x0)
def xcyl(x0,x1,y,z,r): return cq.Workplane("YZ",origin=(x0,y,z)).circle(r).extrude(x1-x0)
def ycyl(y0,y1,x,z,r): return cq.Workplane("XZ",origin=(x,y1,z)).circle(r).extrude(y1-y0)
def fuse(*a):
    r=a[0]
    for b in a[1:]: r=r.union(b)
    return r
def compound(items): return cq.Workplane(obj=cq.Compound.makeCompound([s for i in items for s in i.vals()]))
