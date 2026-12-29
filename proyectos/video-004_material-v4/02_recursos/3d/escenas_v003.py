"""Animaciones 3D del vídeo 4 v003, a 30 f/s con los tiempos del montaje (segundos de vídeo).
Uso: python escenas_v003.py <carpeta de trabajo> <escena> [primer_fotograma último paso]   (requiere bpy; la carpeta lleva poppins800.ttf)
Escenas: iso etiqueta pin lupa casa edificio terreno moneda pinmini cama burbuja llave mapa fotos"""
import sys, time; from piezas import *
W, que, num = sys.argv[1], sys.argv[2], [int(a) for a in sys.argv[3:]]
T_ = [time.time()]
def guarda(s, d, f): os.makedirs(f"{W}/{d}", exist_ok=True); s.render.filepath = f"{W}/{d}/{f:04d}.png"; bpy.ops.render.render(write_still=True); print("FOT", d, f, round(time.time() - T_[0], 1), "s", flush=True); T_[0] = time.time()
def _hilos():
    s = bpy.context.scene; h = int(os.environ.get("HILOS", 0)); s.render.threads_mode = "FIXED" if h else "AUTO"; s.render.threads = h or 4
def rango(a, b):
    _hilos()
    return _rango(a, b)
def _rango(a, b): a, b, p = (num + [a, b, 1][len(num):])[:3]; return range(a, b, p)
E = lambda o, v: setattr(o, "scale", tuple(max(1e-3, x) for x in (v if isinstance(v, tuple) else (v,) * 3)))
def luces(k=1., l=(1, .97, .9)): luz((-6, -9, 9), (0, 0, 0), 900 * k, 3.4, l); luz((7, -8, 1), (0, 0, 0), 300 * k, 5, (.86, .94, 1)); luz((2, 7, 7), (0, 0, 0), 750 * k, 4)
ESTUDIO = [(.1, "#1d3a2c"), (.4, "#7fb79a"), (.5, "#f4fff8"), (.6, "#bfe6d3"), (.95, "#eaf6ff")]
if que == "iso":      # 13,40 → 14,60: las dos barras caen y la casa sube; giro que se detiene de frente
    s = escena(560, 640, 26, mundo=ESTUDIO, fuerza=.8); camara_vista((0, -15, .6), (0, 0, 0), 4.6); luces(1.05); g, i, d, c = iso(3.1, .82, .13)
    for f in rango(402, 440):
        t = f / 30
        for o, t0, z in ((c, 13.4, -3.6), (i, 13.5, 3.8), (d, 13.58, 3.8)): k = muelle(t, t0, 1.9, 6.2); o.location.z = z * (1 - k); o.hide_render = t < t0
        g.rotation_euler = (.12 * (1 - suave(ac(t, 13.4, .9))), 0, lerp(-1.25, 0, sale(ac(t, 13.4, 1.0)))); guarda(s, "iso", f)
