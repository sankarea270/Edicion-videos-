"""AtuqCode · vídeo 2 · piezas 3D propias (Blender/Cycles). Uso: python lanz.py <pieza> [f0 f1]
piezas: obj_<nombre> (bucle 48), tel_demos, tel_servicios, bolsa, muro"""
import sys,os,math; sys.path.insert(0,os.path.join(os.path.dirname(__file__),"../../../video-001_promo-servicios/02_recursos/3d")); import lib; from lib import *
B="/tmp/claude-0/s/582414060298/scratchpad/a2"; N=sys.argv[1]; F0=int(sys.argv[2]) if len(sys.argv)>2 else 0; F1=int(sys.argv[3]) if len(sys.argv)>3 else None
def saca2(n,f0,f1,anim,paso=1):
    s=bpy.context.scene; PR="-p" in sys.argv; d=f"{B}/bl/{"prueba_" if PR else ""}{n}"
    if PR: s.render.resolution_percentage=40; os.makedirs(d,exist_ok=True)
    for f in range(f0,f1,paso):
        p=f"{d}/{f:04d}.png"
        if os.path.exists(p) and "-f" not in sys.argv: continue
        anim(f); s.render.filepath=p; bpy.ops.render.render(write_still=True)
    print("LISTO",n,f0,f1,flush=True)
BL=lambda:mat("bl",lin("#eef2fa"),.36,coat=.3); NG=lambda:mat("ng",lin("#0c0e13"),.26,coat=.6); AZ=lambda:mat("az",AZUL,.25,coat=.6); CL=lambda:mat("cl",lin("#b3ccff"),.3,coat=.4)
def vacio(n,loc=(0,0,0),padre=None): o=bpy.data.objects.new(n,None); bpy.context.scene.collection.objects.link(o); o.location=loc; o.parent=padre; return o
def rr(w,h,r,n=20):
    P=[]
    for cx,cy,a in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(n+1): t=math.radians(a+90*i/n); P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
def losa(n,P,gr,m,bev=.03,seg=4,padre=None,loc=(0,0,0),rot=(0,0,0),huecos=()):
    """contorno P extruido en z con canto redondeado, centrado en z"""
    c=bpy.data.curves.new(n,"CURVE"); c.dimensions="2D"; c.fill_mode="BOTH"; c.extrude=max(gr/2-bev,0); c.bevel_depth=bev; c.bevel_resolution=seg; c.offset=-bev
    for Q in (P,*huecos): s=c.splines.new("POLY"); s.points.add(len(Q)-1); s.use_cyclic_u=True; [setattr(s.points[i],"co",(x,y,0,1)) for i,(x,y) in enumerate(Q)]
    o=bpy.data.objects.new(n,c); bpy.context.scene.collection.objects.link(o); c.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=padre; return o
def cara(n,P,m,w,h,padre,loc,rot=(0,0,0)):
    """polígono plano con uv 0..1 sobre w×h"""
    me=bpy.data.meshes.new(n); me.from_pydata([(x,y,0) for x,y in P],[],[list(range(len(P)))]); u=me.uv_layers.new()
    for l in me.loops: x,y=P[l.vertex_index]; u.data[l.index].uv=(x/w+.5,y/h+.5)
    o=bpy.data.objects.new(n,me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); o.location=loc; o.rotation_euler=rot; o.parent=padre; return o
def svg_gato(m,tam,padre,loc,rot=(0,0,0),gr=.02,fo=None):
    a=set(bpy.data.objects); bpy.ops.import_curve.svg(filepath=B+"/marca_mono.svg"); n=[o for o in bpy.data.objects if o not in a]; R=vacio("marca",loc,padre); R.rotation_euler=rot
    bpy.context.view_layer.update(); xs=[(o.matrix_world@Vector(c)) for o in n for c in o.bound_box]; x0,x1=min(v.x for v in xs),max(v.x for v in xs); y0,y1=min(v.y for v in xs),max(v.y for v in xs); k=tam/max(x1-x0,y1-y0)
    for i,o in enumerate(sorted(n,key=lambda o:o.name)): osc=i in (2,3,4,5,6); o.data.extrude=gr/k/2*(1.15 if osc else 1); o.data.materials.clear(); o.data.materials.append((fo or m) if osc else m); o.parent=R; o.matrix_basis=Matrix.Scale(k,4)@Matrix.Translation((-(x0+x1)/2,-(y0+y1)/2,0))@o.matrix_basis
    return R
