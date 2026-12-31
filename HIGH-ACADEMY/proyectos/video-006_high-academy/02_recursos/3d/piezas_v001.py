"""Piezas 3D del vídeo 6 v001 (Blender/Cycles, modeladas por código, imágenes fijas que mueve montar_v001.py).
- plaza: letras corpóreas 4.º 5.º 1.º 2.º 3.º con la cámara y el sol de la toma T2 (altura 1,12 m, focal 1600 px, sol alto por la izquierda) → pieza y sombra por separado.
- aula: carpetas unipersonales con su sombra, 35 (5×7) y 15 (3×5); el fondo azul marino lo pone montar_v001.py. Es una ilustración, no un aula de la academia.
- cifra: «35» que gira y se vuelve «15».
Uso: python piezas_v001.py <salida> plaza|aula|cifra [desde hasta]   (requiere bpy; HILOS=n)"""
import bpy, bmesh, sys, os, math, time
from mathutils import Vector
OUT, QUE, NUM = sys.argv[1], sys.argv[2], [int(a) for a in sys.argv[3:]]; FT = os.environ["FUENTE"]; os.makedirs(OUT, exist_ok=True); W, H = 1080, 1920
def lin(h): return tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
def mat(n, col, ru=.5, me=0., cl=0.):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = lin(col); b.inputs["Roughness"].default_value = ru; b.inputs["Metallic"].default_value = me; b.inputs["Coat Weight"].default_value = cl; return m
def escena(mu, fz, sp=64):
    bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.device = "CPU"; s.cycles.samples = sp; s.cycles.use_denoising = True; s.cycles.max_bounces = 5; s.render.resolution_x, s.render.resolution_y = W, H; s.render.film_transparent = True
    s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("HILOS", 2)); s.view_settings.view_transform = "Standard"; s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA"
    w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; b = w.node_tree.nodes["Background"]; b.inputs[0].default_value = lin(mu); b.inputs[1].default_value = fz; return s
def camara(pos, rx, f):
    c = bpy.data.cameras.new("c"); c.sensor_fit = "HORIZONTAL"; c.sensor_width = 36; c.lens = f * 36 / W; o = bpy.data.objects.new("c", c); bpy.context.collection.objects.link(o); o.location = pos; o.rotation_euler = (rx, 0, 0); bpy.context.scene.camera = o; return o
def glifo(t):      # malla plana de un texto: puntos (x, z, fondo −.1…+.1)
    c = bpy.data.curves.new("t", "FONT"); c.body = t; c.font = bpy.data.fonts.load(FT); c.size = 1; c.extrude = .1; c.resolution_u = 14; o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o); bpy.data.objects.remove(o); return me
def une(L, gr, frente, canto, bisel=.012):      # L: (malla, escala, x, z) en metros; una sola pieza en pie, cara hacia −Y
    bm = bmesh.new(); X = []
    for me, e, x0, z0 in L:
        for v in me.vertices: x, y, z = v.co; v.co = (x * e + x0, -z * gr / .2, y * e + z0); X.append(v.co.x)
        bm.from_mesh(me)
    cx = (min(X) + max(X)) / 2; [setattr(v.co, "x", v.co.x - cx) for v in bm.verts]; bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("p"); bm.to_mesh(me); bm.free(); me.materials.append(frente); me.materials.append(canto)
    for p in me.polygons: p.material_index = 0 if p.normal.y < -.9 else 1
    o = bpy.data.objects.new("t", me); bpy.context.collection.objects.link(o); b = o.modifiers.new("b", "BEVEL"); b.width = bisel; b.segments = 3; b.limit_method = "ANGLE"; b.angle_limit = math.radians(50); b.material = -1; return o, max(X) - min(X)
def caja_(me): xs = [v.co.x for v in me.vertices]; ys = [v.co.y for v in me.vertices]; return min(xs), max(xs), min(ys), max(ys)
def texto(s, alto, gr, frente, canto, bisel=.012): m = glifo(s); a, b, c, d = caja_(m); e = alto / (d - c); return une([(m, e, 0, -c * e)], gr, frente, canto, bisel)
def ordinal(d, alto, gr, frente, canto):      # «4.º» compuesto como rótulo: la º volada, pequeña, y el punto debajo
    m, v, p = glifo(d), glifo("º"), glifo("."); a, b, c, t = caja_(m); e = alto / (t - c); x = (b * e) + .035 * alto; a2, b2, c2, d2 = caja_(v); e2 = .40 * alto / (d2 - c2); w = (b2 - a2) * e2; a3, b3, c3, d3 = caja_(p); e3 = .21 * alto / (d3 - c3)
    return une([(m, e, 0, -c * e), (v, e2, x - a2 * e2, alto - d2 * e2), (p, e3, x + w * .5 - (a3 + b3) / 2 * e3, -c3 * e3)], gr, frente, canto)
