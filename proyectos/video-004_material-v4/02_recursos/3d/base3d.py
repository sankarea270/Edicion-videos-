"""Utilidades de modelado y render con Blender (bpy) para los iconos 3D de Habita: materiales, perfiles con canto redondeado, piezas de torno, luces y cámara.
Miran hacia −Y; X a la derecha, Z arriba; 1 unidad = 100 px en el plano y=0."""
import bpy, bmesh, math, os, sys
from mathutils import Vector, Matrix
def lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]; return tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c) + (1,)
def escena(w, h, muestras=40, borde=None, transp=True, mundo=None, fuerza=.62):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = muestras; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .06
    s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 4; s.cycles.transmission_bounces = 3; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y, s.render.film_transparent = w, h, transp; s.view_settings.view_transform = "Standard"; s.render.fps = 30; s.render.use_persistent_data = True
    i = s.render.image_settings; i.file_format = "PNG"; i.color_mode = "RGBA" if transp else "RGB"; i.compression = 25
    if borde: s.render.use_border = True; s.render.use_crop_to_border = True; s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = borde
    W = bpy.data.worlds.new("w"); s.world = W; W.use_nodes = True; T = W.node_tree; n = T.nodes; g = n.new("ShaderNodeTexCoord"); x = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB"); m = n.new("ShaderNodeMapRange")
    m.inputs["From Min"].default_value = -1; T.links.new(g.outputs["Generated"], x.inputs[0]); T.links.new(x.outputs["Z"], m.inputs["Value"]); T.links.new(m.outputs[0], r.inputs[0]); T.links.new(r.outputs[0], n["Background"].inputs[0])
    e = r.color_ramp.elements; P = mundo or [(.2, "#6d5b47"), (.47, "#cdbfa8"), (.56, "#fff7ea"), (.95, "#cfe4ff")]; e[0].position, e[0].color = P[0][0], lin(P[0][1]); e[1].position, e[1].color = P[-1][0], lin(P[-1][1])
    for q, c in P[1:-1]: k = e.new(q); k.color = lin(c)
    n["Background"].inputs[1].default_value = fuerza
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