if que == "etiqueta":      # 5,85 → 8,55: la etiqueta flota y se escapa hacia arriba (el recorrido lo hace la composición)
    s = escena(520, 640, 18, mundo=ESTUDIO, fuerza=.8); camara_vista((0, -16, 0), (0, 0, -.1), 5.4); luces(1.); g = nulo("t"); cu = mat("#35c96d", .2, 0, 1.); bl = mat("#ffffff", .3, 0, .6); oro = mat("#ffcb52", .19, 1.); fu = bpy.data.fonts.load(W + "/poppins800.ttf")
    P = [(-1.08, -1.75), (1.08, -1.75), (1.08, .75), (.42, 1.62), (-.42, 1.62), (-1.08, .75)]
    def redondea(P, r=.24, n=7):
        O = []
        for a, b, c in zip(P[-1:] + P[:-1], P, P[1:] + P[:1]):
            a, b, c = map(Vector, (a, b, c)); u, v = (a - b).normalized(), (c - b).normalized(); p, q = b + u * r, b + v * r
            for k in range(n + 1): x = k / n; O.append(tuple(p * (1 - x) ** 2 + b * 2 * x * (1 - x) + q * x * x))
        return O
    agu = [(.2 * math.cos(a * math.pi / 18), 1.08 + .2 * math.sin(a * math.pi / 18)) for a in range(36)]
    perfil(redondea(P), .34, .09, cu, g, hueco=agu); perfil([(x * .86, (z + .1) * .88 - .06) for x, z in redondea(P, .2)], .36, .015, bl, g, hueco=[(x * 1.35, (z - 1.08) * 1.35 + 1.08) for x, z in agu]); aro(.22, .055, oro, g, (0, -.17, 1.08)); aro(.22, .055, oro, g, (0, .17, 1.08))
    for tx, dx, dz, tam in (("S", -.36, -.5, 1.75), ("/", .3, -.5, 1.45)):
        c = bpy.data.curves.new("t", "FONT"); c.body = tx; c.font = fu; c.size = tam; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .05; c.bevel_depth = .028; c.bevel_resolution = 3; c.shear = .3 if tx == "/" else 0; o = bpy.data.objects.new("t", c); s.collection.objects.link(o); o.data.materials.append(cu); o.parent = g; o.rotation_euler = (math.pi / 2, 0, 0); o.location = (dx, -.22, dz)
    c = bpy.data.curves.new("h", "CURVE"); c.dimensions = "3D"; c.bevel_depth = .035; c.bevel_resolution = 4; q = c.splines.new("BEZIER"); q.bezier_points.add(3)
    for b, p in zip(q.bezier_points, ((0, -.05, 1.12), (-.22, .1, 1.62), (.2, .05, 2.1), (.02, 0, 2.62))): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    o = bpy.data.objects.new("h", c); s.collection.objects.link(o); o.data.materials.append(mat("#fff3d6", .6)); o.parent = g
    for f in rango(175, 257): t = f / 30; g.rotation_euler = (.1 * math.sin(t * 2.1), .13 * math.sin(t * 2.6 + .6), lerp(-2.2, .32, sale(ac(t, 5.83, .9))) + .3 * math.sin((t - 5.83) * 1.9)); guarda(s, "etiqueta", f)
if que == "pin":      # 8,75 → 10,95: cae, rebota, duda y se tumba con «que no te convencen»
    s = escena(620, 560, 18, mundo=ESTUDIO, fuerza=.8); camara_vista((0, -15, 5.2), (0, 0, .95), 3.9); luces(1.); g = pin(.72, 2.15, "#ff6a45", False); so = disco(.5, .02, mat("#0a1c12", .9), None, (0, 0, 0), bev=.004); so.rotation_euler = (math.pi / 2, 0, 0); so.hide_render = True
    r1 = aro(.7, .035, mat("#ff8d6e", .5, emi=.8), None); r1.rotation_euler = (math.pi / 2, 0, 0)
    for f in rango(262, 330):
        t = f / 30; k = ac(t, 8.76, .3); u = max(0, t - 9.06); g.location = (0, 0, 4.2 * (1 - k * k) + .5 * abs(math.sin(u * 8.5)) * math.exp(-5.5 * u)); d = max(0, t - 9.75); caida = suave(ac(t, 9.98, .42)); reb = .16 * math.exp(-7 * max(0, t - 10.4)) * abs(math.sin(max(0, t - 10.4) * 13)) * (t > 10.4)
        an = .1 * math.sin(d * 13) * ac(t, 9.75, .1) * (1 - caida) + (1.16 - reb) * caida ** 1.6; g.rotation_euler = (0, an, lerp(-1.4, .25, sale(k)) + .1 * math.sin(t * 2)); g.location.z += .42 * caida; g.location.x = -.55 * caida
        q = ac(t, 9.06, .5); r1.scale = (max(1e-3, .3 + 1.5 * sale(q)),) * 3; r1.hide_render = not 0 < q < 1; r1.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = (1 - q) ** 1.3; guarda(s, "pin", f)