def suelo(m, catch):
    bpy.ops.mesh.primitive_plane_add(size=60); o = bpy.context.object; o.data.materials.append(m); o.is_shadow_catcher = catch; return o
def recorte(s, cam, objs, sombra=.0, m=26):      # solo se calcula la zona del objeto
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); P = [wv(s, cam, o.matrix_world @ Vector(c) + Vector((d * sombra, d * sombra * .6, 0))) for o in objs for c in o.bound_box for d in (0, 1)]; r = s.render; r.use_border = True; r.use_crop_to_border = False
    r.border_min_x = max(0, min(p.x for p in P) - m / W); r.border_max_x = min(1, max(p.x for p in P) + m / W); r.border_min_y = max(0, min(p.y for p in P) - m / H); r.border_max_y = min(1, max(p.y for p in P) + m / H)
def foto(s, n): t = time.time(); s.render.filepath = f"{OUT}/{n}.png"; bpy.ops.render.render(write_still=True); print("FOTO", n, round(time.time() - t, 1), "s", flush=True)
def sol(d, e, ang, col): l = bpy.data.lights.new("s", "SUN"); l.energy = e; l.angle = math.radians(ang); l.color = lin(col)[:3]; o = bpy.data.objects.new("s", l); bpy.context.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat("-Z", "Y").to_euler()
def area(p, a, e, t, col): l = bpy.data.lights.new("a", "AREA"); l.energy = e; l.size = t; l.color = lin(col)[:3]; o = bpy.data.objects.new("a", l); bpy.context.collection.objects.link(o); o.location = p; o.rotation_euler = (Vector(a) - Vector(p)).to_track_quat("-Z", "Y").to_euler()

if QUE == "plaza":
    F, YH, HC = 1600, 890, 1.12
    # nombre: texto, x (px en el fotograma de referencia), y de la base (px), alto (m)
    L = [("n4", "4", 222, 1470, .62), ("n5", "5", 838, 1470, .62), ("n1", "1", 178, 1632, .43), ("n2", "2", 512, 1632, .43), ("n3", "3", 874, 1632, .43)]
    for i, (n, t, x, y, h) in enumerate(L):
        if NUM and not (NUM[0] <= i < NUM[1]): continue
        s = escena("#dfe6f2", .55, 56); cam = camara((0, 0, HC), math.pi / 2 - math.atan((960 - YH) / F), F); fr, ca = mat("f", "#fbfaf6", .42, 0, .25), mat("c", "#143a78", .38, 0, .3); o, an = ordinal(t, h, .16, fr, ca)
        Z = HC * F / (y - YH); o.location = ((x - 540) / F * Z, Z + .085, 0); sol((.545, .42, -1.55), 7.5, .6, "#fff1da"); g = suelo(mat("p", "#c98a63", .9), True); recorte(s, cam, [o], .3)
        g.hide_render = True; foto(s, n); g.hide_render = False; o.visible_camera = False; foto(s, n + "_sombra"); print(n, "ancho", round(an, 2), "m", round(an * F / Z), "px")

