"""Decoración navideña para las escenas de AtuqCode: gorro, nieve, luces, corona, árbol, regalo y adorno."""
from lib import *
import numpy as np
from mathutils import noise
_m={}
def M_(n,f):
    if n not in _m or n not in bpy.data.materials: _m[n]=f(); _m[n].name=n
    return bpy.data.materials[n]
ROJO=lambda:M_("rojo",lambda:mat("rojo",lin("#cf1826"),.72,spec=.3)); BLA=lambda:M_("lana",lambda:mat("lana",lin("#f6f8fb"),.95,spec=.1)); NIE=lambda:M_("nieve",lambda:mat("nieve",lin("#f3f7ff"),.8,spec=.2)); VER=lambda:M_("verde",lambda:mat("verde",lin("#0d4a30"),.6,spec=.25)); CAB=lambda:M_("cable",lambda:mat("cable",lin("#14161a"),.6)); PLA=lambda:M_("plata",lambda:mat("plata",lin("#d5d8dd"),.18,1.))
def BOM(k): return M_(f"bom{k}",lambda:mat(f"bom{k}",(1,.50,.13,1),.3,coat=.6,emi=1.1))
def malla(n,V,F,m,padre=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in V],[],F); me.update(); o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o)
    for p in me.polygons: p.use_smooth=True
    me.materials.append(m); o.parent=padre; return o
def lana(o,f=.03,esc=.05):
    tx=bpy.data.textures.new("ln","CLOUDS"); tx.noise_scale=esc; tx.noise_depth=2; d=o.modifiers.new("d","DISPLACE"); d.texture=tx; d.strength=f; d.texture_coords="LOCAL"; d.mid_level=.35; return o
def gorro(tam=1.):
    """Gorro con la base en el origen, eje +Z y la punta caída hacia +X. Radio de la base .26."""
    r=bpy.data.objects.new("gorro",None); bpy.context.scene.collection.objects.link(r); NU,NV=44,56; P=[np.array(p) for p in ((0,0,0),(-.04,0,.38),(.06,0,.74),(.47,-.03,.30))]; V=[]; F=[]
    ant=np.array((0,1.,0))
    for i in range(NU):
        u=i/(NU-1); c=(1-u)**3*P[0]+3*(1-u)**2*u*P[1]+3*(1-u)*u*u*P[2]+u**3*P[3]; d=3*(1-u)**2*(P[1]-P[0])+6*(1-u)*u*(P[2]-P[1])+3*u*u*(P[3]-P[2]); d/=np.linalg.norm(d); a=np.cross(ant,d); a/=np.linalg.norm(a); b=np.cross(d,a)
        rr=.255*(1-u)**.82+.035
        for j in range(NV):
            t=2*math.pi*j/NV; pl=1+.055*math.sin(u*26+1.2*math.sin(t+1))*min(1,u*3)*(1-u)+.03*math.sin(3*t+u*7)*u; V.append(c+rr*pl*(math.cos(t)*a+math.sin(t)*b))
    for i in range(NU-1):
        for j in range(NV): F.append((i*NV+j,i*NV+(j+1)%NV,(i+1)*NV+(j+1)%NV,(i+1)*NV+j))
    malla("tela",V,F,ROJO(),r)
    bpy.ops.mesh.primitive_torus_add(major_radius=.262,minor_radius=.072,major_segments=150,minor_segments=36); o=bpy.context.object; o.name="ribete"; pon(o,BLA()); o.parent=r; o.location=(0,0,.015); [setattr(p,"use_smooth",True) for p in o.data.polygons]; lana(o)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=.105); o=bpy.context.object; o.name="pompon"; pon(o,BLA()); o.parent=r; o.location=tuple(P[3]+np.array((.02,0,-.05))); [setattr(p,"use_smooth",True) for p in o.data.polygons]; lana(o,.035)
    r.scale=(tam,)*3; return r
def gorro_gato(ob,tam=.98,ladeo=-10):
    """Coloca el gorro entre las orejas y lo cuelga del hueso de la cabeza para que siga sus gestos."""
    s=bpy.context.scene; s.frame_set(1); bpy.context.view_layer.update(); A=[o for o in ob if o.type=="ARMATURE"][0]; W=A.matrix_world; e=W.to_scale()[0]; B=A.pose.bones
    L,Rr=W@B["Oreja.L"].head,W@B["Oreja.R"].head; up=(W@B["Cabeza"].tail-W@B["Cabeza"].head).normalized(); x=(L-Rr); x=(x-up*x.dot(up)).normalized(); y=up.cross(x)
    R3=Matrix((x,y,up)).transposed(); c=(L+Rr)/2+up*.085*e+y*.03*e; g=gorro(1); Mt=Matrix.Translation(c)@R3.to_4x4()@Matrix.Rotation(math.radians(ladeo),4,"Y")@Matrix.Rotation(math.radians(6),4,"X")@Matrix.Scale(tam*e,4)
    g.parent=A; g.parent_type="BONE"; g.parent_bone="Cabeza"; bpy.context.view_layer.update(); g.matrix_world=Mt; bpy.context.view_layer.update(); return g
