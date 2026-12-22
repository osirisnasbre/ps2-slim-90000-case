"""Imagens: mesmas cameras das fotos (FL,FR,BL,BR) e vistas livres. python render.py saida.png vista [abrir] """
import sys,vtk,numpy as np
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray
from scipy.spatial.transform import Rotation as R
from model import load
def actor(m,c,op=1.):
    me=m.to_mesh(); v=np.asarray(me.vert_properties)[:,:3].astype(float)+[62.05,58.5,5.8]; f=np.asarray(me.tri_verts).astype(np.int64)
    p=vtk.vtkPolyData(); P=vtk.vtkPoints(); P.SetData(numpy_to_vtk(v,1)); p.SetPoints(P); ca=vtk.vtkCellArray(); ca.SetCells(len(f),numpy_to_vtkIdTypeArray(np.c_[np.full(len(f),3),f].ravel(),1)); p.SetPolys(ca)
    n=vtk.vtkPolyDataNormals(); n.SetInputData(p); n.SetFeatureAngle(30); n.SplittingOn(); mp=vtk.vtkPolyDataMapper(); mp.SetInputConnection(n.GetOutputPort()); mp.ScalarVisibilityOff(); a=vtk.vtkActor(); a.SetMapper(mp); a.GetProperty().SetColor(*c); a.GetProperty().SetOpacity(op); a.GetProperty().SetAmbient(.25); a.GetProperty().SetSpecular(.15); return a
COL=dict(tampa_disco=(.42,.42,.44),botao_eject=(.35,.45,.6),botao_power_reset=(.35,.55,.5),porta_mc_1=(.45,.45,.47),porta_mc_2=(.45,.45,.47),janela_ir=(.4,.15,.2))
def shot(M,out,cam,size=(1500,872),names=None,openlid=0,cut=None,hw=False,ao=True):
    import case
    r=vtk.vtkRenderer(); r.SetBackground(1,1,1)
    for n,m in M.items():
        if names and n not in names or n.startswith("hw_") and not hw or n=="hw_disc": continue
        if openlid and n in("tampa_disco","paraf_chave"): m=m.translate((0,-case.HY,-case.HZ)).rotate((-openlid,0,0)).translate((0,case.HY,case.HZ))
        r.AddActor(actor(m,COL.get(n,(.5,.65,.55) if n.startswith("hw_") else (.38,.38,.4))))
    w=vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetSize(*size); w.SetMultiSamples(4); w.AddRenderer(r); C=r.GetActiveCamera()
    if isinstance(cam,str):   # camera resolvida da foto
        import measure_exterior as me; cs,g=me.split(np.load("cams.npz")["x"]); c=cs[cam]; q=R.from_rotvec(c[:3]).as_matrix(); o=-q.T@c[3:6]; d=o-[115,76,14]
        C.SetPosition(*o); C.SetFocalPoint(*(o+q[2]*1000)); C.SetViewUp(*(-q[1])); C.SetViewAngle(np.degrees(2*np.arctan(2500/2/(g[0]*1e4)))); C.SetWindowCenter(-2*c[6]*100/4300,2*c[7]*100/2500); D=np.linalg.norm(d); C.SetClippingRange(D-250,D+250)
    else:
        az,el,z=cam; a,e=np.radians([az,el]); f=np.array([115,76,20.]); C.SetFocalPoint(*f); C.SetPosition(*(f+800*np.array([np.cos(e)*np.sin(a),-np.cos(e)*np.cos(a),np.sin(e)]))); C.SetViewUp(0,0,1 if abs(el)<85 else 0) if abs(el)<85 else C.SetViewUp(0,1,0); C.SetViewAngle(z); C.SetParallelProjection(1); C.SetParallelScale(z); r.ResetCameraClippingRange()
    r.RemoveAllLights(); k=vtk.vtkLight(); k.SetLightTypeToCameraLight(); k.SetPosition(-.9,.9,1); k.SetIntensity(1.0); r.AddLight(k); k=vtk.vtkLight(); k.SetLightTypeToCameraLight(); k.SetPosition(1,-.3,.8); k.SetIntensity(.35); r.AddLight(k)
    b=vtk.vtkRenderStepsPass(); o=vtk.vtkSSAOPass(); o.SetRadius(8); o.SetBias(1.2); o.SetKernelSize(96); o.BlurOn(); o.SetDelegatePass(b); r.SetPass(o) if ao else None
    w.Render(); g=vtk.vtkWindowToImageFilter(); g.SetInput(w); wr=vtk.vtkPNGWriter(); wr.SetFileName(out); wr.SetInputConnection(g.GetOutputPort()); wr.Write()
