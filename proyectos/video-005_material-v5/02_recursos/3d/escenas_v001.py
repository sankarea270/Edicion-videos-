"""Piezas 3D del vídeo 5 v001 (Blender/Cycles, modeladas por código). Tiempo propio de cada pieza: t = fotograma / 30 desde que aparece.
Uso: python escenas_v001.py <carpeta de trabajo> <escena> [primer_fotograma último paso]   (requiere bpy)
Escenas: chispa megafono corazon avion calendario avatares astros barrio"""
import sys, time, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "video-004_material-v4/02_recursos/3d")); from piezas import *
W, que, num = sys.argv[1], sys.argv[2], [int(a) for a in sys.argv[3:]]; T_ = [time.time()]
def guarda(s, d, f): os.makedirs(f"{W}/{d}", exist_ok=True); s.render.filepath = f"{W}/{d}/{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FOT", d, f, round(time.time() - T_[0], 1), "s", flush=True); T_[0] = time.time()
def rango(a, b): s = bpy.context.scene; s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("HILOS", 2)); a, b, p = (num + [a, b, 1][len(num):])[:3]; return range(a, b, p)
E = lambda o, v: setattr(o, "scale", tuple(max(1e-3, x) for x in (v if isinstance(v, tuple) else (v,) * 3)))
def luces(k=1., l=(1, .97, .9)): luz((-6, -9, 9), (0, 0, 0), 900 * k, 3.4, l); luz((7, -8, 1), (0, 0, 0), 300 * k, 5, (.86, .94, 1)); luz((2, 7, 7), (0, 0, 0), 750 * k, 4)
def cojin(P, gr, m, padre, n=14, cz=.05):      # silueta abombada como un cojín (malla directa: con entrantes, el bisel de perfil() se rompe)
    N = len(P); V, F = [], []
    for s_ in (-1, 1):
        o = len(V)
        for q in range(n): a = math.pi / 2 * q / n; e, d = math.cos(a) ** .55, math.sin(a) ** .9; V += [(x * e, s_ * d * gr, cz + (z - cz) * e) for x, z in P]
        V.append((0, s_ * gr, cz)); F += [(o + q * N + i, o + q * N + (i + 1) % N, o + (q + 1) * N + (i + 1) % N, o + (q + 1) * N + i) for q in range(n - 1) for i in range(N)] + [(o + (n - 1) * N + i, o + (n - 1) * N + (i + 1) % N, o + n * N) for i in range(N)]
    me = bpy.data.meshes.new("c"); me.from_pydata(V, [], F); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("c", me); bpy.context.scene.collection.objects.link(o); o.data.materials.append(m); o.parent = padre; return o
ESTUDIO = [(.1, "#1d3a2c"), (.4, "#7fb79a"), (.5, "#f4fff8"), (.6, "#bfe6d3"), (.95, "#eaf6ff")]; R3 = lambda o, x=0, y=0, z=0: setattr(o, "rotation_euler", (x, y, z))

if que == "chispa":      # destello de IA para la punta de los dedos: brota, gira y late
    s = escena(320, 320, 22, mundo=ESTUDIO, fuerza=.95); camara_vista((0, -15, .5), (0, 0, 0), 3.0); luces(1.05); g = nulo("g"); a = chispa(1.02, mat("#54e79a", .14, 0, 1., .5), g); K = [(chispa(.34, mat("#bff7d6", .18, 0, 1., .7), None, (.98, -.2, .86)), .12, 0), (chispa(.24, mat("#ffd35c", .16, 0, 1., .5), None, (-.92, -.2, .98)), .2, 1.7)]
    for f in rango(0, 45):
        t = f / 30; k = muelle(t, -.02, 2., 5.6); E(a, k * (1 + .07 * math.sin(t * 8))); R3(a, 0, -.5 * (1 - sale(ac(t, 0, .6))) + .1 * math.sin(t * 3.), lerp(-2.6, 0, sale(ac(t, 0, .8))) + .45 * math.sin(t * 2.6))
        for o, t0, d in K: E(o, muelle(t, t0, 2.2, 5.4) * (1 + .22 * math.sin((t - t0) * 9 + d))); R3(o, 0, .3 * math.sin(t * 3 + d), .7 * math.sin(t * 2.9 + d)); o.hide_render = t < t0
        guarda(s, "chispa", f)