def alambre(r,m):
    for o in r.children:
        if o.name.startswith("tela"): d=o.modifiers.new("dc","DECIMATE"); d.ratio=.10
        elif o.name.startswith("ribete"): [o.modifiers.remove(x) for x in list(o.modifiers)]; d=o.modifiers.new("dc","DECIMATE"); d.ratio=.011
        else: [o.modifiers.remove(x) for x in list(o.modifiers)]; d=o.modifiers.new("dc","DECIMATE"); d.ratio=.004
        w=o.modifiers.new("w","WIREFRAME"); w.thickness=.010; w.use_replace=True; w.use_even_offset=False; o.data.materials.clear(); o.data.materials.append(m)
def nieve(x0,x1,y0,y1,z,h,padre,borde="f",sem=2,r=(.06,.13)):
    """Manto de nieve redondeado que asoma por el borde delantero."""
    rg=random.Random(sem); bs=[]; bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(x1-x0,y1-y0,h); o.location=((x0+x1)/2,(y0+y1)/2,z+h/2); bs.append(o); x=x0
    while x<x1:
        q=rg.uniform(*r); bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=q); o=bpy.context.object; o.location=(min(x1,x+q*.6),y0+rg.uniform(-.01,.05),z+h*.45-rg.uniform(0,.35)*q); o.scale=(1.25,.75,rg.uniform(.8,1.35)); bs.append(o); x+=q*1.25
    n=int((x1-x0)*3)
    for _ in range(n): q=rg.uniform(.14,.3); bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=q); o=bpy.context.object; o.location=(rg.uniform(x0+q,x1-q),rg.uniform(y0+min(q,(y1-y0)/2),y1-min(q,(y1-y0)/2)),z+h*.75); o.scale=(1.5,min(1.2,(y1-y0)/2/q),.42); bs.append(o)
    for b in bs: b.select_set(True)
    bpy.context.view_layer.objects.active=bs[0]; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); o=bpy.context.object; o.name="nieve"
    v=o.modifiers.new("v","REMESH"); v.mode="VOXEL"; v.voxel_size=.024 if x1-x0<5 else .035; v.use_smooth_shade=True; k=o.modifiers.new("s","SMOOTH"); k.factor=.5; k.iterations=7; pon(o,NIE()); o.parent=padre; return o
def luces(P,caida,n,padre,rad=.042):
    """Guirnalda de bombillas cálidas entre puntos, con catenaria; devuelve los tres materiales que parpadean."""
    cu=bpy.data.curves.new("cab","CURVE"); cu.dimensions="3D"; cu.bevel_depth=rad*.22; pts=[]; k=0
    for a,b in zip(P,P[1:]):
        for i in range(25): u=i/24; p=Vector(a).lerp(Vector(b),u); p.z-=caida*4*u*(1-u); pts.append(p)
        for i in range(n): u=(i+.5)/n; p=Vector(a).lerp(Vector(b),u); p.z-=caida*4*u*(1-u)+rad*1.15; bombilla(p,rad,k,padre); k+=1
    sp=cu.splines.new("POLY"); sp.points.add(len(pts)-1); [setattr(sp.points[i],"co",(*p,1)) for i,p in enumerate(pts)]
    o=bpy.data.objects.new("cab",cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(CAB()); o.parent=padre; return [BOM(0),BOM(1),BOM(2)]
def bombilla(p,rad,k,padre):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=rad); o=bpy.context.object; o.location=p; o.scale=(1,1,1.25); [setattr(q,"use_smooth",True) for q in o.data.polygons]; pon(o,BOM(k%3)); o.parent=padre
def brilla(ms,f):
    b=f/30/(60/124)   # al pulso de la música
    for k,m in enumerate(ms): m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=.85+.6*max(0,math.cos(math.pi*(b-k*.667)))**2
def lazo(padre,m,tam=1.,loc=(0,0,0),rot=(0,0,0),colas=False):
    e=bpy.data.objects.new("lazo",None); bpy.context.scene.collection.objects.link(e); e.parent=padre; e.location=loc; e.rotation_euler=rot; e.scale=(tam,)*3
    for sg in(-1,1):
        bpy.ops.mesh.primitive_torus_add(major_radius=.12,minor_radius=.026,major_segments=40,minor_segments=14); o=bpy.context.object; o.scale=(1.15,.72,1.25); o.rotation_euler=(math.pi/2,math.radians(-22*sg),0); o.location=(sg*.13,0,.09); [setattr(p,"use_smooth",True) for p in o.data.polygons]; pon(o,m); o.parent=e
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.05); o=bpy.context.object; o.location=(0,0,.05); o.scale=(1,1,.8); [setattr(p,"use_smooth",True) for p in o.data.polygons]; pon(o,m); o.parent=e
    if colas:
        for sg in(-1,1): caja("cola",(.055,.02,.24),(sg*.07,0,-.07),m,.008,2,(0,math.radians(24*-sg),0),e)
    return e