# ---------- teléfono ----------
TW,TH,TD=3.9,8.2,.42
def telefono(metal="#8d94a3"):
    R=vacio("tel"); fr=mat("marco",lin(metal),.24,1.); vi=mat("vidrio",lin("#050608"),.06,coat=1.); tr=mat("tras",lin("#07090e"),.5,coat=.15)
    losa("marco",rr(TW,TH,.64),TD,fr,.07,5,R); losa("frente",rr(TW-.1,TH-.1,.6),.05,vi,.018,3,R,(0,0,TD/2)); losa("tras",rr(TW-.1,TH-.1,.6),.05,tr,.018,3,R,(0,0,-TD/2))
    W,H=TW-.24,(TW-.24)*844/390; H=min(H,TH-.24); ms=mat("pan",(0,0,0,1),.5,img=B+"/negro.png",spec=0.); cara("pan",rr(W,H,.52),ms,W,H,R,(0,0,TD/2+.0265))
    losa("isla",rr(1.06,.3,.149),.004,mat("isla",(0,0,0,1),1.,spec=0.),.0005,1,R,(0,H/2-.3,TD/2+.03))
    for y,h in ((1.9,.42),(1.1,.72),(.22,.72)): caja("bt",(.05,h,.13),(-TW/2-.01,y,0),fr,.02,3,padre=R)
    caja("bt",(.05,1.1,.13),(TW/2+.01,1.1,0),fr,.02,3,padre=R)
    losa("cam",rr(1.75,1.75,.5),.14,tr,.05,4,R,(.9,TH/2-1.1,-TD/2-.05))
    for x,y in ((.5,TH/2-.72),(.5,TH/2-1.5),(1.3,TH/2-1.1)): cil("ar",.36,.12,(x,y,-TD/2-.14),fr,v=64,bev=.02,padre=R); cil("le",.3,.13,(x,y,-TD/2-.145),vi,v=64,bev=.02,padre=R)
    svg_gato(mat("m",lin("#eef3ff"),.35),1.7,R,(0,-.5,-TD/2-.03),(0,math.pi,0),.01,tr)
    im=[x for x in ms.node_tree.nodes if x.type=="TEX_IMAGE"][0]; c={}
    def pon_img(p):
        if c.get("p")==p: return
        v=im.image; im.image=bpy.data.images.load(p); c["p"]=p
        if v and v.users==0: bpy.data.images.remove(v)
    return R,pon_img,W,H
def luces_tel():
    luz("AREA",(-7,6,9),(0,0,0),900,5); luz("AREA",(8,-2,6),(0,0,0),420,4,c=(.8,.88,1)); luz("AREA",(0,9,-2),(0,0,0),500,6); luz("AREA",(0,-8,-7),(0,0,0),700,6); luz("AREA",(-9,0,0),(0,0,0),260,3,c=(.45,.62,1))
def sm(x,a,b): return eio((x-a)/(b-a))
if N=="tel_demos":   # el móvil entra con Ladera y gira una vuelta completa: al volver lleva Forge
    s=nueva(1080,1920,44,mundo=.42); s.render.resolution_percentage=88; R,pi,W,H=telefono(); luces_tel(); G=30*60/127.; cam((0,0,24),(0,0,0),58)
    LAD=sorted(os.listdir(B+"/web/lad_s")); FOR=sorted(os.listdir(B+"/web/for_s")); GI=57
    def a(f):
        e=eo(f/26); g=sm(f,GI,GI+24)
        R.rotation_euler=(math.radians(-16*(1-e)+4*math.sin(f/34)),math.radians(-74*(1-e)+13*math.cos(f/40)+360*g),math.radians(-9*(1-e)+2.2*math.sin(f/46)))
        R.location=(0,-6*(1-e)+.1*math.sin(f/20),-3.2*math.sin(math.pi*g)*.5)
        m=GI+11.5; L,D=(LAD,"lad_s") if f<m else (FOR,"for_s"); k=int(f*83/m) if f<m else f-int(m); pi(f"{B}/web/{D}/{L[min(k,len(L)-1)]}")
    saca2("tel_demos",F0,F1 or 124,a)