if que == "lupa":      # 11,35 → 13,0: gira en el sitio; el barrido lo hace la composición
    s = escena(560, 560, 26, mundo=ESTUDIO, fuerza=.85); camara_vista((0, -15, .5), (0, 0, 0), 4.7); luces(1.); g = nulo("l"); met, ve, oro = mat("#eef3f0", .14, 1.), mat("#23A74F", .2, 0, 1.), mat("#ffcb52", .19, 1.)
    q = nulo("q", g, (-.45, 0, .45)); torno([(1.18, -.2), (1.3, -.2), (1.38, -.12), (1.4, 0), (1.38, .12), (1.3, .2), (1.18, .2), (1.13, .12), (1.13, -.12), (1.18, -.2)], met, q, n=120)
    vi = mat("#dff5ff", .02, 0, 1.); b = vi.node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value = .1; b.inputs["Specular IOR Level"].default_value = 0; b.inputs["Coat Weight"].default_value = 0; torno([(0, -.03), (1.14, -.03), (1.14, .03), (0, .03)], vi, q, n=96)
    br = mat("#ffffff", .3, 0, 0., emi=1.2)
    for a0, a1, R_ in ((2.02, 2.85, .94), (1.78, 1.9, .94)):   # brillo en arco del cristal
        P = [(R_ * math.cos(a0 + (a1 - a0) * k / 24), -.06, R_ * math.sin(a0 + (a1 - a0) * k / 24)) for k in range(25)]
        for k in range(24): barra(P[k], P[k + 1], .055 * math.sin(math.pi * (k + .5) / 24) ** .5, br, q)
    u = Vector((1, 0, -1)).normalized(); a = Vector((-.45, 0, .45)); barra(a + u * 1.36, a + u * 1.72, .14, oro, g); barra(a + u * 1.7, a + u * 2.95, .22, ve, g); bola(.22, ve, g, a + u * 2.95); barra(a + u * 1.68, a + u * 1.78, .25, met, g)
    for f in rango(340, 392): t = f / 30; g.rotation_euler = (.12 * math.sin(t * 2.4), .16 * math.sin(t * 3.1), lerp(1.7, -.28, sale(ac(t, 11.33, .6))) + .16 * math.sin((t - 11.3) * 2.8)); guarda(s, "lupa", f)
def vista_casa(w=720, h=600, m=17, alto=4.4): s = escena(w, h, m, mundo=[(.2, "#5f7a58"), (.47, "#cfe0c6"), (.56, "#fffaf0"), (.95, "#cfe6ff")], fuerza=.72); camara_vista((0, -15.4, 7.0), (0, 0, .72), alto); luz((-7, -9, 11), (0, 0, .4), 1050, 3, (1, .95, .86)); luz((8, -7, 4), (0, 0, .4), 330, 6, (.86, .93, 1)); luz((3, 9, 8), (0, 0, .6), 700, 4, (1, .97, .88)); return s
if que == "casa":      # 20,30 → 21,10
    s = vista_casa(); g, base, cuerpo, tejado, arbol, setos, pal, cu = casa(); T = 20.3
    for f in rango(609, 634):
        t = f / 30; g.rotation_euler = (0, 0, lerp(-1.5, .46, sale(ac(t, T, .75))) + .12 * ac(t, T + .3, 1)); E(base, muelle(t, T, 2., 6.8)); k = muelle(t, T + .05, 2.3, 6.8); E(cuerpo, (min(1, k * 1.05), min(1, k * 1.05), k)); q = ac(t, T + .12, .2); E(tejado, sale(q)); tejado.location.z = .9 * (1 - suave(q)) ** 2 + 1.55 * max(0, k - 1); E(arbol, muelle(t, T + .16, 2.3, 5.)); E(setos, muelle(t, T + .2, 2.1, 5.6))
        for i, p in enumerate(pal): p.scale = (1, 1, max(1e-3, muelle(t, T + .24 + .008 * i, 2.4, 6.4))); p.hide_render = t <= T + .24 + .008 * i
        for i, o in enumerate(cu): o.scale = (max(1e-3, suave(ac(t, T + .26 + .02 * i, .2))), 1, 1); o.hide_render = t < T + .26 + .02 * i
        guarda(s, "casa", f)
