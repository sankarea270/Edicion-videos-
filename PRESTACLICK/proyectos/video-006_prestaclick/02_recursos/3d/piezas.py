"""Piezas 3D del vídeo 6 v003 (Blender/bpy): celular, mando de consola, cámara, laptop, escudo y bóveda, con la paleta de Prestaclick.
Todo está modelado aquí por código (sin modelos de terceros). Miran hacia −Y; X a la derecha, Z arriba; 1 unidad = 100 px en el plano y=0."""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)
def escena(w, h, muestras=40, borde=None, transp=True):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = muestras; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .06
    s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 4; s.cycles.transmission_bounces = 3; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y, s.render.film_transparent = w, h, transp; s.view_settings.view_transform = "Standard"; s.render.fps = 30; s.render.use_persistent_data = True
    i = s.render.image_settings; i.file_format = "PNG"; i.color_mode = "RGBA" if transp else "RGB"; i.compression = 25
    if borde: s.render.use_border = True; s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = borde
    W = bpy.data.worlds.new("w"); s.world = W; W.use_nodes = True; T = W.node_tree; n = T.nodes; g = n.new("ShaderNodeTexCoord"); x = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB"); m = n.new("ShaderNodeMapRange")
    m.inputs["From Min"].default_value = -1; T.links.new(g.outputs["Generated"], x.inputs[0]); T.links.new(x.outputs["Z"], m.inputs["Value"]); T.links.new(m.outputs[0], r.inputs[0]); T.links.new(r.outputs[0], n["Background"].inputs[0])
    e = r.color_ramp.elements; e[0].position = .2; e[0].color = lin("#0b1f7a"); e[1].position = .95; e[1].color = (1, 1, 1, 1); k = e.new(.5); k.color = lin("#6f86e8"); k = e.new(.62); k.color = lin("#dfe5ff"); n["Background"].inputs[1].default_value = .62
    return s
def mat(c, rug=.4, met=0., coat=0., emi=0., img=None, trans=0.):
    m = bpy.data.materials.new("m"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; c = lin(c) if isinstance(c, str) else c; I = b.inputs
    I["Base Color"].default_value = c; I["Roughness"].default_value = rug; I["Metallic"].default_value = met; I["Coat Weight"].default_value = coat; I["Coat Roughness"].default_value = .04; I["Transmission Weight"].default_value = trans
    if emi: I["Emission Color"].default_value = c; I["Emission Strength"].default_value = emi
    if img:
        t = m.node_tree.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(img); t.extension = "EXTEND"; m.node_tree.links.new(t.outputs[0], I["Emission Color"]); I["Emission Strength"].default_value = .92; I["Base Color"].default_value = (0, 0, 0, 1)
    return m
def nulo(n, padre=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(n, None); bpy.context.scene.collection.objects.link(o); o.parent = padre; o.location = loc; return o
def _fin(o, m, padre, loc, rot=(0, 0, 0)):
    o.data.materials.clear(); o.data.materials.append(m); o.parent = padre; o.location = loc; o.rotation_euler = rot; return o
def rr(w, h, r, n=10):
    P = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(n + 1): a = math.radians(a0 + 90 * i / n); P.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return P
def perfil(P, prof, bev, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), hueco=None, res=5):
    """Silueta P (x,z) con grosor prof (eje Y, centrada) y canto redondeado bev."""
    c = bpy.data.curves.new("c", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max(prof / 2 - bev, .0005); c.bevel_depth = bev; c.bevel_resolution = res; c.offset = -bev
    for Q in [P] + ([hueco] if hueco else []):
        s = c.splines.new("POLY"); s.points.add(len(Q) - 1); s.use_cyclic_u = True
        for p, q in zip(s.points, Q): p.co = (q[0], q[1], 0, 1)
    o = bpy.data.objects.new("c", c); bpy.context.scene.collection.objects.link(o); d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); bpy.data.objects.remove(o)
    me.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o = bpy.data.objects.new("p", me); bpy.context.scene.collection.objects.link(o)
    for f in me.polygons: f.use_smooth = True
    a = o.modifiers.new("e", "EDGE_SPLIT"); a.split_angle = math.radians(38); return _fin(o, m, padre, loc, rot)
def placa(w, h, prof, r, bev, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), hueco=None): return perfil(rr(w, h, r), prof, bev, m, padre, loc, rot, rr(*hueco) if hueco else None)
def cara(w, h, r, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    P = rr(w, h, r); me = bpy.data.meshes.new("f"); me.from_pydata([(x, 0, z) for x, z in P], [], [list(range(len(P)))]); u = me.uv_layers.new()
    for l in me.loops: v = me.vertices[l.vertex_index].co; u.data[l.index].uv = (v.x / w + .5, v.z / h + .5)
    o = bpy.data.objects.new("f", me); bpy.context.scene.collection.objects.link(o); return _fin(o, m, padre, loc, rot)
def torno(P, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), n=72):
    """Pieza de revolución alrededor del eje Y; P = [(radio, y)] (y negativo = hacia la cámara)."""
    V, F = [], []
    for i in range(n):
        a = 2 * math.pi * i / n; V += [(r * math.cos(a), y, r * math.sin(a)) for r, y in P]
    k = len(P)
    for i in range(n):
        for j in range(k - 1): a, b = i * k + j, ((i + 1) % n) * k + j; F.append((a, a + 1, b + 1, b))
    me = bpy.data.meshes.new("t"); me.from_pydata(V, [], F); me.validate(); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("t", me); bpy.context.scene.collection.objects.link(o); a = o.modifiers.new("e", "EDGE_SPLIT"); a.split_angle = math.radians(35); return _fin(o, m, padre, loc, rot)