def corona(r,loc,padre):
    e=bpy.data.objects.new("corona",None); bpy.context.scene.collection.objects.link(e); e.parent=padre; e.location=loc; e.rotation_euler=(math.pi/2,0,0); rg=random.Random(3)
    for k in range(120):
        t=2*math.pi*k/120+rg.uniform(-.05,.05); q=rg.uniform(-.055,.055); bpy.ops.mesh.primitive_cone_add(vertices=6,radius1=.022,radius2=0,depth=.15); o=bpy.context.object; o.location=((r+q)*math.cos(t),(r+q)*math.sin(t),rg.uniform(0,.06)); o.rotation_euler=(math.pi/2+rg.uniform(-.7,.7),rg.uniform(-.5,.5),t+rg.uniform(-.8,.8)); pon(o,VER()); o.parent=e
    bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.05); o=bpy.context.object; pon(o,VER()); o.parent=e
    for k in range(9): t=2*math.pi*(k+.5)/9; bombilla(((r+.01)*math.cos(t),(r+.01)*math.sin(t),.085),.024,k,e)
    lazo(e,ROJO(),.68,(0,-r-.03,.1),(-math.pi/2,0,0),True); return e
def arbol(h,loc,padre,ms):
    e=bpy.data.objects.new("arbol",None); bpy.context.scene.collection.objects.link(e); e.parent=padre; e.location=loc; cil("tronco",.06*h,.22*h,(0,0,.09*h),mat("tr",lin("#3b2a20"),.8),padre=e); rg=random.Random(8); k=0
    for i,(z,r,a) in enumerate(((.16,.40,.42),(.36,.32,.38),(.55,.235,.33),(.72,.15,.27))):
        n=72; V=[(0,0,(z+a)*h)]
        for j in range(n): t=2*math.pi*j/n; q=r*(1+.07*math.cos(12*t)+rg.uniform(-.02,.02)); V.append((q*h*math.cos(t),q*h*math.sin(t),(z-.025*math.cos(12*t))*h))
        V.append((0,0,(z+.04)*h)); o=malla("rama",V,[(0,1+j,1+(j+1)%n) for j in range(n)]+[(n+1,1+(j+1)%n,1+j) for j in range(n)],VER(),e)
        for j in range((9,7,6,4)[i]): t=2*math.pi*(j+.5*(i%2))/(9,7,6,4)[i]; u=.22; bombilla((r*h*(1-u)*1.03*math.cos(t),r*h*(1-u)*1.03*math.sin(t),(z+a*u)*h),.026*h,k,e); k+=1
    V=[]; 
    for sg in(-1,1): V.append((0,sg*.03*h,1.05*h))
    for j in range(10): t=math.pi/2+math.pi*j/5; q=(.095 if j%2==0 else .042)*h; V.append((q*math.cos(t),0,1.05*h+q*math.sin(t)))
    o=malla("estrella",V,[(0,2+j,2+(j+1)%10) for j in range(10)]+[(1,2+(j+1)%10,2+j) for j in range(10)],mat("estr",(1,.6,.16,1),.4,emi=1.1),e); [setattr(p,"use_smooth",False) for p in o.data.polygons]; return e
def regalo(az,padre):
    """Cubo azul con cinta blanca: ocupa lo mismo que el cubo de v001."""
    c=caja("cu",(.78,.78,.78),(0,0,0),az,.05,6,padre=padre); ci=BLA(); caja("ci",(.15,.80,.80),(0,0,0),ci,.03,4,padre=c); caja("ci",(.80,.15,.80),(0,0,0),ci,.03,4,padre=c); lazo(c,ci,1.05,(0,0,.38),(0,0,math.radians(12))); return c
def oculta(o,v):
    o.hide_render=v
    for h in o.children: oculta(h,v)
def colgante(r):
    e=bpy.data.objects.new("colg",None); bpy.context.scene.collection.objects.link(e); e.location=(0,0,r-.02); p=PLA(); cil("cap",.24,.2,(0,0,.06),p,bev=.03,padre=e)
    for k in range(14): t=2*math.pi*k/14; cil("ra",.035,.2,(.235*math.cos(t),.235*math.sin(t),.055),p,v=12,padre=e)
    bpy.ops.mesh.primitive_torus_add(major_radius=.12,minor_radius=.026,major_segments=48,minor_segments=14); o=bpy.context.object; o.rotation_euler=(math.pi/2,0,0); o.location=(0,0,.26); [setattr(q,"use_smooth",True) for q in o.data.polygons]; pon(o,p); o.parent=e; cil("hilo",.011,6,(0,0,3.37),CAB(),v=12,padre=e); return e