if que == "edificio":      # 20,88 → 21,95: los pisos se apilan
    s = vista_casa(720, 760, 17, 5.3); g, base, P, az, V = edificio(5); T = 20.88
    for f in rango(626, 662):
        t = f / 30; g.rotation_euler = (0, 0, lerp(1.7, -.5, sale(ac(t, T, .85))) - .12 * ac(t, T + .3, 1)); g.location.z = -.72; E(base, muelle(t, T, 2., 6.8))
        for i, p in enumerate(P): t0 = T + .06 + .07 * i; k = muelle(t, t0, 2.3, 7.5); E(p, (min(1, k * 1.1), min(1, k * 1.1), max(.05, k))); p.location.z = i * .5 + 1.3 * (1 - sale(ac(t, t0, .26))); [setattr(h, "hide_render", t < t0) for h in p.children_recursive]
        t0 = T + .44; E(az, muelle(t, t0, 2.2, 6.)); az.location.z = 2.5 + 1.2 * (1 - sale(ac(t, t0, .24))); [setattr(h, "hide_render", t < t0) for h in az.children_recursive]
        for i, v in enumerate(V): E(v, muelle(t, T + .3 + .035 * i, 2.2, 5.4))
        guarda(s, "edificio", f)
if que == "terreno":      # 21,83 → 23,0: el lote, las estacas en cadena, el cordel y el letrero con el isotipo
    s = vista_casa(); g, base, S, C, L, V = terreno(); T = 21.8
    for f in rango(654, 695):
        t = f / 30; g.rotation_euler = (0, 0, lerp(-1.5, .34, sale(ac(t, T, .8))) + .1 * ac(t, T + .3, 1.2)); E(base, muelle(t, T, 2., 6.8))
        for i, q in enumerate(S): k = muelle(t, T + .14 + .035 * i, 2.4, 6.6); E(q, (1, 1, k)); [setattr(h, "hide_render", t < T + .14 + .035 * i) for h in q.children_recursive]
        for i, o in enumerate(C): t0 = T + .3 + .04 * i; o.scale = (o.scale[0], o.scale[1], max(1e-3, suave(ac(t, t0, .14)))); o.hide_render = t < t0
        k = muelle(t, T + .3, 2., 5.); E(L, (min(1.05, k), min(1.05, k), k)); L.location.z = 1.4 * (1 - sale(ac(t, T + .3, .24))); [setattr(h, "hide_render", t < T + .3) for h in L.children_recursive]
        for i, v in enumerate(V): E(v, muelle(t, T + .2 + .04 * i, 2.2, 5.4))
        guarda(s, "terreno", f)
def giro(t, t0, fin=.0): u = max(0, t - t0 - .25); return fin - 7.5 * math.exp(-5.2 * max(0, t - t0)) + .22 * math.exp(-1.7 * u) * math.sin(u * 7)
if que == "moneda":      # 23,2 → 26,1
    s = escena(300, 300, 26, mundo=[(.1, "#4a3012"), (.36, "#b98a45"), (.47, "#ffedc9"), (.58, "#e2bd7c"), (.78, "#fffaf0"), (.95, "#e9f0ff")], fuerza=1.05); camara_vista((0, -16, 1.6), (0, 0, 0), 2.05); luces(.7); oro, oro2, mate = mat("#ffcb52", .19, 1.), mat("#f2ab2c", .32, 1.), mat("#d98f1c", .46, 1.); fu = bpy.data.fonts.load(W + "/poppins800.ttf"); g = nulo("m")
    torno([(0, -.045), (.63, -.045), (.655, -.095), (.70, -.115), (.755, -.115), (.79, -.095), (.8, -.06), (.8, .06), (.79, .095), (.755, .115), (.70, .115), (.655, .095), (.63, .045), (0, .045)], oro, g, n=120)
    for k in range(72): a = 2 * math.pi * k / 72; barra((.797 * math.cos(a), -.07, .797 * math.sin(a)), (.797 * math.cos(a), .07, .797 * math.sin(a)), .012, oro2, g)
    for s_ in (1, -1):
        disco(.585, .012, mate, g, (0, -.046 * s_, 0), bev=.004, n=96)
        for tx, dx, tam in (("S", -.13, 1.02), ("/", .235, .86)):
            c = bpy.data.curves.new("t", "FONT"); c.body = tx; c.font = fu; c.size = tam; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .034; c.bevel_depth = .016; c.bevel_resolution = 3; c.shear = .3 if tx == "/" else 0; o = bpy.data.objects.new("t", c); s.collection.objects.link(o); o.data.materials.append(oro); o.parent = g; o.rotation_euler = (math.pi / 2, 0, 0 if s_ > 0 else math.pi); o.location = (dx * s_, -.062 * s_, 0)
    for f in rango(696, 740): t = f / 30; g.rotation_euler = (.05, .04, giro(t, 23.2, .25)); guarda(s, "moneda", f)