if N=="tel_servicios":   # de la cámara que lee el código al móvil completo
    s=nueva(1080,1920,44,mundo=.42); R,pi,W,H=telefono(); luces_tel(); lente=58; cam((0,0,24),(0,0,0),lente); CAM=sorted(os.listdir(B+"/web/cam")); ATQ=sorted(os.listdir(B+"/web/atq_s"))
    c=s.camera; fh=2*24*math.tan(c.data.angle_y/2); fw=fh*1080/1920; d0=(W/fw)*24*1.0   # a esta distancia la pantalla llena el ancho exacto
    def a(f):
        e=eio(f/24); z=24-d0-TD/2-.0265; osc=sm(f,14,60)
        R.location=(0,(-.55*e)+.1*math.sin(f/22)*osc,z*(1-e)); R.rotation_euler=(math.radians(-15*math.sin(math.pi*min(1,f/24))+3*math.sin(f/33)*osc),math.radians(30*math.sin(math.pi*min(1,f/27))-11*osc*math.cos(f/42)),math.radians(7*math.sin(math.pi*min(1,f/25))-2*osc*math.sin(f/50)))
        pi(f"{B}/web/cam/{CAM[min(f,len(CAM)-1)]}" if f<17 else f"{B}/web/atq_s/{ATQ[min(int((f-17)*1.8),len(ATQ)-1)]}")
    saca2("tel_servicios",F0,F1 or 102,a)
# ---------- objetos pequeños ----------
def estudio(): 
    t=720 if N[4:] in ("web","tienda","app","gato") else 520 if N[4:]=="tresd" else 300; s=nueva(t,t,64,mundo=.46); luz("AREA",(-3.6,4.6,7.5),(0,0,0),400,2.6); luz("AREA",(6,0,3),(0,0,0),85,3,c=(.62,.76,1)); luz("AREA",(0,-7,1.5),(0,0,0),60,4,c=(.7,.82,1)); luz("AREA",(0,4,-6),(0,0,0),160,4); cam((0,0,13),(0,0,0),75); return s
def gira(R,n,ax=10,ay=30,base=(14,0,-4)):
    def a(f): t=2*math.pi*f/48; R.rotation_euler=(math.radians(base[0]+ax*.5*math.sin(t+1)),math.radians(base[1]+ay*math.sin(t)),math.radians(base[2]+3*math.cos(t)))
    saca2(n,F0,F1 or 48,a)