if que == "megafono":      # «promocionar tu propiedad»: entra girando, da un golpe de voz y salen ondas
    s = escena(620, 560, 22, mundo=ESTUDIO, fuerza=.86); camara_vista((0, -16, 1.4), (0, 0, 0), 5.0); luces(1.05); g = nulo("g"); m = nulo("m", g); ve, bl, gr, oro = mat("#23a74f", .18, 0, 1.), mat("#ffffff", .2, 0, .9), mat("#173d28", .4, 0, .4), mat("#ffcb52", .19, 1.)
    # cuerpo de revolución a lo largo de Y local, luego se tumba hacia +X
    b = nulo("b", m); torno([(.0, 1.25), (.36, 1.25), (.42, 1.19), (.44, 1.1), (.5, .5), (.62, .1), (.84, -.34), (1.18, -.8), (1.26, -.86), (1.30, -.93), (1.26, -.99), (1.16, -.95), (.8, -.42), (.56, .05), (.3, .3), (0, .34)], bl, b)
    torno([(.455, 1.13), (.475, 1.08), (.535, .52), (.505, .5)], ve, b); disco(.47, .5, ve, b, (0, 1.36, 0), bev=.1); disco(.24, .3, gr, b, (0, 1.68, 0), bev=.08); aro(1.24, .075, ve, b, (0, -.92, 0)); bola(.24, oro, b, (0, .12, 0), (1, 1, 1)); R3(b, 0, 0, math.pi / 2)      # mira hacia +X
    perfil([(-.24, .1), (.2, .1), (.06, -1.22), (-.32, -1.22)], .34, .1, gr, m, (-.72, 0, -.42)); on = []
    for k in range(3):
        r = .72 + .42 * k; P = [(r * math.cos(a_), r * math.sin(a_)) for a_ in [math.radians(-38 + 76 * i / 16) for i in range(17)]]; c = bpy.data.curves.new("o", "CURVE"); c.dimensions = "3D"; c.bevel_depth = .075; c.bevel_resolution = 5; c.use_fill_caps = True; q = c.splines.new("POLY"); q.points.add(16)
        for p, (x, z) in zip(q.points, P): p.co = (x, 0, z, 1)
        o = bpy.data.objects.new("o", c); s.collection.objects.link(o); o.data.materials.append(mat(("#23a74f", "#45d985", "#a9f3c8")[k], .22, 0, 1., .25)); o.parent = g; o.location = (.62, -.05, .16); on.append(o)
    for f in rango(0, 60):
        t = f / 30; k = muelle(t, 0, 1.8, 5.2); gol = lambda t0: math.exp(-6 * max(0, t - t0)) * math.sin(max(0, t - t0) * 24) * (t > t0); v = gol(.42) + .7 * gol(1.05); E(m, k * (1 + .05 * v)); m.location = (-.62 - .16 * abs(v), 0, -.12 + .05 * math.sin(t * 3)); R3(m, .1 * math.sin(t * 2.1), -.24 + .1 * v, lerp(-2.4, -.42, sale(ac(t, 0, .75))) + .1 * math.sin(t * 2.3))
        for j, o in enumerate(on):
            u = ((t - .42 - .1 * j) % .78) / .78 if t > .42 + .1 * j else -1; o.hide_render = u < 0; w = math.sin(min(1, max(0, u)) * math.pi) ** .6; E(o, max(.01, .86 + .2 * u)); o.data.bevel_depth = .078 * w + .001; R3(o, 0, -.24, -.3)
        guarda(s, "megafono", f)