if que == "pinmini":      # 23,6 → 26,1
    s = escena(300, 300, 26, mundo=ESTUDIO, fuerza=.8); camara_vista((0, -15, 2.2), (0, 0, 1.0), 2.5); luces(1.); g = pin(.66, 2.0)
    for f in rango(708, 752): t = f / 30; g.rotation_euler = (0, 0, giro(t, 23.6, .28)); guarda(s, "pinmini", f)
if que == "cama":      # 24,55 → 26,1: «características»
    s = escena(300, 300, 26, mundo=ESTUDIO, fuerza=.8); camara_vista((0, -14, 7.5), (0, 0, .36), 2.55); luces(1.); g = nulo("c"); mad = ruido(mat("#a4683a", .5, 0, .3), "#8a5229", "#bb7d49", 4, .1); bl, ve, ve2 = mat("#ffffff", .7), mat("#2fb85c", .75), mat("#8fe3ab", .75)
    caja(1.62, 2.0, .2, mad, g, (0, 0, .16), .06); caja(1.5, 1.9, .26, bl, g, (0, 0, .34), .12); placa(1.8, 1.0, .14, .16, .05, mad, g, (0, 1.0, .62)); caja(1.6, 1.2, .3, ve, g, (0, -.4, .345), .13); caja(1.61, .3, .315, ve2, g, (0, .2, .345), .09)
    for x in (-.37, .37): o = caja(.62, .4, .2, bl, g, (x, .66, .58), .12); o.rotation_euler = (.35, 0, 0)
    for x in (-.68, .68):
        for y in (-.85, .85): barra((x, y, 0), (x, y, .2), .06, mad, g)
    for f in rango(736, 780): t = f / 30; g.rotation_euler = (0, 0, giro(t, 24.55, .5) * .6 + .2); guarda(s, "cama", f)
if que == "burbuja":      # 33,95 → 36,9 (luego montar_v003.py lo devuelve en espejo hasta 39,2): el asistente, una burbuja con el isotipo y destellos
    s = escena(520, 520, 18, mundo=ESTUDIO, fuerza=.86); camara_vista((0, -15, .8), (0, 0, -.1), 4.9); luces(1.); g = burbuja(); oro = mat("#8dffb8", .2, 0, 1., .35); K = [(chispa(.52, oro, None, (1.62, -.3, 1.28)), 35.0, 0), (chispa(.3, oro, None, (1.98, -.2, .48)), 35.15, 1.4), (chispa(.24, oro, None, (.98, -.2, 1.72)), 35.28, 2.6)]
    for f in rango(1018, 1108):
        t = f / 30; k = muelle(t, 33.95, 1.8, 5.4); E(g, k); u = max(0, t - 35.0); lat = .05 * math.exp(-3.5 * u) * math.sin(u * 17); E(g, k * (1 + lat)); v = math.sin((t - 34) * 2.2); g.rotation_euler = (.05 * v, .05 * math.sin((t - 34) * 1.7), lerp(-1.9, -.22, sale(ac(t, 33.95, .8))) + .18 * math.sin((t - 34) * 1.6)); g.location.z = .07 * v
        for o, t0, d in K: E(o, muelle(t, t0, 2.1, 5.2) * (1 + .13 * math.sin((t - t0) * 5 + d))); o.rotation_euler = (0, .2 * math.sin(t * 2 + d), .5 * math.sin(t * 2.4 + d)); o.hide_render = t < t0
        guarda(s, "burbuja", f)
