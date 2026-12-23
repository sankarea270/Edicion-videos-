import sys; sys.path.insert(0,"/tmp/claude-0/s/582414060298/scratchpad/atuq/bl"); from lib import *
import numpy as np
N=sys.argv[1]; F0=int(sys.argv[2]); F1=int(sys.argv[3]); PASO=int(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4][0]!="-" else 1
ESC=float([a[2:] for a in sys.argv if a.startswith("-e")][0]) if any(a.startswith("-e") for a in sys.argv) else 1
def S(*a,**k):
    s=nueva(*a,**k); s.render.resolution_percentage=int(100*ESC); return s
BL=lambda:mat("blanco",lin("#e9ebee"),.42,coat=.25); NG=lambda:mat("negro",lin("#0b0c0f"),.22,coat=.7); GR=lambda:mat("gris",lin("#9a9da3"),.35,.0,.3); AZ=lambda r=.3:mat("azul",AZUL,r,coat=.5); CR=lambda:mat("cromo",lin("#c9ccd1"),.12,1.)

def tienda():
    s=S(1080,1300,28,mundo=.38); bl,ng,gr,az=BL(),NG(),GR(),AZ(); vid=mat("vidrio",lin("#1a1d22"),.08,coat=1); luzi=mat("luzi",lin("#f4f5f7"),.6,emi=.9)
    R=bpy.data.objects.new("R",None); s.collection.objects.link(R)
    caja("cuerpo",(3.2,1.7,2.5),(0,0,1.25),bl,.05,padre=R); caja("zoc",(3.36,1.86,.18),(0,0,.09),ng,.03,padre=R); caja("cor",(3.44,1.94,.16),(0,0,2.56),ng,.04,padre=R)
    caja("hv",(1.62,.12,1.22),(-.62,-.85,1.0),ng,.03,padre=R); caja("v",(1.46,.1,1.06),(-.62,-.89,1.0),luzi,.01,padre=R)
    for i,(x,h,k) in enumerate([(-1.12,.42,0),(-.82,.62,1),(-.45,.34,2),(-.12,.52,0)]):
        (cil(f"p{i}",.11,h,(x,-.965,.5+h/2),[gr,ng,gr][k],bev=.03,padre=R) if i%2 else caja(f"p{i}",(.24,.08,h),(x,-.965,.5+h/2),[ng,gr,az][k],.03,padre=R))
    caja("est",(1.46,.14,.05),(-.62,-.95,.48),ng,.01,padre=R)
    caja("hp",(.86,.12,1.86),(.93,-.85,.98),ng,.03,padre=R); caja("pu",(.72,.08,1.7),(.93,-.9,.96),vid,.02,padre=R); cil("ti",.03,.5,(.68,-.99,.95),CR(),padre=R)
    n=9; an=3.5/n
    for i in range(n):
        m=ng if i%2 else bl; x=-1.75+an*(i+.5); caja(f"t{i}",(an,.98,.06),(x,-1.2,1.98),m,.012,rot=(math.radians(28),0,0),padre=R)
        o=cil(f"f{i}",an/2,.055,(x,-1.63,1.74),m,rot=(math.pi/2,0,0),v=48,padre=R)
    caja("let",(2.5,.12,.5),(0,-.9,2.95),ng,.05,padre=R)
    for x in(-.9,.9): caja("pp",(.06,.06,.3),(x,-.8,2.7),ng,.0,padre=R)
    t=texto("tu negocio",.36,mat("tx",lin("#ffffff"),.5,emi=.7),.012,.002,"hg800.ttf",.94,"CENTER",(0,-.975,2.84),(math.pi/2,0,0),R)
    g,_=gato(.62,(1.12,.15,2.64),math.radians(-14)); g.parent=R
    piso(0); luz("AREA",(-4,-6,7),(0,0,1),480,3); luz("AREA",(5,-3,3),(0,0,1.4),90,3); luz("AREA",(2,5,5),(0,0,2),300,2)
    def an_(f):
        s.frame_set(1+int(f*.45)); k=eo(f/34); R.rotation_euler=(0,0,math.radians(-46+22*k+f*.09)); cam((0,-13.5,2.9),(.12,0,2.2),48)
        R.location=(0,0,.0)
    saca("tienda",F0,F1,an_,PASO)