if N.startswith("obj_"):
    estudio(); R=vacio("R"); o=N[4:]; bl,ng,az,cl=BL(),NG(),AZ(),CL()
    if o=="web":
        losa("v",rr(3.5,2.7,.3),.34,bl,.07,5,R); losa("b",rr(3.5,.6,.0001),.06,ng,.01,2,R,(0,0,.17)) if 0 else None
        losa("bar",rr(3.16,.34,.16),.1,ng,.03,3,R,(0,1.0,.2)); [cil("p",.07,.06,(-1.34+i*.24,1.0,.27),m,v=32,bev=.015,padre=R) for i,m in enumerate((az,bl,cl))]
        losa("h",rr(1.72,1.5,.16),.16,az,.04,4,R,(-.72,-.16,.24)); svg_gato(bl,1.05,R,(-.72,-.16,.34),gr=.06,fo=ng)
        for y,w,m in ((.42,1.16,ng),(.12,1.16,cl),(-.14,.8,cl)): losa("l",rr(w,.15,.07),.09,m,.025,3,R,(.86-(1.16-w)/2,y,.2))
        losa("bt",rr(1.16,.36,.1),.14,az,.035,3,R,(.86,-.72,.22)); gira(R,N)
    if o=="tienda":
        caja("bo",(2.5,2.6,1.15),(0,-.35,0),az,.12,6,padre=R); caja("in",(2.3,.1,.95),(0,.93,0),ng,.02,2,padre=R)
        for z in (.36,-.36): bpy.ops.mesh.primitive_torus_add(major_radius=.62,minor_radius=.085,major_segments=72,minor_segments=20,location=(0,.98,z)); q=bpy.context.object; q.scale=(1,1.25,1); [setattr(k,"use_smooth",True) for k in q.data.polygons]; pon(q,ng); q.parent=R
        svg_gato(bl,1.5,R,(0,-.45,.6),gr=.06,fo=ng); gira(R,N)
    if o=="app":
        R2=vacio("r2",padre=R); fr=mat("f",lin("#b9c0cf"),.25,1.); losa("m",rr(1.9,3.8,.36),.3,fr,.06,4,R2); losa("f",rr(1.8,3.7,.32),.05,ng,.015,2,R2,(0,0,.15)); losa("a",rr(1.44,1.44,.34),.2,az,.05,4,R2,(0,.55,.26)); svg_gato(bl,.95,R2,(0,.55,.38),gr=.05,fo=ng)
        losa("l",rr(1.1,.2,.1),.08,bl,.02,3,R2,(0,-.62,.2)); losa("l",rr(.72,.14,.07),.06,cl,.02,3,R2,(0,-.94,.2)); losa("l",rr(1.3,.34,.15),.1,az,.03,3,R2,(0,-1.42,.2)); gira(R,N,10,34,(12,0,-8))
    if o=="tresd":
        for x in (-1,1):
            for y in (-1,1):
                for z in (-1,1): bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(x*1.02,y*1.02,z*1.02),segments=40,ring_count=20); q=bpy.context.object; [setattr(k,"use_smooth",True) for k in q.data.polygons]; pon(q,ng); q.parent=R
        for a1 in (-1.02,1.02):
            for b1 in (-1.02,1.02): cil("e",.06,2.04,(a1,b1,0),ng,v=24,padre=R); cil("e",.06,2.04,(a1,0,b1),ng,(math.pi/2,0,0),v=24,padre=R); cil("e",.06,2.04,(0,a1,b1),ng,(0,math.pi/2,0),v=24,padre=R)
        caja("c",(1.15,1.15,1.15),(0,0,0),az,.16,6,padre=R)
        def a(f): t=math.pi/2*f/48; R.rotation_euler=(math.radians(24),math.radians(20)+t,0)
        saca2(N,F0,F1 or 48,a)
    if o=="auto":
        def eng(n,r,m,mc,loc,z0=12,gr=.5):
            P=[]
            for i in range(z0*4): t=2*math.pi*(i-.5)/(z0*4); q=r if i%4 in (0,1) else r*.8; P.append((q*math.cos(t),q*math.sin(t)))
            H=[(r*.34*math.cos(-2*math.pi*i/48),r*.34*math.sin(-2*math.pi*i/48)) for i in range(48)]; g=losa(n,P,gr,m,.05,4,R,loc,huecos=(H,)); bpy.ops.mesh.primitive_torus_add(major_radius=r*.47,minor_radius=r*.1,major_segments=72,minor_segments=20); k=bpy.context.object; [setattr(q,"use_smooth",True) for q in k.data.polygons]; pon(k,mc); k.parent=g; k.location=(0,0,gr*.5); return g
        g1=eng("a",1.35,az,bl,(-.45,-.3,0)); g2=eng("b",.78,ng,cl,(1.15,1.12,0),8)
        def a(f): t=2*math.pi*f/48; g1.rotation_euler=(0,0,math.radians(30*f/48)); g2.rotation_euler=(0,0,math.radians(22.5-45*f/48)); R.rotation_euler=(math.radians(-22+4*math.sin(t)),math.radians(-20+12*math.sin(t+.6)),0)
        saca2(N,F0,F1 or 48,a)
    if o=="nube":
        mb=bpy.data.metaballs.new("m"); q=bpy.data.objects.new("m",mb); bpy.context.scene.collection.objects.link(q); mb.resolution=.07; mb.render_resolution=.05; mb.threshold=.35
        for x,y,z,r in ((-1.0,-.25,0,1.05),(0,.2,0,1.5),(1.0,-.15,0,1.15),(0,-.45,.05,1.1),(.55,-.45,0,1.1),(-.5,-.45,0,1.1)): e=mb.elements.new(); e.co=(x,y,z); e.radius=r
        mb.materials.append(bl); q.parent=R
        losa("fl",[(0,1.15),(-.82,.2),(-.36,.2),(-.36,-1.0),(.36,-1.0),(.36,.2),(.82,.2)][::-1],.42,az,.07,5,R,(0,-.45,1.05))
        gira(R,N,8,26,(8,0,0))
    if o=="codigo":
        t=texto("</>",2.5,az,.26,.05,"hg900.ttf",.9,"CENTER",(0,-.85,0),padre=R); gira(R,N,10,32,(8,0,-5))
    if o=="chat":
        P=rr(3.1,2.1,.62); losa("g",P,.5,bl,.12,6,R,(0,.15,0)); losa("t",[(-.95,-.6),(-.1,-.6),(-1.15,-1.55)],.44,bl,.1,4,R,(0,0,0)); [cil("p",.21,.2,(x,.15,.27),m,v=48,bev=.05,padre=R) for x,m in ((-.72,az),(0,ng),(.72,az))]; gira(R,N)
    if o=="cursor":
        K=[(0,0),(0,-3.1),(.72,-2.42),(1.2,-3.5),(1.72,-3.27),(1.24,-2.2),(2.2,-2.2)]; K=[(x-.9,y+1.7) for x,y in K][::-1]; losa("b",K,.42,ng,.09,5,R,(0,0,0)); losa("w",K,.2,bl,-.0+.05,3,R,(0,0,-.1)).scale=(1.13,1.1,1); gira(R,N,8,22,(6,-14,0))
    if o=="gato":
        g,_=gato(1.42,(0,-1.84,0),0); g.parent=R; g.rotation_euler=(-math.pi/2,0,0); bpy.context.view_layer.update(); print([tuple(round(c,2) for c in (x.matrix_world@Vector(b))) for x in bpy.data.objects if x.type=="MESH" for b in (x.bound_box[0],x.bound_box[6])])
        gira(R,N,6,34,(10,0,0))