if que == "llave":      # 46,0 → 47,9: la llave con el isotipo de llavero, colgada, se mece
    s = escena(560, 760, 26, mundo=[(.1, "#23402f"), (.4, "#8fb7a0"), (.48, "#ffffff"), (.6, "#cfe4d8"), (.95, "#f3faff")], fuerza=.95); camara_vista((0, -16, .2), (0, 0, -.35), 5.6); luces(1.); met, oro = mat("#f1f4f2", .13, 1.), mat("#ffcb52", .17, 1.); R = nulo("r", None, (0, 0, 2.0)); aro(.5, .06, met, R, (0, 0, -.5))
    a = nulo("a", R, (0, 0, -.98)); o = [(.13 * math.cos(q * math.pi / 18), -.2 + .13 * math.sin(q * math.pi / 18)) for q in range(36)]; circ = [(.62 * math.cos(q * math.pi / 36), -.62 + .62 * math.sin(q * math.pi / 36)) for q in range(72)]; perfil(circ, .16, .05, oro, a, hueco=o)
    perfil([(-.14, -1.1), (.14, -1.1), (.14, -2.62), (0, -2.78), (-.14, -2.62)], .13, .035, oro, a); perfil([(.1, -1.95), (.42, -1.95), (.42, -2.12), (.3, -2.12), (.3, -2.24), (.42, -2.24), (.42, -2.42), (.1, -2.42)], .12, .025, oro, a); placa(.05, 1.3, .15, .02, .01, mat("#d98f1c", .4, 1.), a, (0, 0, -1.85))
    b = nulo("b", R, (.0, -.18, -.98)); barra((0, 0, .1), (0, 0, -.28), .035, met, b); q = nulo("q", b, (0, 0, -1.02)); placa(1.42, 1.5, .16, .34, .06, mat("#ffffff", .2, 0, 1.), q); iso(.98, .12, .03, q, (0, -.12, 0))
    for f in rango(1380, 1441): t = f / 30; u = max(0, t - 46.0); R.rotation_euler = (0, .34 * math.exp(-1.1 * u) * math.cos(u * 6.2), .1 * math.sin(u * 2.)); a.rotation_euler = (0, .42 + .3 * math.exp(-1. * u) * math.sin(u * 7.4), .5 * math.exp(-1.2 * u) * math.sin(u * 5)); b.rotation_euler = (0, -.3 + .26 * math.exp(-1. * u) * math.sin(u * 6.6 + 1), .5 * math.exp(-1.1 * u) * math.cos(u * 4.6) + .08); guarda(s, "llave", f)
if que == "fotos":      # imágenes fijas para las tarjetas de anuncios: ilustraciones, no son propiedades reales
    V = [("casa", VERDE, "#fbf6ea", .5, "#bfe3ff"), ("casa", "#b5543a", "#f3e2c8", -.55, "#ffe2c4"), ("edificio", 0, 0, -.5, "#cfe9ff"), ("casa", "#2f6f9f", "#ffffff", .15, "#dff3e6"), ("terreno", 0, 0, .35, "#d5efff"), ("edificio", 0, 0, .55, "#ffe9cf")]
    for n in rango(0, 6):
        q, te, mu, gz, ci = V[n]; s = vista_casa(600, 440, 56, 3.9 if q != "edificio" else 4.5); s.render.film_transparent = False; s.render.image_settings.color_mode = "RGB"; W_ = s.world.node_tree.nodes; bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -.33)); p = bpy.context.object; p.data.materials.append(mat(ci, .9))
        bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 26, 0), rotation=(math.pi / 2, 0, 0)); bpy.context.object.data.materials.append(mat(ci, 1, emi=.5))
        if q == "casa": g = casa(te, mu)[0]
        elif q == "edificio": g = edificio(5)[0]; g.location.z = -.0; s.camera.data.lens *= .86; s.camera.rotation_euler.x += .035
        else: g = terreno()[0]
        g.rotation_euler = (0, 0, gz); guarda(s, "fotos", n)