def lupa():
    s=S(1000,1400,64,mundo=.75); ng=NG(); cr=CR()
    bpy.ops.mesh.primitive_torus_add(major_radius=1.5,minor_radius=.11,major_segments=160,minor_segments=32); o=bpy.context.object; pon(o,ng); o.scale=(1,1,1.5); [setattr(p,"use_smooth",True) for p in o.data.polygons]
    bpy.ops.mesh.primitive_torus_add(major_radius=1.4,minor_radius=.045,major_segments=160,minor_segments=24); o=bpy.context.object; pon(o,cr); o.location=(0,0,.1); [setattr(p,"use_smooth",True) for p in o.data.polygons]
    e=bpy.data.objects.new("e",None); s.collection.objects.link(e); e.rotation_euler=(0,0,math.radians(-52))
    cil("c1",.1,.5,(1.82,0,0),cr,(0,math.pi/2,0),padre=e); cil("c2",.17,.16,(2.1,0,0),cr,(0,math.pi/2,0),bev=.03,padre=e); cil("m",.21,2.3,(3.3,0,0),ng,(0,math.pi/2,0),bev=.09,padre=e); cil("c3",.215,.08,(2.35,0,0),cr,(0,math.pi/2,0),bev=.02,padre=e)
    luz("AREA",(-4,4,7),(0,0,0),500,2.5); luz("AREA",(5,1,4),(1,-1,0),260,2); luz("AREA",(0,-6,5),(1,-2,0),200,3)
    s.view_layers[0].use_pass_z=False; cam((1.02,-1.45,16),(1.02,-1.45,0),50,orto=7.2); saca("lupa",0,1)