if que == "corazon":      # «me gusta» de la publicación, sin cifras
    s = escena(300, 300, 22, mundo=[(.1, "#4a1c22"), (.42, "#d98a90"), (.5, "#fff4f2"), (.6, "#ffd9d6"), (.95, "#fffaf8")], fuerza=.9); camara_vista((0, -15, .4), (0, 0, 0), 2.7); luces(.95); g = nulo("g")
    P = [(16 * math.sin(a) ** 3 / 16, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in [2 * math.pi * k / 90 for k in range(90)]]; cojin([(x, z + .08) for x, z in P], .46, mat("#ff4d61", .15, 0, 1.), g)
    for f in rango(0, 45): t = f / 30; k = muelle(t, 0, 2.1, 5.4); E(g, k * (1 + .06 * math.sin(t * 9) * math.exp(-.6 * t))); R3(g, .05 * math.sin(t * 2), .1 * math.sin(t * 2.7), lerp(-2.2, 0, sale(ac(t, 0, .7))) + .42 * math.sin(t * 2.5)); guarda(s, "corazon", f)

if que == "avion":      # avión de papel (el mensaje que se envía); el recorrido lo hace la composición. Mira hacia +X
    s = escena(460, 400, 22, mundo=ESTUDIO, fuerza=.95); camara_vista((0, -15, 3.4), (0, 0, 0), 3.7); luces(1.1); g = nulo("g"); bl, ve = mat("#ffffff", .35, 0, .5), mat("#2fbf64", .3, 0, .8)
    def ala(V, F, m, gr=.02):
        me = bpy.data.meshes.new("a"); me.from_pydata(V, [], F); o = bpy.data.objects.new("a", me); s.collection.objects.link(o); o.data.materials.append(m); o.parent = g; q = o.modifiers.new("s", "SOLIDIFY"); q.thickness = gr; return o
    n = (1.75, 0, .1); ala([n, (-1.35, 1.12, .34), (-1.05, .1, .1)], [(0, 1, 2)], bl); ala([n, (-1.05, -.1, .1), (-1.35, -1.12, .34)], [(0, 1, 2)], bl); ala([n, (-1.05, .1, .1), (-.98, 0, -.62)], [(0, 1, 2)], ve); ala([n, (-.98, 0, -.62), (-1.05, -.1, .1)], [(0, 1, 2)], ve)
    for f in rango(0, 45): t = f / 30; R3(g, -.5 + .34 * math.sin(t * 5.2), -.22 + .1 * math.sin(t * 4.1), -.12 + .16 * math.sin(t * 3.2)); guarda(s, "avion", f)

if que == "calendario":      # «agendamos una reunión»: calendario sin fechas; un día se marca
    s = escena(600, 620, 24, mundo=ESTUDIO, fuerza=.88); camara_vista((0, -16, 1.2), (0, 0, 0), 4.7); luces(1.05); g = nulo("g"); bl, ve, gr, met, os_ = mat("#ffffff", .22, 0, .8), mat("#23a74f", .18, 0, 1.), mat("#dbe8e0", .5, 0, .2), mat("#eef2f0", .14, 1.), mat("#12633a", .4)
    placa(3.1, 3.0, .42, .42, .11, bl, g, (0, 0, -.12)); placa(3.1, .82, .46, .3, .11, ve, g, (0, -.02, .97)); placa(2.98, .1, .5, .03, .01, os_, g, (0, -.0, .57)); D_ = []
    for x in (-.85, 0, .85): aro(.2, .058, met, g, (x, -.0, 1.42)).rotation_euler = (0, 0, math.pi / 2)
    for i in range(4):
        for j in range(3):
            d = (i, j) == (2, 1); x, z = -1.02 + .68 * i, .16 - .62 * j
            if d: q = nulo("q", g, (x, -.24, z)); placa(.6, .56, .2, .16, .07, ve, q); c = perfil([(-.17, .02), (-.1, .09), (-.04, .03), (.13, .2), (.2, .13), (-.04, -.11)], .1, .015, mat("#ffffff", .3), q, (0, -.13, -.04)); placa(.46, .42, .06, .12, .02, gr, g, (x, -.215, z))
            else: D_.append((placa(.46, .42, .06, .12, .02, gr, g, (x, -.225, z)), i + j))
    for f in rango(0, 66):
        t = f / 30; k = muelle(t, 0, 1.7, 5.); E(g, k); g.location.z = -.0 + .05 * math.sin(t * 2.4); R3(g, .1 * math.exp(-3 * t) * math.sin(t * 12) + .04, .05 * math.sin(t * 1.9), lerp(1.9, .24, sale(ac(t, 0, .8))) - .2 * math.sin((t - .5) * 1.6) * ac(t, .5, .6))
        for o, r in D_: E(o, muelle(t, .16 + .035 * r, 2.4, 7))
        k = muelle(t, .62, 2.2, 5.6); E(q, max(.001, k * 1.12)); q.hide_render = t < .62; q.location.y = -.24 - .5 * (1 - sale(ac(t, .62, .35))); guarda(s, "calendario", f)

if que == "avatares":      # contactos del CRM: bustos estilizados sin rasgos (no son personas reales)
    PER = [("#f0b98d", "#3a2418", "#23a74f", 0), ("#c98a5e", "#1c1412", "#2a98d5", 1), ("#e8a878", "#5a3320", "#f2b23c", 2), ("#b97a50", "#16110f", "#e8675a", 1), ("#f3c39c", "#2a1a14", "#12633a", 0), ("#d79a6c", "#241712", "#7a5cd6", 2)]
    for f in rango(0, 6):
        s = escena(360, 360, 48, mundo=ESTUDIO, fuerza=.86); s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("HILOS", 2)); camara_vista((0, -15, .7), (0, 0, .06), 3.25); luces(.95); pi, pe, ro, tip = PER[f]; g = nulo("av"); mp, mh, mr = mat(pi, .48, 0, .25), mat(pe, .42, 0, .45), mat(ro, .38, 0, .5)
        torno([(0, .62), (.3, .6), (.52, .5), (.78, .32), (.98, .06), (1.1, -.32), (1.14, -.9), (0, -.92)], mr, g, (0, .05, -1.0), (math.pi / 2, 0, 0)).scale = (1, 1, .74); torno([(.27, .4), (.24, 0), (.27, -.3)], mp, g, (0, .02, -.3), (math.pi / 2, 0, 0)); bola(.62, mp, g, (0, 0, .46), (.94, .95, 1.06))
        bola(.7, mh, g, (0, .17, .6), (.98, .96, 1.0))
        if tip == 0: bola(.5, mh, g, (-.24, -.27, .98), (1.0, .62, .5)).rotation_euler = (0, -.5, 0); bola(.42, mh, g, (.34, -.24, .96), (.95, .62, .5)).rotation_euler = (0, .62, 0); [bola(.32, mh, g, (x, .2, -.02), (.72, .85, 2.0)) for x in (-.52, .52)]
        if tip == 1: bola(.52, mh, g, (.08, -.2, 1.02), (1.15, .72, .46)).rotation_euler = (0, .2, 0)
        if tip == 2: bola(.5, mh, g, (-.12, -.24, 1.0), (1.15, .66, .46)).rotation_euler = (0, -.24, 0); bola(.34, mh, g, (0, .32, 1.42))
        R3(g, 0, 0, .28); guarda(s, "avatares", f)