if N=="bolsa":   # bolsa kraft con el código estampado; un fotograma, encuadre de móvil (1080×2337 + margen)
    s=nueva(1188,2571,150,transp=False,mundo=.22); s.world.node_tree.nodes["Background"].inputs[0].default_value=(.06,.09,.17,1); k=mat("k",(1,1,1,1),.86,spec=.2); nt=k.node_tree; b=nt.nodes["Principled BSDF"]; t=nt.nodes.new("ShaderNodeTexImage"); t.image=bpy.data.images.load(B+"/bolsa/kraft.png"); t.extension="EXTEND"; nt.links.new(t.outputs[0],b.inputs["Base Color"])
    W,H=5.2,9.36; nx,ny=180,324; V=[];F=[];U=[]; from mathutils import noise
    def z(x,y):
        p=Vector((x*.5,y*.5,1.7)); a=noise.noise(p*1.1)*.16+abs(noise.noise(p*2.3+Vector((5,0,0))))*-.10+noise.noise(p*6)*.012; d=max(0,(abs(x)-(W/2-.35))/.35); return a-.55*d*d-.06*math.exp(-((y+3.1+.05*x)/.05)**2)
    for j in range(ny+1):
        for i in range(nx+1): x=(i/nx-.5)*W; y=(j/ny-.5)*H; V.append((x*(1-.012*math.sin(y)),y,z(x,y))); U.append((i/nx,j/ny))
    F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
    me=bpy.data.meshes.new("b"); me.from_pydata(V,[],F); u=me.uv_layers.new(); [setattr(u.data[l.index],"uv",U[l.vertex_index]) for l in me.loops]; [setattr(q,"use_smooth",True) for q in me.polygons]; o=bpy.data.objects.new("b",me); s.collection.objects.link(o); me.materials.append(k); o.rotation_euler=(0,math.radians(3),math.radians(-1.6))
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-2.4)); pon(bpy.context.object,mat("pa",lin("#3457b8"),.8))
    luz("AREA",(-7,5,4.2),(0,0,0),980,2.2); luz("AREA",(4,-2,10),(0,0,0),520,6,c=(.8,.88,1)); cam((0,0,20),(0,.05,0),72); saca2("bolsa",0,1,lambda f:None)