def muro():
    from shapely.geometry import Polygon,box; from shapely import affinity; from shapely.ops import unary_union
    random.seed(7); s=S(1080,1500,36); W,H=9.2,6.2
    # piedra de doce ángulos (Hatun Rumiyoc): doce vértices, encajada entre las vecinas
    doce=Polygon([(-1.30,-.62),(-.62,-.78),(-.60,-1.02),(.52,-1.04),(.55,-.80),(1.22,-.70),(1.34,.22),(1.02,.30),(.98,.72),(-.88,.80),(-.94,.42),(-1.36,.34)])
    doce=affinity.translate(affinity.scale(doce,1.12,1.12),.1,2.75)
    filas=[]; y=0
    while y<H-.2:
        h=random.uniform(.78,1.12); h=min(h,H-y); x=-W/2-random.uniform(0,.8); f=[]
        while x<W/2: w=random.uniform(.95,1.75); f.append((x,x+w)); x+=w
        filas.append((y,y+h,f)); y+=h
    j=lambda:random.uniform(-.07,.07); P=[]; pts={}
    def pt(x,y): return pts.setdefault((round(x,3),round(y,3)),(x+j(),y+j()*1.3 if .1<y<H-.1 else y))
    for a,b,f in filas:
        cort=[c for A,B,g in filas if A==b or B==a for p in g for c in p]
        for x0,x1 in f:
            ab=[(x,a) for x in sorted({x0,x1,*[c for A,B,g in filas if B==a for p in g for c in p if x0<c<x1]})]; ar=[(x,b) for x in sorted({x0,x1,*[c for A,B,g in filas if A==b for p in g for c in p if x0<c<x1]},reverse=True)]
            P.append(Polygon([pt(*q) for q in ab+ar]).buffer(0))
    out=[]
    for p in P:
        d=p.difference(doce); d=max(d.geoms,key=lambda g:g.area) if d.geom_type.startswith("Multi") else d
        if d.area>.12: out.append((d,0))
        elif out: pass
    out.append((doce,1)); az=mat("az",AZUL,.55,coat=.15)
    def piedra(t):
        m=mat("p",(t,t,t*1.02,1),.82); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; n=nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value=9; n.inputs["Detail"].default_value=9; n.inputs["Roughness"].default_value=.68; c=nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(c.outputs["Object"],n.inputs["Vector"]); u=nt.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value=.5; u.inputs["Distance"].default_value=.05; nt.links.new(n.outputs[0],u.inputs["Height"]); nt.links.new(u.outputs[0],b.inputs["Normal"])
        r=nt.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value=.3; r.inputs[2].default_value=.75; r.inputs[3].default_value=t*.55; r.inputs[4].default_value=t*1.35; nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],b.inputs["Base Color"]); return m
    def pied_az():
        m=piedra(.3); nt=m.node_tree; b=nt.nodes["Principled BSDF"]; b.inputs["Base Color"].links and nt.links.remove(b.inputs["Base Color"].links[0]); b.inputs["Roughness"].default_value=.62; n=[x for x in nt.nodes if x.type=="TEX_NOISE"][0]; q=nt.nodes.new("ShaderNodeValToRGB"); q.color_ramp.elements[0].position=.32; q.color_ramp.elements[1].position=.72; q.color_ramp.elements[0].color=tuple(c*.5 for c in AZUL[:3])+(1,); q.color_ramp.elements[1].color=(.075,.21,1,1); nt.links.new(n.outputs[0],q.inputs[0]); nt.links.new(q.outputs[0],b.inputs["Base Color"]); [setattr(x.inputs["Strength"],"default_value",.8) for x in nt.nodes if x.type=="BUMP"]; return m
    ms=[piedra(t) for t in (.12,.18,.25,.15)]; pa=pied_az(); R=bpy.data.objects.new("R",None); s.collection.objects.link(R)
    for k,(p,e) in enumerate(out):
        q=p.buffer(-.07,join_style=1).buffer(.055,join_style=1)
        if q.is_empty: continue
        q=max(q.geoms,key=lambda g:g.area) if q.geom_type.startswith("Multi") else q; q=q.segmentize(.12); c=list(q.exterior.coords)[:-1]; cx,cy=q.centroid.x,q.centroid.y
        cu=bpy.data.curves.new("c","CURVE"); cu.dimensions="2D"; cu.fill_mode="BOTH"; cu.extrude=.42
        sp=cu.splines.new("POLY"); sp.points.add(len(c)-1); sp.use_cyclic_u=True
        for i,(x,y) in enumerate(c): sp.points[i].co=(x-cx,y-cy,0,1)
        o=bpy.data.objects.new("s",cu); s.collection.objects.link(o); bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target="MESH"); o=bpy.context.object
        o.data.materials.clear(); o.data.materials.append(pa if e else random.choice(ms)); o.parent=R; o.location=(cx,random.uniform(-.06,.06)-(.13 if e else 0),cy); o.rotation_euler=(math.pi/2,0,0)
        v=o.modifiers.new("v","REMESH"); v.mode="VOXEL"; v.voxel_size=.04; v.use_smooth_shade=True; z=o.modifiers.new("z","SMOOTH"); z.factor=.5; z.iterations=26
        tx=bpy.data.textures.new("tx","CLOUDS"); tx.noise_scale=.55; tx.noise_depth=3; dp=o.modifiers.new("dp","DISPLACE"); dp.texture=tx; dp.strength=.13; dp.texture_coords="GLOBAL"
    caja("fondo",(W,.3,H-.1),(0,.35,H/2),mat("fo",(.01,.01,.012,1),.9),0,padre=R)
    g,_=gato(1.02,(1.75,.0,H-.03),math.radians(-24)); g.parent=R
    luz("SUN",(-6,-5,9),(0,0,2.5),4.2,ang=.03); luz("AREA",(6,-6,4),(0,0,3),260,4)
    s.frame_set(1); cam((0,-20,5.2),(0,0,5.6),36)
    def a(f): s.frame_set(1+int(f*.6)); cam((-1.6+eo(f/60)*1.9+f*.006,-20,5.2),(.1,0,5.55),54)
    saca("muro",F0,F1,a,PASO)

