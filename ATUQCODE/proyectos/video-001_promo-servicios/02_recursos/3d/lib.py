import bpy, math, sys, os, random
from mathutils import Vector, Matrix, Euler
ROOT="/tmp/claude-0/s/582414060298/scratchpad/atuq"
AZUL=(0.0467,0.1500,0.8714,1)   # #3d6cf0 en lineal
def lin(h): 
    h=h.lstrip("#"); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def nueva(w=1080,h=1920,samples=28,transp=True,mundo=.55):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine="CYCLES"; s.cycles.device="CPU"; s.cycles.samples=int(samples*.42); s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.07; s.cycles.denoising_quality="BALANCED"; s.cycles.use_denoising=True; s.cycles.denoiser="OPENIMAGEDENOISE"
    s.cycles.max_bounces=3; s.cycles.diffuse_bounces=1; s.cycles.glossy_bounces=2; s.cycles.transmission_bounces=1; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.use_light_tree=False; s.cycles.adaptive_min_samples=6; s.cycles.transparent_max_bounces=8; s.render.use_persistent_data=True
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.film_transparent=transp; s.view_settings.view_transform="Standard"; s.render.fps=30
    s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGBA" if transp else "RGB"; s.render.image_settings.compression=30
    W=bpy.data.worlds.new("w"); s.world=W; W.use_nodes=True; W.node_tree.nodes["Background"].inputs[0].default_value=(mundo,)*3+(1,)
    return s
def mat(n,c,rug=.5,met=0.,coat=0.,emi=0.,spec=.5,img=None,trans=0.,ior=1.45):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=c; b.inputs["Roughness"].default_value=rug; b.inputs["Metallic"].default_value=met
    b.inputs["Coat Weight"].default_value=coat; b.inputs["Coat Roughness"].default_value=.06; b.inputs["Specular IOR Level"].default_value=spec; b.inputs["Transmission Weight"].default_value=trans; b.inputs["IOR"].default_value=ior
    if emi: b.inputs["Emission Color"].default_value=c; b.inputs["Emission Strength"].default_value=emi
    if img:
        t=m.node_tree.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(img); t.interpolation="Cubic"; t.extension="EXTEND"
        m.node_tree.links.new(t.outputs[0],b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value=1.; b.inputs["Base Color"].default_value=(0,0,0,1)
    return m
def pon(o,m): o.data.materials.clear(); o.data.materials.append(m); return o
def caja(n,dim,loc,m,bev=.05,seg=5,rot=(0,0,0),padre=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.name=n; o.scale=dim; bpy.ops.object.transform_apply(scale=True); o.location=loc; o.rotation_euler=rot
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=seg; b.limit_method="ANGLE"
    for p in o.data.polygons: p.use_smooth=True
    if bev: w=o.modifiers.new("wn","WEIGHTED_NORMAL"); w.keep_sharp=True
    pon(o,m); o.parent=padre; return o
def cil(n,r,h,loc,m,rot=(0,0,0),v=96,bev=0,padre=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=v); o=bpy.context.object; o.name=n; o.location=loc; o.rotation_euler=rot
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    if bev: b=o.modifiers.new("b","BEVEL"); b.width=bev; b.segments=4; b.limit_method="ANGLE"; o.modifiers.new("wn","WEIGHTED_NORMAL")
    pon(o,m); o.parent=padre; return o
def luz(tipo,loc,mira,e,size=3,ang=.05,c=(1,1,1)):
    d=bpy.data.lights.new("l",tipo); d.energy=e; d.color=c
    if tipo=="AREA": d.size=size
    if tipo=="SUN": d.angle=ang
    o=bpy.data.objects.new("l",d); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(mira)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); return o
def cam(loc,mira,lente=50,orto=None,giro=0):
    s=bpy.context.scene; o=s.camera
    if not o: o=bpy.data.objects.new("cam",bpy.data.cameras.new("cam")); s.collection.objects.link(o); s.camera=o
    o.location=loc; q=(Vector(mira)-Vector(loc)).to_track_quat("-Z","Y"); o.rotation_euler=(q.to_matrix()@Matrix.Rotation(giro,3,"Z")).to_euler(); o.data.lens=lente; o.data.sensor_fit="VERTICAL"
    if orto: o.data.type="ORTHO"; o.data.ortho_scale=orto
    return o
def piso(z=0,cat=True,tam=60):
    bpy.ops.mesh.primitive_plane_add(size=tam,location=(0,0,z)); o=bpy.context.object; o.name="piso"; o.is_shadow_catcher=cat; return o
def gato(escala=1,loc=(0,0,0),giro=0,frame=None):
    antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=ROOT+"/cat/atuq.glb"); nuevos=[o for o in bpy.data.objects if o not in antes]
    for o in list(nuevos):
        if o.name.startswith("Icosphere"): nuevos.remove(o); bpy.data.objects.remove(o)
    r=bpy.data.objects.new("gato",None); bpy.context.scene.collection.objects.link(r)
    for o in nuevos:
        if o.parent is None: o.parent=r
        if o.type=="ARMATURE": o.hide_render=True
    r.scale=(escala,)*3; r.location=loc; r.rotation_euler=(0,0,giro); r["n"]=1; return r,nuevos
def texto(s,tam,m,ext=.05,bev=.008,fuente="hg900.ttf",esp=.93,al="LEFT",loc=(0,0,0),rot=(0,0,0),padre=None):
    c=bpy.data.curves.new("t","FONT"); c.body=s; c.size=tam; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=2; c.font=bpy.data.fonts.load(ROOT+"/font/"+fuente); c.space_character=esp; c.align_x=al; c.resolution_u=16
    o=bpy.data.objects.new("t",c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=padre; return o
def eo(x): x=max(0,min(1,x)); return 1-(1-x)**4           # sale rápido y frena
def eio(x): x=max(0,min(1,x)); return x*x*x*(x*(6*x-15)+10)
def saca(n,f0,f1,anim=None,paso=1):
    s=bpy.context.scene; d=f"{ROOT}/bl/{n}"; os.makedirs(d,exist_ok=True)
    for f in range(f0,f1,paso):
        p=f"{d}/{f:04d}.png"
        if os.path.exists(p) and "-f" not in sys.argv: continue
        if anim: anim(f)
        s.render.filepath=p; bpy.ops.render.render(write_still=True)
    print("LISTO",n,f0,f1)