if N=="muro":   # muro inca en azul para el cierre: la misma piedra del vídeo 1, de frente y con tres luces que luego se funden (la luz recorre el muro)
    from shapely.geometry import Polygon
    random.seed(21); s=nueva(1188,2112,70,transp=False,mundo=.10); W,H=8.4,14.6
    filas=[]; y=0
    while y<H-.2:
        h=min(random.uniform(.95,1.5),H-y); x=-W/2-random.uniform(0,.8); f=[]
        while x<W/2: w=random.uniform(1.1,2.2); f.append((x,x+w)); x+=w
        filas.append((y,y+h,f)); y+=h
    j=lambda:random.uniform(-.10,.10); pts={}; P=[]
    def pt(x,y): return pts.setdefault((round(x,3),round(y,3)),(x+j(),y+j()*1.3))
    for a,b,f in filas:
        for x0,x1 in f:
            ab=[(x,a) for x in sorted({x0,x1,*[c for A,Bq,g in filas if Bq==a for p in g for c in p if x0<c<x1]})]; ar=[(x,b) for x in sorted({x0,x1,*[c for A,Bq,g in filas if A==b for p in g for c in p if x0<c<x1]},reverse=True)]; P.append(Polygon([pt(*q) for q in ab+ar]).buffer(0))
    def piedra(k):
        m=mat("p",(0,0,0,1),.62,spec=.35); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=5; n.inputs["Detail"].default_value=10; n.inputs["Roughness"].default_value=.7; c=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(c.outputs["Object"],n.inputs["Vector"]); u=nt.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.55; u.inputs["Distance"].default_value=.06; nt.links.new(n.outputs[0],u.inputs["Height"]); nt.links.new(u.outputs[0],b.inputs["Normal"])
        q=nt.nodes.new("ShaderNodeValToRGB"); e=q.color_ramp.elements; e[0].position=.34; e[1].position=.70; e[0].color=tuple(c*.42*k for c in AZUL[:3])+(1,); e[1].color=(.06*k,.19*k,1*k,1); nt.links.new(n.outputs[0],q.inputs[0]); nt.links.new(q.outputs[0],b.inputs["Base Color"]); return m
    ms=[piedra(k) for k in (.55,.75,.95,.65)]
    for p in P:
        q=p.buffer(-.058,join_style=1).buffer(.05,join_style=1)
        if q.is_empty: continue
        q=max(q.geoms,key=lambda g:g.area) if q.geom_type.startswith("Multi") else q; q=q.segmentize(.14); c=list(q.exterior.coords)[:-1]; cx,cy=q.centroid.x,q.centroid.y; cu=bpy.data.curves.new("c","CURVE"); cu.dimensions="2D"; cu.fill_mode="BOTH"; cu.extrude=.42; sp=cu.splines.new("POLY"); sp.points.add(len(c)-1); sp.use_cyclic_u=True
        for i,(x,y) in enumerate(c): sp.points[i].co=(x-cx,y-cy,0,1)
        o=bpy.data.objects.new("s",cu); s.collection.objects.link(o); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target="MESH"); o=bpy.context.object; o.data.materials.clear(); o.data.materials.append(random.choice(ms)); o.location=(cx,cy-H/2,random.uniform(-.07,.07))
        v=o.modifiers.new("v","REMESH"); v.mode="VOXEL"; v.voxel_size=.05; v.use_smooth_shade=True; z=o.modifiers.new("z","SMOOTH"); z.factor=.5; z.iterations=18; tx=bpy.data.textures.new("tx","CLOUDS"); tx.noise_scale=.6; tx.noise_depth=3; dp=o.modifiers.new("dp","DISPLACE"); dp.texture=tx; dp.strength=.15; dp.texture_coords="GLOBAL"
    caja("fondo",(W+2,H+2,.3),(0,0,-.4),mat("fo",(.002,.005,.02,1),.9),0); cam((0,0,24),(0,0,0),48)
    L=luz("AREA",(-7,6,3.4),(0,0,0),1500,2.4); luz("AREA",(3,-4,12),(0,0,0),190,7,c=(.6,.74,1))
    def a(f): L.location=((-7,6,3.4),(0,9.5,3.2),(7,5,3.4))[f]; L.rotation_euler=(Vector((0,.5,0))-Vector(L.location)).to_track_quat("-Z","Y").to_euler()
    saca2("muro",0,3,a)