if que == "mapa":      # 26,13 → 32,4: vuelo sobre el barrio; los pines caen con «opciones… mapa» y la cámara baja al elegido con «dónde se encuentra»
    s = escena(576, 1024, 12, mundo=[(.2, "#8fae9c"), (.47, "#dfeee6"), (.56, "#ffffff"), (.95, "#cfe6ff")], fuerza=.6, transp=False); s.cycles.adaptive_threshold = .15; s.cycles.max_bounces = 2; s.cycles.diffuse_bounces = 1; s.cycles.glossy_bounces = 1; s.cycles.use_light_tree = False
    PI = [(0, 0), (-1, 1), (1, 1), (-1, -1), (1, -2), (0, 2), (-1, 3), (1, 0)]; P = [(pin(.62, 1.95, mate=True), k) for k in PI]; an = [(aro(1., .045, m, None), m) for m in (mat("#23c45e", .5, emi=1.2) for _ in range(2))]; C = barrio(PI); d = bpy.data.lights.new("sol", "SUN"); d.energy = 3.1; d.angle = .06; d.color = (1, .94, .84); o = bpy.data.objects.new("sol", d); s.collection.objects.link(o); o.rotation_euler = (.72, -.42, .3)
    cam = camara_vista((0, -18, 22), (0, 0, 0), 20); T0 = [27.72, 27.92, 28.1, 28.3, 28.5, 28.72, 28.95, 29.3]; P = [(nulo("po"), k, t0, g) for (g, k), t0 in zip(P, T0)]
    for g, _, _, h in P: h.parent = g
    for g, k, _, _ in P: g.location = (*C[k], 1.2)
    for o, m in an: o.rotation_euler = (math.pi / 2, 0, 0)
    ele = Vector((*C[(0, 0)], 1.6)); lin_ = lambda a, b, k: a.lerp(b, k)
    for f in rango(784, 973):
        t = f / 30; k = suave(ac(t, 26.0, 3.9)); z = suave(ac(t, 29.75, 1.6)); mira = lin_(Vector((.5, 6.5, 0)), Vector((0, 1.3, 0)), k); pos = lin_(Vector((-3.0, -9.5, 29.)), Vector((1.2, -15.5, 21.)), k); mira = lin_(mira, ele + Vector((0, .1, -.1)), z); pos = lin_(pos, ele + Vector((4.4 + 1.2 * ac(t, 30.8, 1.6), -9.4, 7.6)), z)
        cam.location = pos; cam.rotation_euler = (mira - pos).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = 24 * 1.32
        for g, q, t0, gi in P:
            k = ac(t, t0, .26); u = max(0, t - t0 - .26); g.location.z = 1.3 + 7 * (1 - k * k) + .7 * abs(math.sin(u * 9)) * math.exp(-6 * u); e = 1.12 * (1 - .75 * z * (q != (0, 0))) * (1 + .12 * z * (q == (0, 0))); an_ = math.exp(-14 * u) * math.sin(u * 30) * .22; g.scale = (e * (1 + an_), e * (1 + an_), e * (1 - an_)); w = pos - g.location; g.rotation_euler = (-lerp(.78, .4, z), 0, math.atan2(w.y, w.x) + math.pi / 2); gi.rotation_euler = (0, 0, 5. * (1 - sale(ac(t, t0, .7))) + (6.283 * suave(ac(t, 30.55, .85)) if q == (0, 0) else 0))
            [setattr(h, "hide_render", t < t0 or (z > .97 and q != (0, 0))) for h in g.children_recursive]
        for i, (o, m) in enumerate(an): q = ((t - 30.5 - .55 * i) % 1.1) / 1.1; o.hide_render = t < 30.5 + .55 * i; o.location = (ele.x, ele.y - .1, .16); o.scale = (.7 + 1.5 * q,) * 3; m.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = (1 - q) ** 1.4
        guarda(s, "mapa", f)
print("LISTO", que)