def laptop():
    s=S(1080,1200,28); cu=mat("cu",lin("#b9bcc2"),.3,.9); ng=NG(); te=mat("te",lin("#15171b"),.5); pan=mat("pan",(0,0,0,1),.2,img=ROOT+"/cap/laptop2.png")
    B=bpy.data.objects.new("B",None); s.collection.objects.link(B); caja("base",(4.4,3.0,.13),(0,0,.065),cu,.05,padre=B); caja("hueco",(3.9,1.42,.02),(0,.42,.128),te,.01,padre=B); caja("tp",(1.35,.86,.01),(0,-.88,.13),mat("tp",lin("#a5a8ae"),.35,.8),.004,padre=B)
    for r in range(5):
        n=[14,14,13,12,1][r]; an=3.74/n
        for c in range(n if r<4 else 1):
            w=an-.05 if r<4 else 1.7; x=-1.87+an*(c+.5) if r<4 else 0; caja("k",(w,.2,.035),(x,1.0-r*.26,.142),ng,.018,2,padre=B)
    T=bpy.data.objects.new("T",None); s.collection.objects.link(T); T.parent=B; T.location=(0,1.46,.13); caja("tapa",(4.4,.08,2.86),(0,0,1.43),cu,.04,padre=T); caja("mar",(4.32,.02,2.78),(0,-.045,1.43),ng,.02,padre=T)
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(4.14,2.5875,1); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.058,1.44); o.parent=T; pon(o,pan)
    piso(0); luz("AREA",(-5,-4,8),(0,0,.5),650,4); luz("AREA",(6,2,5),(0,0,1),350,3)
    def a(f):
        k=eo(f/30); T.rotation_euler=(math.radians(88*(1-k)-14*k),0,0); B.rotation_euler=(0,0,math.radians(34-16*eo(f/45)-f*.05)); cam((0,-12.2+eo(f/50)*1.0,4.2),(0,.3,1.2),45)
    saca("laptop",F0,F1,a,PASO)

def linea():
    s=S(1080,1400,28,mundo=.35); bl,ng,az=BL(),NG(),AZ(); pan=mat("pan",(0,0,0,1),.2,img=ROOT+"/cap/tienda.png"); R=bpy.data.objects.new("R",None); s.collection.objects.link(R)
    caja("tel",(2.3,.24,4.7),(0,0,2.35),ng,.115,8,padre=R); bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(2.1,4.5,1); o.rotation_euler=(math.pi/2,0,0); o.location=(0,-.124,2.35); o.parent=R; pon(o,pan)
    n=7; an=2.86/n
    for i in range(n):
        m=az if i%2==0 else bl; x=-1.43+an*(i+.5); caja(f"t{i}",(an,1.0,.07),(x,-.52,4.36),m,.014,rot=(math.radians(32),0,0),padre=R); cil(f"f{i}",an/2,.065,(x,-.95,4.08),m,rot=(math.pi/2,0,0),v=48,padre=R)
    caja("ri",(2.9,.16,.14),(0,-.08,4.66),ng,.03,padre=R)
    P=bpy.data.objects.new("P",None); s.collection.objects.link(P); P.parent=R; P.location=(0,-.72,3.62); Q=bpy.data.objects.new("Q",None); s.collection.objects.link(Q); Q.parent=P; Q.location=(0,0,-.72)
    for x in(-.62,.62): cil("cu",.016,.62,(x*.55,0,-.24),CR(),(0,math.atan2(-x*.45,.6),0),padre=P)
    caja("c1",(1.94,.05,.66),(0,.026,0),ng,.02,padre=Q); caja("c2",(1.94,.05,.66),(0,-.026,0),az,.02,padre=Q); w=mat("w",(1,1,1,1),.5,emi=.6)
    texto("abierto",.45,w,.006,.001,"hg900.ttf",.93,"CENTER",(0,-.056,-.135),(math.pi/2,0,0),Q); texto("cerrado",.43,w,.006,.001,"hg900.ttf",.93,"CENTER",(0,.056,-.13),(math.pi/2,0,math.pi),Q)
    g,_=gato(.72,(1.75,-.55,0),math.radians(-32)); piso(0); luz("AREA",(-4,-6,8),(0,0,2.4),620,3); luz("AREA",(6,-2,4),(0,0,2.4),330,3); luz("AREA",(-2,5,6),(0,0,3),500,3)
    def a(f):
        s.frame_set(1+int(f*.5)); R.rotation_euler=(0,0,math.radians(-34*(1-eo(f/28))+16-f*.06)); t=(f-GI)/30; k=eio(t/.55); Q.rotation_euler=(0,0,math.pi*(1-k)); P.rotation_euler=(0,.16*math.exp(-max(0,t)*1.6)*math.sin(max(0,t)*9)+.05*math.sin(f*.13)*(t<0),0); cam((0,-14,2.9),(.3,0,2.42),52)
    GI=20; saca("linea",F0,F1,a,PASO)