if N=="monitor":   # de la portada real de atuqcode.com a pantalla completa al escritorio: pared azul con la luz de una ventana
    s=nueva(1080,1920,34,transp=False,mundo=.34); s.world.node_tree.nodes["Background"].inputs[0].default_value=(.26,.33,.52,1)
    pa=mat("pa",lin("#3a66e0"),.92,spec=.15); nt=pa.node_tree; n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=38; n.inputs["Detail"].default_value=6; u=nt.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.10; u.inputs["Distance"].default_value=.03; nt.links.new(n.outputs[0],u.inputs["Height"]); nt.links.new(u.outputs[0],nt.nodes["Principled BSDF"].inputs["Normal"])
    caja("pared",(40,40,.2),(0,0,-2.3),pa,0); Y=-3.05; caja("mesa",(40,.5,9),(0,Y-.25,2.2),mat("me",lin("#e6ebf7"),.42,coat=.25),.06)
    al=mat("al",lin("#c3c9d6"),.3,1.); ng=mat("ng",lin("#08090d"),.25,coat=.6); bl=mat("bl",lin("#eef2fa"),.4,coat=.2); R=vacio("mon")
    SW,SH=6.5,6.5*1620/2880; losa("cu",rr(SW+.26,SH+.26,.2),.16,al,.04,4,R,(0,0,-.1)); losa("fr",rr(SW+.18,SH+.18,.17),.05,ng,.015,3,R,(0,0,0)); ms=mat("sc",(0,0,0,1),1.,img=B+"/web/atq_d_0.png",spec=0.); cara("sc",rr(SW,SH,.09),ms,SW,SH,R,(0,0,.03))
    caja("pie",(1.0,1.9,.14),(0,-2.25,-.55),al,.05,padre=R); losa("base",rr(2.3,1.7,.2),.07,al,.025,3,R,(0,Y+.04,-.3),(math.pi/2,0,0))
    K=vacio("k",(-.75,Y+.06,2.9)); K.rotation_euler=(0,math.radians(3),0); losa("kb",rr(3.5,1.25,.14),.1,al,.03,3,K,(0,0,0),(math.pi/2,0,0))
    for r in range(4):
        x=-1.64
        while x<1.55:
            w=.2 if not(r==3 and -.75<x<.6) else 1.25; w=min(w,1.66-x); caja("t",(w,.06,.21),(x+w/2,.07,-.42+r*.27),bl if (r,round(x,1))!=(1,1.5) else mat("ta",AZUL,.3),.025,3,padre=K); x+=w+.045
    losa("ra",rr(.62,1.0,.3),.17,bl,.07,5,None,(1.72,Y+.1,2.95),(math.pi/2,0,0))
    g,_=gato(.50,(2.62,Y,1.5),0); g.rotation_euler=(-math.pi/2,0,0); g.rotation_euler.rotate_axis("Z",math.radians(-24))
    cil("taza",.34,.66,(-2.75,Y+.33,1.1),bl,(math.pi/2,0,0),bev=.03); cil("cafe",.29,.02,(-2.75,Y+.655,1.1),mat("cf",lin("#1c0f08"),.15,coat=1.),(math.pi/2,0,0)); bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.055,location=(-3.1,Y+.34,1.1),major_segments=48,minor_segments=16); pon(bpy.context.object,bl)
    d=Vector((-.52,.60,.62)).normalized(); q=d.to_track_quat("Z","Y").to_euler(); C=d*15+Vector((.35,.55,-2.2)); G=vacio("gobo",C); G.rotation_euler=q; gm=mat("g",(0,0,0,1),1.,spec=0.); w,h=5.6,9.8; go=[((30,30,.1),(-15-w/2,0,0)),((30,30,.1),(15+w/2,0,0)),((w+.1,30,.1),(0,15+h/2,0)),((w+.1,30,.1),(0,-15-h/2,0)),((.24,h,.1),(0,0,0)),((w,.24,.1),(0,1.5,0))]
    for dim,loc in go: o=caja("g",dim,loc,gm,0,padre=G); o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False
    luz("SUN",C+d*5,C,6.2,ang=.028,c=(1,.97,.92)); luz("AREA",(3,7,12),(0,0,0),620,7,c=(.72,.82,1)); luz("AREA",(-4,5,10),(0,-3,2),520,5,c=(.95,.97,1))
    cam((0,0,10),(0,0,0),58); tb=2*math.tan(s.camera.data.angle_y/2); D0=(SH-.12)/tb+.03
    def a(f):
        e=eio((f-3)/42)+.012*max(0,f-38)/20; p0=Vector((1.67,.0,D0)); m0=Vector((1.67,0,0)); p1=Vector((.0,1.55,32.2)); m1=Vector((0,.12,0)); k=min(1,(f)/40); e=min(e,1.03); z=D0*(32.2/D0)**e; ez=(z-D0)/(32.2-D0)
        s.camera.location=(p0.x*(1-eio(f/34)),p1.y*ez,z); s.camera.rotation_euler=(-math.atan2((p1.y-m1.y)*ez,z),0,0)
    saca2("monitor",F0,F1 or 60,a)