def disco(r, prof, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.03, n=72):
    b = min(bev, prof * .49, r * .49); A = [(b * math.sin(math.radians(a)), b * math.cos(math.radians(a))) for a in range(0, 91, 18)]
    return torno([(0, -prof / 2)] + [(r - b + s, -prof / 2 + b - c) for s, c in A] + [(r - b + s, prof / 2 - b + c) for s, c in A[::-1]] + [(0, prof / 2)], m, padre, loc, rot, n)
def aro(R, r, m, padre=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=96, minor_segments=20); o = bpy.context.object; o.data.transform(Matrix.Rotation(math.pi / 2, 4, "X"))
    for f in o.data.polygons: f.use_smooth = True
    return _fin(o, m, padre, loc, rot)
def barra(a, b, r, m, padre=None):
    """Cilindro de puntas redondas entre dos puntos."""
    a, b = Vector(a), Vector(b); d = b - a; L = d.length; A = [(r * math.sin(math.radians(t)), r * (1 - math.cos(math.radians(t)))) for t in range(0, 91, 15)]
    o = torno([(s, c) for s, c in A] + [(s, L - c) for s, c in A[::-1]], m, padre, a, n=32); o.rotation_euler = d.to_track_quat("Y", "Z").to_euler(); return o
def bola(r, m, padre=None, loc=(0, 0, 0), esc=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=48, ring_count=24); o = bpy.context.object
    for f in o.data.polygons: f.use_smooth = True
    _fin(o, m, padre, loc); o.scale = esc; return o