if que == "astros":      # 0: sol · 1: luna («las 24 horas»)
    for f in rango(0, 2):
        s = escena(420, 420, 48, mundo=[(.1, "#5a3a10"), (.42, "#ffcf6a"), (.52, "#fff6dc"), (.95, "#fffaf0")] if f == 0 else [(.1, "#1a2740"), (.45, "#8fa9d6"), (.55, "#f4f8ff"), (.95, "#dfe9ff")], fuerza=1.); camara_vista((0, -15, .6), (0, 0, 0), 3.7); luces(.8); g = nulo("g"); bpy.context.scene.render.threads_mode = "FIXED"; bpy.context.scene.render.threads = 2
        if f == 0:
            bola(.92, mat("#ffc23a", .2, 0, 1., .5), g); oro = mat("#ffb321", .2, 0, 1., .45)
            for k in range(10): a = 2 * math.pi * k / 10; r1 = 1.62 if k % 2 else 1.5; barra((1.2 * math.cos(a), 0, 1.2 * math.sin(a)), (r1 * math.cos(a), 0, r1 * math.sin(a)), .115, oro, g)
        else:
            m = mat("#eef3ff", .55, 0, .3, .2); b = bola(1.25, m, g); b.data.materials.append(mat("#c3d0ee", .7)); R = random.Random(3)
            for x, z, r in ((-.45, .42, .27), (.38, .62, .16), (.18, -.3, .34), (-.62, -.42, .17), (.75, .05, .15), (-.1, -.86, .15), (.62, -.7, .12)): y = -math.sqrt(max(.01, 1.25 ** 2 - x * x - z * z)); o = disco(r, .05, mat("#cbd7f2", .7), g, (x, y + .012, z), bev=.02, n=48); o.rotation_euler = (Vector((0, 0, 0)) - Vector((x, y, z))).to_track_quat("Y", "Z").to_euler()
        guarda(s, "astros", f)