MAD, MAD2, TUB = "#d79a55", "#e2ab67", "#20304f"
def carpeta():
    """Carpeta unipersonal: asiento y respaldo de madera, estructura de tubo y tablero para escribir (mira hacia −Y, hacia la cámara de la clase)."""
    ma, m2, tu, pa, az = mat("m", MAD, .42, 0, .35), mat("m2", MAD2, .36, 0, .45), mat("t", TUB, .35, .55), mat("pa", "#ffffff", .8), mat("az", "#1D5BA6", .5); R = []
    def caja(d, p, m, r=.02, rx=0, rz=0):
        bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object; o.scale = d; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.location = p; o.rotation_euler = (rx, 0, rz); o.data.materials.append(m); b = o.modifiers.new("b", "BEVEL"); b.width = r; b.segments = 4; R.append(o)
        for q in o.data.polygons: q.use_smooth = True
        return o
    def tubo(P, r=.014):
        c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = 3; q = c.splines.new("POLY"); q.points.add(len(P) - 1)
        for a, b in zip(q.points, P): a.co = (*b, 1)
        o = bpy.data.objects.new("t", c); bpy.context.collection.objects.link(o); o.data.materials.append(tu); R.append(o)
    caja((.42, .40, .022), (0, 0, .45), ma, .01, math.radians(-3)); caja((.42, .02, .24), (0, .225, .77), ma, .009, math.radians(-10))      # asiento, respaldo
    for x in (-.19, .19): tubo([(x, -.17, 0), (x, -.17, .44), (x, .17, .44), (x, .25, .88)]); tubo([(x, .17, .44), (x, .21, 0)])
    tubo([(-.19, -.16, .15), (.19, -.16, .15)], .010); tubo([(-.19, .2, .15), (.19, .2, .15)], .010); tubo([(.19, .16, .44), (.25, .1, .68), (.24, -.22, .70)]); tubo([(.19, -.17, .3), (.24, -.2, .69)])
    caja((.34, .50, .02), (.13, -.17, .72), m2, .009, 0, 0); caja((.20, .28, .008), (.12, -.18, .736), pa, .002, 0, .12); caja((.012, .17, .012), (.255, -.17, .74), az, .004, 0, -.2); return R
AUL = dict(F=1700, pos=(0, -7.9, 6.6), rx=math.radians(90 - 36.5))
P35 = [((c - 2) * .98, 5.1 - f * 1.16) for f in range(7) for c in range(5)]; P15 = [((c - 1) * 1.62, 4.7 - f * 1.5) for f in range(5) for c in range(3)]
def luces_aula(): area((-4.5, -2, 7.5), (0, 1.5, 0), 620, 3.6, "#fff0d6"); area((5, 6, 6), (0, 1.5, 0), 260, 4, "#a9c8ff")
if QUE == "aula":
    s = escena("#8fb0e8", .34, 56); cam = camara(AUL["pos"], AUL["rx"], AUL["F"]); cam.data.shift_y = .272; luces_aula(); sm = mat("s", "#1b3f7d", .55, 0, .1); g = suelo(sm, False)
    from bpy_extras.object_utils import world_to_camera_view as wv
    g.is_shadow_catcher = True; R = carpeta(); e = bpy.data.objects.new("e", None); bpy.context.collection.objects.link(e)
    for o in R: o.parent = e
    e.scale = (1.12,) * 3; s.cycles.samples = 40; J = []
    for i, (x, y) in enumerate(P35 + P15):
        e.location = (x, y, 0); bpy.context.view_layer.update(); p = wv(s, cam, Vector((x, y, 0))); q = wv(s, cam, Vector((x + 1, y, 0))); J.append((p.x * W, (1 - p.y) * H, (q.x - p.x) * W))
        if not NUM or NUM[0] <= i < NUM[1]: recorte(s, cam, R, .25, 14); foto(s, f"c{i:02d}")
    import json; json.dump(J, open(f"{OUT}/aula.json", "w"))
if QUE == "cifra":      # 0 = 35 · 23 = 15 (la primera cifra gira antes que la segunda)
    for f in range(*(NUM or (0, 24))):
        s = escena("#d9e2f2", .55, 32); r = s.render; r.use_border = True; r.use_crop_to_border = False; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = .08, .92, .34, .66; cam = camara((0, -11, 1.1), math.pi / 2, 3400); bl, or_, ca = mat("f", "#fbfaf6", .4, 0, .3), mat("o", "#f2bd3c", .32, .15, .5), mat("c", "#0f2f66", .36, 0, .4); area((-4, -7, 5), (0, 0, 1), 520, 3, "#fff2dc"); area((5, -5, 2), (0, 0, 1), 130, 4, "#bcd4ff")
        for k, (a, b, x) in enumerate((("3", "1", -.56), ("5", "5", .56))):
            u = min(1, max(0, (f - 1 - 5 * k) / 16)); u = u * u * u * (u * (6 * u - 15) + 10); g = u * math.pi; o, _ = texto(a if g < math.pi / 2 else b, 1.5, .34, bl if g < math.pi / 2 else or_, ca, .018); o.location = (x + (.1 * u if k == 0 else 0), 0, .35); o.rotation_euler = (0, 0, g if g < math.pi / 2 else g - math.pi)
        foto(s, f"cifra_{f:02d}")