def luz(loc, mira, e, tam, c=(1, 1, 1)):
    d = bpy.data.lights.new("l", "AREA"); d.energy = e; d.color = c; d.size = tam; o = bpy.data.objects.new("l", d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
def camara_vista(loc, mira, alto, giro=0):
    """alto = unidades que caben en vertical en el plano de `mira`."""
    s = bpy.context.scene; d = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", d); s.collection.objects.link(o); s.camera = o; o.location = loc; o.rotation_euler = (Vector(mira) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    d.sensor_fit = "VERTICAL"; d.sensor_height = 24; d.lens = 24 * (Vector(mira) - Vector(loc)).length / alto; return o
def paleta():
    return dict(azul=mat("#0a34f0", .28, .35, .8), azulM=mat("#1f4bff", .24, .85), navy=mat("#061a6b", .28, .25, .45), navyO=mat("#030c33", .4, .2, .3), perla=mat("#b6c2f4", .36, .0, .35), plata=mat("#d5dcff", .2, .95), lima=mat("#d3f56a", .28, .0, .8), limaL=mat("#c8f04e", .3, emi=1.15), lav=mat("#bcc7fa", .3, .1, .6),
                goma=mat("#0a1238", .62), negro=mat("#02061c", .12, .0, 1.), blanco=mat("#ffffff", .3, .0, .6), cromo=mat("#eef2ff", .1, 1.))

# ------------------------------------------------------------------ objetos (cada uno centrado en su nulo)
def celular(M, img, padre=None):
    g = nulo("celular", padre); placa(1.5, 3.1, .2, .3, .07, M["azulM"], g); placa(1.42, 3.02, .03, .27, .012, M["negro"], g, (0, -.095, 0)); cara(1.33, 2.86, .22, mat("#000000", .2, coat=.3, img=img), g, (0, -.1115, 0))
    for z, h in ((.75, .34), (.3, .34)): placa(.06, h, .09, .03, .02, M["plata"], g, (-.755, 0, z))
    placa(.06, .5, .09, .03, .02, M["plata"], g, (.755, 0, .5)); return g
def mando(M, padre=None):
    g = nulo("mando", padre); D = [(24, 32), ("q", 13, 31, 10, 44), (4, 68), ("q", 1, 84, 13, 85), ("q", 21, 86, 28, 75), ("q", 32, 69, 38, 69), (62, 69), ("q", 68, 69, 72, 75), ("q", 79, 86, 87, 85), ("q", 99, 84, 96, 68), (90, 44), ("q", 87, 31, 76, 32), ("q", 50, 35, 24, 32)]
    P = [D[0]]
    for d in D[1:]:
        if d[0] == "q":
            a = P[-1]
            for i in range(1, 13): t = i / 12; P.append(((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * d[1] + t * t * d[3], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * d[2] + t * t * d[4]))
        else:
            a = P[-1]; P += [(a[0] + (d[0] - a[0]) * i / 6, a[1] + (d[1] - a[1]) * i / 6) for i in range(1, 7)]
    e = .034; q = lambda x, y: ((x - 50) * e, (56 - y) * e); P = [q(*p) for p in P[:-1]]
    o = perfil(P, .62, .1, M["perla"], g); o.modifiers.clear(); r = o.modifiers.new("r", "REMESH"); r.mode = "VOXEL"; r.voxel_size = .03; r.use_smooth_shade = True; s = o.modifiers.new("s", "SMOOTH"); s.factor = .5; s.iterations = 34; bpy.context.view_layer.update(); d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); o.modifiers.clear(); o.data = me
    F = -.315
    # placa central azul noche con barra de luz lima
    perfil([q(36, 37), q(64, 37), q(61, 53), q(39, 53)], .1, .035, M["navy"], g, (0, F + .015, 0)); placa(.62, .055, .05, .026, .015, M["limaL"], g, (0, F - .03, q(0, 40)[1]))
    x, z = q(23, 49); disco(.36, .07, M["lav"], g, (x, F + .01, z), bev=.03)
    for w, h in ((.46, .15), (.15, .46)): placa(w, h, .16, .045, .035, M["navy"], g, (x, F - .03, z))
    x, z = q(77, 49); disco(.36, .07, M["lav"], g, (x, F + .01, z), bev=.03)
    for dx, dz, m in ((0, .2, "lima"), (.2, 0, "azul"), (0, -.2, "lima"), (-.2, 0, "azul")): disco(.088, .16, M[m], g, (x + dx, F - .045, z + dz), bev=.04, n=40)
    for i, cx in enumerate((38.5, 61.5)):
        x, z = q(cx, 62.5); disco(.255, .1, M["navyO"], g, (x, F + .02, z), bev=.04); s = nulo(f"stick{i}", g, (x, F, z)); disco(.1, .22, M["goma"], s, (0, -.08, 0), bev=.02)
        torno([(0, -.2), (.1, -.2), (.15, -.235), (.185, -.235), (.2, -.215), (.2, -.17), (.16, -.14), (0, -.14)], M["goma"], s); aro(.187, .012, M["lima"], s, (0, -.232, 0))
    for sg in (-1, 1): placa(.7, .3, .36, .11, .07, M["navy"], g, (sg * .9, .05, q(0, 35.5)[1]), (0, sg * .12, 0))
    for dx in (-.42, .42): placa(.14, .06, .06, .028, .015, M["lav"], g, (dx * .55, F - .035, q(0, 48)[1]))
    return g
def camara(M, padre=None):
    g = nulo("camara", padre); placa(2.9, 1.42, .82, .22, .07, M["navyO"], g, (0, 0, -.12)); placa(2.94, .4, .86, .16, .07, M["plata"], g, (0, 0, .62)); perfil([(-.52, 0), (.52, 0), (.36, .36), (-.36, .36)], .74, .08, M["plata"], g, (0, 0, .76)); placa(2.94, .16, .86, .07, .05, M["plata"], g, (0, 0, -.82))
    placa(.5, 1.36, .5, .2, .14, M["goma"], g, (-1.16, -.32, -.12)); placa(.34, .15, .06, .05, .02, M["lima"], g, (1.08, -.42, .62)); placa(.5, .2, .06, .06, .02, M["negro"], g, (0, -.37, .93))
    d = nulo("d", g, (1., 0, .92)); d.rotation_euler = (-math.pi / 2, 0, 0); disco(.25, .2, M["navy"], d, bev=.04); b = nulo("b", g, (-1.05, -.05, .9)); b.rotation_euler = (-math.pi / 2, 0, 0); disco(.2, .14, M["plata"], b, bev=.04); disco(.13, .24, M["lima"], b, bev=.04)
    L = nulo("lente", g, (.12, -.41, -.1)); torno([(0, 0), (.8, 0), (.8, -.1), (.76, -.13), (.74, -.13)], M["plata"], L); torno([(.74, -.1), (.74, -.5), (.71, -.54), (.68, -.54)], M["navy"], L)
    for k in range(40): a = 2 * math.pi * k / 40; barra((.742 * math.cos(a), -.2, .742 * math.sin(a)), (.742 * math.cos(a), -.42, .742 * math.sin(a)), .024, M["goma"], L)
    aro(.7, .022, M["limaL"], L, (0, -.545, 0)); torno([(.68, -.5), (.68, -.78), (.655, -.81), (.6, -.81), (.57, -.76), (.5, -.62), (.46, -.6)], M["negro"], L)
    torno([(0, -.72), (.12, -.715), (.25, -.69), (.38, -.64), (.48, -.6)], mat("#1026b8", .03, .55, 1.), L); disco(.2, .02, mat("#0a0f4a", .05, .3, 1.), L, (0, -.728, 0), bev=.008); bola(.07, mat("#ffffff", .1, emi=1.4), L, (-.2, -.71, .22), (1, .3, .7)); bola(.035, mat("#cfe0ff", .1, emi=1.2), L, (.17, -.72, -.18), (1, .3, 1)); return g
def laptop(M, img, padre=None):
    g = nulo("laptop", padre); b = nulo("base", g, (0, 0, -.95)); b.rotation_euler = (-math.pi / 2, 0, 0)
    # base tumbada: plano local X-Z = ancho-fondo, −Y local = hacia arriba
    placa(3.3, 2.1, .13, .14, .05, M["plata"], b, (0, 0, -1.0)); placa(2.9, 1.02, .03, .06, .01, M["navyO"], b, (0, -.062, -.66)); placa(1.0, .62, .02, .06, .008, M["lav"], b, (0, -.066, -1.62))
    for f in range(4):
        for c in range(12): placa(.2, .2, .05, .04, .015, M["lima"] if (f, c) == (3, 0) else M["navy"], b, (-1.32 + c * .24, -.085, -.29 - f * .245))
    t = nulo("tapa", g, (0, 0, -.93)); t.rotation_euler = (math.radians(-14), 0, 0); placa(3.3, 2.12, .1, .14, .045, M["plata"], t, (0, .03, 1.06)); placa(3.2, 2.02, .02, .11, .008, M["negro"], t, (0, -.022, 1.06)); cara(3.04, 1.86, .06, mat("#000000", .4, coat=.12, img=img), t, (0, -.034, 1.07)); return g
def _escudo(w, h, n=16):
    P = []
    def q(a, c, b):
        for i in range(n): t = i / n; P.append(tuple((1 - t) ** 2 * a[k] + 2 * t * (1 - t) * c[k] + t * t * b[k] for k in (0, 1)))
    a = (0, h * .5); d = (w / 2, h * .32); e = (0, -h * .5); q(a, (w * .22, h * .34), d); q(d, (w * .52, -h * .24), e); q(e, (-w * .52, -h * .24), (-w / 2, h * .32)); q((-w / 2, h * .32), (-w * .22, h * .34), a); return P[::-1]
def escudo(M, padre=None):
    g = nulo("escudo", padre); perfil(_escudo(1.9, 2.24), .42, .12, M["lima"], g, res=8); perfil(_escudo(1.46, 1.74), .2, .05, M["azul"], g, (0, -.17, 0)); barra((-.36, -.32, -.02), (-.08, -.32, -.32), .1, M["blanco"], g); barra((-.08, -.32, -.32), (.42, -.32, .34), .1, M["blanco"], g); return g
def _corazon(k):
    """Corazón de media altura k, con curvas y la punta redondeada (sin vértice, que deforma el bisel)."""
    def bez(a, b, c, d, n=22): return [tuple((1 - t) ** 3 * a[q] + 3 * t * (1 - t) ** 2 * b[q] + 3 * t * t * (1 - t) * c[q] + t ** 3 * d[q] for q in (0, 1)) for t in (i / n for i in range(n))]
    D = bez((0, .56), (.16, .98), (1.06, 1.02), (1.06, .28)) + bez((1.06, .28), (1.06, -.26), (.44, -.62), (.13, -.93)) + bez((.13, -.93), (.06, -1.), (.03, -1.), (0, -1.), 8) + [(0, -1.)]
    return [(x * k, z * k) for x, z in D + [(-x, z) for x, z in D[1:-1][::-1]]][::-1]
def corazon(M, padre=None):
    g = nulo("corazon", padre); perfil(_corazon(1.1), .44, .11, M["lima"], g, res=8); perfil(_corazon(.82), .22, .05, M["azul"], g, (0, -.17, .02)); barra((-.36, -.34, .02), (-.08, -.34, -.27), .1, M["blanco"], g); barra((-.08, -.34, -.27), (.42, -.34, .36), .1, M["blanco"], g); return g
def rueda(M, padre=None, R=1.15):
    g = nulo("rueda", padre); aro(R * .8, .085, M["cromo"], g, (0, -.2, 0)); disco(.33, .34, M["navy"], g, (0, -.16, 0), bev=.07); disco(.17, .12, M["lima"], g, (0, -.36, 0), bev=.04); aro(.33, .03, M["cromo"], g, (0, -.3, 0))
    for k in range(4): a = math.pi / 4 + k * math.pi / 2; c, s = math.cos(a), math.sin(a); barra((.2 * c, -.2, .2 * s), (R * c, -.2, R * s), .075, M["cromo"], g); bola(.17, M["lima"], g, (R * c, -.2, R * s))
    return g
def boveda(M, padre=None):
    """6 × 6, frente en y = −1,3. Devuelve (grupo, puerta, rueda, material del piloto)."""
    g = nulo("boveda", padre); placa(6, 6, 2.6, .62, .22, M["navy"], g, hueco=(4.72, 4.72, .4)); placa(5.6, 5.6, .2, .4, .04, M["navyO"], g, (0, 1.2, 0)); placa(5.06, 5.06, .12, .5, .05, M["cromo"], g, (0, -1.28, 0), hueco=(4.72, 4.72, .4))
    cara(4.72, 4.72, .4, mat("#0a1f8a", .5), g, (0, 1.05, 0)); placa(4.6, .14, 2., .05, .03, M["azulM"], g, (0, 0, -1.1))      # fondo y balda
    for z in (2.27,): placa(3.6, .07, .07, .03, .02, M["limaL"], g, (0, -.6, z))
    for sx in (-1, 1): placa(.8, .42, 1.6, .12, .06, M["navyO"], g, (sx * 2.05, 0, -3.1))
    for sx in (-1, 1):
        for sz in (-1, 1): disco(.1, .1, M["cromo"], g, (sx * 2.62, -1.3, sz * 2.62), bev=.03, n=32)
    p = nulo("puerta", g, (-2.32, -1.32, 0)); placa(4.6, 4.6, .46, .4, .09, M["azul"], p, (2.32, .1, 0)); placa(3.96, 3.96, .06, .34, .02, M["azulM"], p, (2.32, -.15, 0)); aro(1.42, .05, M["cromo"], p, (2.32, -.19, 0)); disco(1.36, .08, M["navy"], p, (2.32, -.16, 0), bev=.03)
    for a in range(0, 360, 45): r = math.radians(a + 22.5); disco(.07, .08, M["cromo"], p, (2.32 + 1.62 * math.cos(r), -.2, 1.62 * math.sin(r)), bev=.025, n=24)
    for z in (-1.4, 0, 1.4): barra((4.5, .1, z), (4.86, .1, z), .14, M["cromo"], p)
    placa(3.7, 3.7, .06, .3, .02, M["navy"], p, (2.32, .34, 0))
    for z in (-1.5, 1.5): barra((-.08, -.12, z - .42), (-.08, -.12, z + .42), .17, M["cromo"], p)
    R = rueda(M, p); R.location = (2.32, -.18, 0); lu = mat("#bcc7fa", .3, coat=.6); disco(.17, .12, M["navyO"], p, (4.1, -.2, 1.78), bev=.03, n=40); disco(.12, .16, lu, p, (4.1, -.22, 1.78), bev=.05, n=40); return g, p, R, lu