if que == "barrio":      # «una nueva forma de vender propiedades»: casas que brotan del suelo del bosque, detrás de ella. Ilustración
    s = escena(900, 633, 14, mundo=[(.2, "#8a6f52"), (.47, "#e6d3b4"), (.56, "#fffaf0"), (.95, "#dcecff")], fuerza=.8); cam = camara_vista((0, -17, 3.1), (0, 0, 1.25), 5.3); luz((-6, -9, 10), (0, 0, 0), 1500, 3., (1, .95, .86)); luz((6, -7, 5), (0, 0, 0), 280, 5, (.9, .95, 1))
    bpy.ops.mesh.primitive_plane_add(size=60); su = bpy.context.object; su.is_shadow_catcher = True; su.data.materials.append(mat("#b98a62", .95)); C = []; muros, vid = [mat(c, .75) for c in ("#fdf9ef", "#f6ead4", "#ffffff")], mat("#8fb6c4", .1, 0, .8); teja, ve = [mat(c, .8) for c in ("#c4623f", "#a84c33")], mat(VERDE, .5, 0, .3)
    def det(x, y, gz, e, t0, techo, muro): g, base, *_ = casa(techo, muro); base.hide_render = True; [setattr(o, "hide_render", True) for o in base.children]; g.location = (x, y, 0); g.rotation_euler = (0, 0, gz); C.append((g, e, t0, gz))
    det(-2.35, .0, .32, 1.0, .16, VERDE, "#fbf6ea"); det(2.4, .15, -.34, 1.02, .28, "#c4623f", "#ffffff")
    for x, y, e, t0, k in ((-3.3, 3.0, 1.6, .05, 0), (3.4, 3.1, 1.7, .1, 1), (-1.15, 3.4, 1.55, .0, 2), (1.25, 3.6, 1.6, .04, 0), (0., 5.6, 1.9, .02, 1)): o = pon(casita(1.15, 1.0, .8, 1.22, muros[k], teja[k % 2] if k != 2 else ve, vid), (x, y, 0), .1 * (k - 1)); C.append((o, e, t0, .1 * (k - 1)))
    H = HOJA()
    for k, (x, y, r, t0) in enumerate(((-3.55, .9, .42, .4), (3.6, 1.0, .46, .46), (-.95, 1.8, .34, .36), (.98, 1.9, .32, .42))): g = nulo("ar", None, (x, y, 0)); barra((0, 0, 0), (0, 0, r * 2.), .06, mat("#7a5233", .85), g); copa(r, H[k % 2], g, (0, 0, r * 2.5), 21 + k); C.append((g, 1., t0, 0))
    for f in rango(0, 75):
        t = f / 30
        for o, e, t0, gz in C: k = muelle(t, t0, 1.7, 5.4); E(o, (e * (.55 + .45 * min(1.1, k)) if k else 0, e * (.55 + .45 * min(1.1, k)) if k else 0, e * k)); o.rotation_euler = (0, 0, gz + .5 * (1 - sale(ac(t, t0, .6)))); o.hide_render = t < t0
        guarda(s, "barrio", f)