def gato3d(modo):
    s=S(1080,1300,28 if modo=="sol" else 14,mundo=.25); g,ob=gato(1,(0,0,0),0); s.frame_set(1); P=bpy.data.objects.new("P",None); s.collection.objects.link(P); g.parent=P
    if modo=="mal":
        m=mat("mal",AZUL,.5,emi=1.6)
        for o in ob:
            if o.type!="MESH": continue
            if o.name.startswith("GatoLogo"): d=o.modifiers.new("d","DECIMATE"); d.ratio=.05
            elif "Ojo" in o.name or "Oreja" in o.name: pass
            else: o.hide_render=True; continue
            w=o.modifiers.new("w","WIREFRAME"); w.thickness=.012; w.use_replace=True; w.use_even_offset=False; o.data.materials.clear(); o.data.materials.append(m)
    else: piso(0); luz("AREA",(-4,-5,7),(0,0,1.2),650,2.5); luz("AREA",(5,2,4),(0,0,1.4),700,2,c=(.55,.68,1)); luz("AREA",(-4,5,3),(0,0,1.4),500,2)
    def a(f): s.frame_set(1); P.rotation_euler=(0,0,math.radians(-70+115*eio(f/75)*.8+f*.5)); cam((0,-9.6,1.75),(0,0,1.28),64)
    saca("gato_"+modo,F0,F1,a,PASO)

def maquina():
    s=S(1080,1200,28); bl,ng,gr,az=BL(),NG(),GR(),AZ(.35); R=bpy.data.objects.new("R",None); s.collection.objects.link(R)
    caja("banda",(16,1.5,.22),(0,0,1.0),ng,.1,padre=R); caja("lat",(16,1.72,.12),(0,0,.98),bl,.03,padre=R)
    ro=[cil("ro",.085,1.6,(x*.55-8,0,.82),CR(),(math.pi/2,0,0),v=32,padre=R) for x in range(30)]
    for x in(-6,-3.2,3.2,6): caja("pa",(.16,1.3,.9),(x,0,.45),bl,.03,padre=R)
    caja("mq",(2.3,2.1,2.3),(0,0,2.1),bl,.16,8,padre=R); caja("bo1",(.06,1.3,1.02),(-1.14,0,1.6),mat("n2",(0,0,0,1),.9),.0,padre=R); caja("bo2",(.06,1.3,1.02),(1.14,0,1.6),mat("n3",(0,0,0,1),.9),.0,padre=R); caja("te",(2.0,1.8,.12),(0,0,3.3),ng,.05,padre=R)
    im=bpy.data.images.load(ROOT+"/cap/marca.png"); m=bpy.data.materials.new("mk"); m.use_nodes=True; nt=m.node_tree; t=nt.nodes.new("ShaderNodeTexImage"); t.image=im; b=nt.nodes["Principled BSDF"]; nt.links.new(t.outputs[0],b.inputs["Base Color"]); nt.links.new(t.outputs[1],b.inputs["Alpha"]); b.inputs["Roughness"].default_value=.5
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(1.0*826/1288,1.0,1); o.scale=o.scale*1.15; o.rotation_euler=(math.pi/2,0,0); o.location=(0,-1.056,2.3); o.parent=R; pon(o,m)
    lu=[cil("lu",.075,.05,(-.3+.3*k,-1.06,1.36),mat(f"lu{k}",AZUL if k==1 else lin("#c4c7cc"),.4,emi=2 if k==1 else 0),(math.pi/2,0,0),padre=R) for k in range(3)]
    rng=np.random.default_rng(3); ro_=[]; cu_=[]
    for i in range(9):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.46); o=bpy.context.object; v=np.array([p.co[:] for p in o.data.vertices]); v*=1+rng.uniform(-.2,.14,(len(v),1)); 
        for p,q in zip(o.data.vertices,v): p.co=q
        pon(o,gr); o.parent=R; ro_.append(o); cu_.append(caja("cu",(.78,.78,.78),(0,0,0),az,.09,6,padre=R))
    piso(0); luz("AREA",(-4,-7,8),(0,0,1.6),560,3); luz("AREA",(6,-4,4),(0,0,1.6),250,3); luz("AREA",(0,6,7),(0,0,2),500,3)
    def a(f):
        d=f*.062
        for i,(r,c) in enumerate(zip(ro_,cu_)):
            x=-7.6+i*1.62+d; r.location=(x,0,1.5); r.rotation_euler=(i*1.3,i*.7,i*2.1); c.location=(x,0,1.505); r.hide_render=x>0; c.hide_render=x<=0
        for q in ro: q.rotation_euler=(math.pi/2,f*.6,0)
        R.rotation_euler=(0,0,math.radians(-26+f*.05)); cam((0,-13,4.4),(.05,0,1.75),50)
    saca("maquina",F0,F1,a,PASO)

def poster():
    s=S(1080,1920,28,False,.3); s.world.node_tree.nodes["Background"].inputs[0].default_value=(.42,.48,.75,1); pa=mat("pared",(.040,.135,.86,1),.9,spec=.05); le=mat("letra",lin("#f4f6f9"),.8,spec=.05); ng=mat("ng",lin("#0a0c12"),.8,spec=.1)
    R=bpy.data.objects.new("R",None); s.collection.objects.link(R); R.rotation_euler=(0,0,math.radians(GI)); R.location=(X0,0,0)
    caja("pared",(90,.1,60),(20,.05,20),pa,0,padre=R); bpy.ops.mesh.primitive_plane_add(size=120); pon(bpy.context.object,pa)
    W=8.9; z=12.95; L=[]
    for tx,m,fu,gap in (("curiosos",le,"hg900.ttf",.42),("como un gato",ng,"hg800.ttf",.78),("precisos",le,"hg900.ttf",.34),("como el código",ng,"hg800.ttf",0)):
        o=texto(tx,1,m,.09,0,fu,.92,"LEFT",(0,0,0),(math.pi/2,0,0),R); bpy.context.view_layer.update(); x0,x1=min(v[0] for v in o.bound_box),max(v[0] for v in o.bound_box); y0,y1=min(v[1] for v in o.bound_box),max(v[1] for v in o.bound_box)
        e=W/(x1-x0); o.scale=(e,e,1); o.location=(-x0*e,0,z-y1*e); z-=(y1-y0)*e+gap; L.append(o)
    print("base",z)
    g,_=gato(1.62,GP,math.radians(-40)); luz("SUN",(-3.0,-10,7.5),(0,0,0),1.7,ang=.03); d=luz("SPOT",(.2,-11.5,.7),(1.4,0,5.6),5600); d.data.spot_size=2.0; d.data.shadow_soft_size=.12; d.data.spot_blend=.8
    def a(f):
        s.frame_set(int(1+f*1.05))
        for o,t in zip(L,TT): k=eo((f-t)/13); o.location.y=.22*(1-k)+(-.06)*k
        k=f/120; cam((-1.5+k*.9,-21+k*1.6,3.6),(.62+k*.1,0,5.75),31)
    TT=(1,16,43,57); saca("poster",F0,F1,a,PASO)
GI=24; X0=-2.98; GP=(1.55,-4.2,0)

def idea():
    s=S(1080,1200,28); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=6,radius=1.35); o=bpy.context.object; [setattr(p,"use_smooth",True) for p in o.data.polygons]; m=mat("m",lin("#0b0c0f"),.16,coat=.8); pon(o,m); V=np.array([v.co[:] for v in o.data.vertices]); U=V/np.linalg.norm(V,axis=1,keepdims=True)
    rng=np.random.default_rng(11); K=[(rng.normal(size=3)*f,rng.uniform(0,6.3),a,rng.uniform(.6,1.3)) for f,a in((1.3,.34),(1.6,.3),(2.2,.2),(2.9,.13),(3.8,.07),(2.0,.2))]
    piso(-1.75); luz("AREA",(-4,-5,7),(0,0,0),700,3); luz("AREA",(5,-3,3),(0,0,0),380,2.5); luz("AREA",(0,6,4),(0,0,0),600,3); bs=m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]; n0=np.array(lin("#0b0c0f")); n1=np.array(AZUL)
    def a(f):
        k=eio((f-FO)/20); am=(1-k); d=sum(A*np.sin(U@w+p+f/30*v*2.2) for w,p,A,v in K)*am; q=V*(1+d)[:,None]; q[:,2]=np.maximum(q[:,2],-1.75); o.data.vertices.foreach_set("co",q.astype(np.float32).ravel()); o.data.update()
        o.rotation_euler=(0,0,f*.02); kk=eio((f-FO-2)/16); bs.default_value=tuple(n0*(1-kk)+n1*kk); cam((0,-10.5,1.0),(0,0,-.1),42)
    FO=85; saca("idea",F0,F1,a,PASO)
{"tienda":tienda,"lupa":lupa,"muro":muro,"laptop":laptop,"linea":linea,"gsol":lambda:gato3d("sol"),"gmal":lambda:gato3d("mal"),"maquina":maquina,"poster":poster,"idea":idea}[N]()
