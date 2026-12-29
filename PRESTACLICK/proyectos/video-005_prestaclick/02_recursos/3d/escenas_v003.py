"""Escenas 3D del vídeo 5 v003 (Blender/Cycles, con desenfoque de movimiento). Los números de fotograma son los del vídeo completo (30 fps).
Uso: python escenas_v003.py <trabajo>/w <escena> [f0 f1 paso] [--previa]     (requiere bpy, las texturas de texturas_v003.cjs y <trabajo>/cam.json)
Escenas: cartera hero recibo carrito cinta_a cinta_d crono timbre papeles estrella balanza cadena eslabon hueco burbuja torres_a cursor rayo persona"""
import sys, os, json, random, pathlib; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from piezas_v003 import *
W, que = os.path.abspath(sys.argv[1]), sys.argv[2]; num = [int(a) for a in sys.argv[3:] if a.isdigit()]; PREV = "--previa" in sys.argv; CAM = {int(k): v for k, v in json.load(open(W + "/../cam.json")).items()}
ac = lambda t, a, b: max(0., min(1., (t - a) / (b - a))); lerp = lambda a, b, k: a + (b - a) * k; sale = lambda k, n=4: 1 - (1 - k) ** n; entra = lambda k, n=3: k ** n; io = lambda k, n=3: .5 * (2 * k) ** n if k < .5 else 1 - .5 * (2 - 2 * k) ** n; suave = lambda k: k * k * (3 - 2 * k)
def muelle(f, f0, z=5.5, w=11.): t = (f - f0) / 30; return 0. if t <= 0 else 1 - math.exp(-z * t) * math.cos(w * t)      # aparece con un rebote corto
D = 30.; px = lambda x, y, p=0.: ((x - 540) / 100 * (D + p) / D, p, (960 - y) / 100 * (D + p) / D)      # punto del mundo que cae en ese píxel, a profundidad p
def en(f, x, y, p=0.): k, z, cx, cy = CAM[int(max(0, min(719, round(f))))]; return px(540 + (x - cx) * z, 960 + (y - cy) * z, p)      # punto de la toma (píxeles de la toma) ya encuadrado
def S(o, v): v = max(1e-4, v); o.scale = (v,) * 3
def pon(o, L=None, R=None, s=None):
    if L is not None: o.location = L
    if R is not None: o.rotation_euler = R
    if s is not None: S(o, s)
def arma(x0, y0, x1, y1, m=18, luz_=1., clip=None, frente=0):
    """Escena con la cámara del vídeo (1080×1920); solo se renderiza el recuadro dado, en píxeles."""
    REG[:] = x0, y0, x1, y1; s = escena(1080, 1920, 8 if PREV else m, borde=(x0 / 1080, x1 / 1080, 1 - y1 / 1920, 1 - y0 / 1920)); s.render.resolution_percentage = 34 if PREV else 100; s.cycles.adaptive_threshold = .09; s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("HILOS", 2)); camara_vista((0, -D, 0), (0, 0, 0), 19.2)
    if clip: s.camera.data.clip_start, s.camera.data.clip_end = clip
    else: s.camera.data.clip_start = .05
    e = luz_; luz((-9, -16, 13), (0, 0, -1), 3400 * e, 8); luz((13, -11, 4), (0, 0, -1), 1400 * e, 7, (.86, .91, 1)); luz((5, 11, 9), (0, 0, -1), 2300 * e, 6, (.95, 1, .8)); luz((-10, 8, 2), (0, 0, -1), 1400 * e, 5, (.72, .8, 1)); fondo(s)
    if frente: luz((-3, -40, 5), (0, -28, 0), frente, 9)      # luz de relleno para lo que pasa pegado a la cámara
    return s
def suelta(w, h, alto, m=22):
    s = escena(w, h, 8 if PREV else m); s.render.threads_mode = "FIXED"; s.render.threads = int(os.environ.get("HILOS", 2)); s.cycles.adaptive_threshold = .08; camara_vista((0, -15, .8), (0, 0, 0), alto); luz((-6, -9, 8), (0, 0, 0), 900, 5); luz((7, -7, 2), (0, 0, 0), 380, 4, (.86, .91, 1)); luz((2, 6, 7), (0, 0, 0), 750, 4); fondo(s); return s
def fondo(s): s.world.node_tree.nodes["Background"].inputs[1].default_value = .72
REG = [0, 0, 1080, 1920]
def recorta(s, f):
    """Limita el render de cada fotograma a lo que ocupan los objetos (con margen). Devuelve la esquina dentro del recuadro de la escena: se guarda en NNNN.txt."""
    x0, y0, x1, y1 = REG; a = [9e9, 9e9, -9e9, -9e9]
    for u in (-.25, .25):
        s.frame_set(f + (-1 if u < 0 else 0), subframe=u % 1)
        for o in s.objects:
            if o.type not in ("MESH", "FONT", "CURVE") or o.hide_render or o.matrix_world.to_scale().length < .01: continue
            for c in o.bound_box:
                p = o.matrix_world @ Vector(c); d = p.y + D
                if d < .4: s.frame_set(f); return borde(s, x0, y0, x1, y1)
                X, Y = 540 + p.x * 3000 / d, 960 - p.z * 3000 / d; a = [min(a[0], X), min(a[1], Y), max(a[2], X), max(a[3], Y)]
    s.frame_set(f); q = [int(max(x0, a[0] - 14)), int(max(y0, a[1] - 14)), int(min(x1, a[2] + 14)), int(min(y1, a[3] + 14))]
    if q[2] - q[0] < 16 or q[3] - q[1] < 16: q = [x0, y0, x0 + 16, y0 + 16]
    return borde(s, *q)
def borde(s, x0, y0, x1, y1): s.render.border_min_x, s.render.border_max_x, s.render.border_min_y, s.render.border_max_y = x0 / 1080, x1 / 1080, 1 - y1 / 1920, 1 - y0 / 1920; return x0 - REG[0], y0 - REG[1]
def graba(d, s, O, anima, a, b, quieto=(), ajusta=True):
    """Pone claves de posición, giro y escala en cada fotograma (para el desenfoque de movimiento) y renderiza."""
    a0, b0, paso = (num + [a, b, 1][len(num):])[:3]; O = [o for o in O if o]; r = (a - 1, b + 1)
    for o in O: o.rotation_mode = "XYZ"
    for f in range(r[0], r[1] + 1):
        anima(f)
        for o in O:
            for c in ("location", "rotation_euler", "scale"): o.keyframe_insert(c, frame=f)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    s.cycles.max_bounces, s.cycles.diffuse_bounces, s.cycles.glossy_bounces, s.cycles.transmission_bounces = 3, 1, 2, 2; s.cycles.samples = 8 if PREV else round(s.cycles.samples * .6); s.cycles.adaptive_min_samples = 5; s.cycles.denoising_prefilter, s.cycles.denoising_quality = 'FAST', 'FAST'
    s.render.use_motion_blur = not PREV; s.render.motion_blur_shutter = .5; os.makedirs(f"{W}/{d}{'p' if PREV else ''}", exist_ok=True); import time
    for f in range(a0, b0, paso):
        n = f"{W}/{d}{'p' if PREV else ''}/{f:04d}.png"
        if not PREV and os.path.exists(n) and os.path.getsize(n) > 0: continue
        t = time.time(); s.frame_set(f); [q(f) for q in quieto]; s.render.filepath = n
        if ajusta and s.render.use_border and not PREV: open(n[:-4] + '.txt', 'w').write('%d %d' % recorta(s, f)); [q(f) for q in quieto]
        bpy.ops.render.render(write_still=True); print("FOT", d, f, round(time.time() - t, 1), flush=True)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"; R = random.Random(5)
def lluvia(M, n, r, padre=None): g = moneda(M, padre, r); return [g] + [copia(g, padre) for _ in range(n - 1)]

if que == "cartera":      # «dinero» (f48): salen los billetes · «extra» (f60): saltan las monedas
    s = arma(40, 620, 1040, 1920); M = paleta5(W); g = nulo("g"); c = cartera(M, g); B = [billete(M, 3.6, g, (lambda j: lambda u, v: .07 * math.sin(u * 2.4 + j))(j)) for j in range(3)]; C = lluvia(M, 16, .46); V = []
    for k in range(16): sg = -1 if k % 2 else 1; V.append((sg * R.uniform(3.2, 9.5), R.uniform(9.5, 15.5), R.uniform(-3.4, .4), R.uniform(-9, 9), R.uniform(-13, 13), 60 + (k // 2) * .55))
    def an(f):
        k = muelle(f, 32, 6, 10); y = lerp(1500, 1290, sale(ac(f, 32, 42))); f1 = ac(f, 78, 85); q = math.sin((f - 40) * .13); go = math.exp(-.22 * max(0, f - 60)) * math.sin(max(0, f - 60) * .9); pon(g, px(540, y + 700 * entra(f1, 2)), (.04 + .1 * go, 0, -.16 + .12 * q + lerp(1.6, 0, sale(ac(f, 32, 46)))), .98 * k * (1 + .07 * go))
        for j, b in enumerate(B): u = sale(ac(f, 45 + 2 * j, 56 + 2 * j), 3); pon(b, ((-.3, .28, 0)[j] * u, .1 - .08 * j, lerp(-.3, (1.75, 1.5, 1.12)[j], u) + .05 * math.sin(f * .16 + j)), (0, (-.13, .11, -.015)[j] * u, 0), 1)
        for (vx, vz, vy, wx, wz, t0), m in zip(V, C):
            t = max(0, (f - t0) / 30); p = px(540, 1160, -.2); pon(m, (p[0] + vx * t, p[1] + vy * t, p[2] + vz * t - 15.5 * t * t), (wx * t, .3, wz * t), 0 if f < t0 else .46 * min(1, .4 + t * 5))
    graba("cartera", s, [g, *B, *C], an, 32, 86)

if que == "hero":      # la moneda que viene a cámara, tapa el cuadro (f81–f87) y se abre como una puerta giratoria
    s = arma(0, 0, 1080, 1920, 14, .6, frente=2300); M = paleta5(W); m = moneda(M, None, .62)
    def an(f):
        t = ac(f, 69, 83); k = entra(t, 1.5); d = lerp(30, 1.12, k) if f < 84 else 1.12 + .05 * (f - 84); L = px(540 + 250 * math.sin(math.pi * t ** .8), lerp(1160, 960, entra(t, 5)) + 210 * math.sin(math.pi * t), d - D); sl = (max(0, f - 85) / 7.7) ** 1.45
        pon(m, (L[0] + 1.2 * sl, L[1], L[2]), (0, 0, math.radians(64) * sale(ac(f, 84, 92), 2)), .62)      # gira como una puerta sin llegar a quedar de canto
    graba("hero", s, [m], an, 69, 94)

if que == "recibo":      # «gasto» (f105) · «pendiente» (f111): el sello cae encima
    s = arma(120, 700, 960, 1920); M = paleta5(W); g = nulo("g"); h = hoja_curva(3.3, 4.37, M["recibo"], lambda u, v: .22 * math.cos(u * 1.3) + .16 * (v < 0) * v * v, g); cl = nulo("cl", g, (0, -.28, 2.12)); placa(1.15, .34, .3, .12, .06, M["navyB"], cl); aro(.2, .06, M["cromo"], cl, (0, 0, .28)); t = nulo("t", g); placa(3.35, .95, .3, .34, .1, M["navyB"], t); cara(3.0, .78, .2, M["tag"], t, (0, -.156, 0)); aro_ = placa(3.5, 1.1, .2, .42, .06, M["lima"], t, (0, .06, 0))
    def an(f):
        k = muelle(f, 102, 6, 10); u = ac(f, 126, 136); go = math.exp(-.28 * max(0, f - 114)) * math.sin(max(0, f - 114) * 1.1) * (f > 114); pon(g, px(540 + 60 * entra(u), lerp(1560, 1290, sale(ac(f, 102, 113))) + 1000 * entra(u, 2) + 20 * go), (.04 + .16 * go, .02 + .5 * entra(u), .16 * math.sin((f - 104) * .11) + lerp(-1.7, .1, sale(ac(f, 102, 116)))), 1.12 * k)
        q = ac(f, 110, 114); pon(t, (.1, lerp(-6., -.42, q ** 2), -.62), (0, lerp(.5, .13, q), 0), 0 if f < 110 else lerp(1.7, 1, q ** 1.5) * (1 + .06 * go))
    graba("recibo", s, [g, t], an, 102, 137)

if que == "carrito":      # «hacer una compra?» (f145–f170): entra rodando, recibe las compras y sale; la cámara lo persigue
    s = arma(0, 860, 1080, 1840); M = paleta5(W); g = nulo("g"); _, RU = carrito(M, g); a, b, c = bolsa(M, g), caja(M, g), bolsa(M, g, "navyB"); FIN = [(-.95, .1, .62), (.62, .1, .42), (-.15, -.25, .5)]
    def an(f):
        x = lerp(-420, 556, sale(ac(f, 141, 158), 3)) + 5 * (f - 158) * (f > 158) * (f < 168) + 0; x = x if f < 168 else 606 + 1100 * entra(ac(f, 168, 180), 2.1); v = (x + 420) / 100 / .3; fr = math.exp(-.2 * max(0, f - 153)) * math.sin(max(0, f - 153) * .7) * (f > 153)
        pon(g, px(x, 1420), (0, .09 * fr - .08 * ac(f, 168, 172), -.42 + .1 * math.sin(f * .08)), 1.24)
        for r in RU: r.rotation_euler = (0, v, 0)
        for o, p, t0, w in ((a, FIN[0], 153, .22), (b, FIN[1], 158, -.12), (c, FIN[2], 163, -.3)): u = ac(f, t0, t0 + 7); go = math.exp(-.35 * max(0, f - t0 - 7)) * abs(math.sin(max(0, f - t0 - 7) * .55)); pon(o, (p[0], p[1], p[2] + 7 * (1 - u ** 1.7) + .35 * go), (0, w * u + 1.2 * (1 - u), .25 - w), 0 if f < t0 else .92)
    graba("carrito", s, [g, a, b, c, *RU], an, 141, 181)

if que in ("cinta_a", "cinta_d"):      # «liquidez» (f221): monedas y billetes fluyen alrededor de ella sobre una cinta líquida. a = detrás, d = delante (cortadas justo por su plano)
    s = arma(0, 780, 1080, 1560, 14, 1., (D, 80) if que == "cinta_a" else (.1, D)); M = paleta5(W); NU, NV = 220, 16; me = bpy.data.meshes.new("l"); me.from_pydata([(0, 0, 0)] * (NU * NV), [], [(i * NV + j, i * NV + (j + 1) % NV, ((i + 1) % NU) * NV + (j + 1) % NV, ((i + 1) % NU) * NV + j) for i in range(NU) for j in range(NV)]); o = bpy.data.objects.new("l", me); s.collection.objects.link(o); o.data.materials.append(mat("#d2f35e", .08, .0, 1., .12))
    for p in me.polygons: p.use_smooth = True
    C = lluvia(M, 13, .44); B = [billete(M, 1.75, None, (lambda j: lambda u, v: .16 * math.sin(u * 2 + j))(j)) for j in range(6)]; CX, CY = px(540, 1150)[0], px(540, 1150)[2]
    def radio(f): return 4.35 * sale(ac(f, 185, 204), 3) * (1 + .05 * math.exp(-.12 * max(0, f - 221)) * math.sin(max(0, f - 221) * .5) * (f > 221)) * (1 - io(ac(f, 229, 240), 2.4))
    def cen(f): u = io(ac(f, 229, 240), 2); return lerp(0, -3.4, u), lerp(CY, px(0, 1170)[2], u)
    ang = lambda f: .055 * (f - 185) + .0011 * max(0, f - 212) ** 2
    def punto(f, th, dz=0.): r = radio(f); y0, z0 = cen(f); return (CX + r * math.cos(th), y0 + .86 * r * math.sin(th), z0 + .24 * r * math.sin(th) + dz)
    def an(f):
        for k, m in enumerate(C): th = 2 * math.pi * k / 13 + ang(f); q = min(1, radio(f) / 2.4); pon(m, punto(f, th, .52 * q + .22 * math.sin(k * 2.1 + f * .17)), (.35 * math.sin(k * 1.7), .2, k * 1.1 + f * .21), .44 * min(1, ac(f, 185 + k * .5, 193 + k * .5) + .0) * (1 - .3 * ac(f, 233, 241)) * (f < 241.5))
        for k, b in enumerate(B): th = 2 * math.pi * (k + .5) / 6 + ang(f) * .86; pon(b, punto(f, th, .95 + .3 * math.sin(k * 1.9 + f * .13)), (.4 * math.sin(f * .11 + k), .35 * math.cos(f * .09 + k * 2), th - math.pi / 2 + .5 * math.sin(f * .08 + k)), min(1, ac(f, 190 + k, 199 + k)) * (1 - ac(f, 231, 239)))
    def liq(f):
        r = radio(f); am = sale(ac(f, 190, 210), 2) * (1 - ac(f, 233, 240)); pu = math.exp(-.1 * max(0, f - 221)) * (f >= 221); V = []
        for i in range(NU):
            th = 2 * math.pi * i / NU; w = am * (.12 + .05 * math.sin(3 * th - f * .22) + .035 * math.sin(7 * th + f * .31) + .10 * pu * math.sin(5 * th - f * .5) ** 2); x, y, z = punto(f, th, .12 * math.sin(2 * th - f * .16) + .08 * math.sin(5 * th - f * .3)); w = max(.002, w)
            for j in range(NV): a = 2 * math.pi * j / NV; q = w * math.cos(a); V += [x + q * math.cos(th), y + q * math.sin(th) * .86, z + w * 1.25 * math.sin(a)]
        me.vertices.foreach_set("co", V); me.update(); o.hide_render = am < .02 or r < .3
    graba(que, s, [*C, *B], an, 185, 242, (liq,))

if que == "crono":      # la moneda resultante gira y es un cronómetro · «tiempo» (f276) · «vale» (f289): pulsador y esfera completa · sale f300
    s = arma(60, 600, 1020, 1920, 18); M = paleta5(W); M["limaG"] = mat("#bfe63a", .3, emi=.35); g = nulo("g"); m = moneda(M, g, 2.36); c = nulo("c", g); _, ag, pu, G = cronometro(M, c); giro = lambda f: 2 * math.pi * (.10 * ac(f, 247, 256) + .16 * ac(f, 256, 275) + .73 * io(ac(f, 274, 290), 2.2))
    def an(f):
        k = lerp(.18, 1., sale(ac(f, 234, 249), 3)) * (1 + .05 * math.exp(-.25 * max(0, f - 290)) * math.sin(max(0, f - 290) * .8) * (f > 290)); u = ac(f, 299, 307); th = math.radians(24) * (f - 244.2) if f < 249 else 0
        rz = th - math.pi * 2 if f < 244 else math.radians(-90) + math.radians(90 + 16) * sale(ac(f, 244, 254), 3) if f < 254 else math.radians(16) * math.cos((f - 254) * .075); pon(g, px(540, 1190 + 1050 * entra(u, 2.2), lerp(-3.4, 0, ac(f, 236, 248))), (.03, .5 * entra(u), rz), 1.27 * k)
        S(m, 2.36 if f < 244 else 0); S(c, 0 if f < 244 else 1); ag.rotation_euler = (0, giro(f), 0); pu.location = (0, 0, 2.9 - .2 * math.sin(math.pi * ac(f, 287, 294)))
    def gajos(f):
        n = giro(f) / (2 * math.pi) * 60 + (1 if f > 290 else 0)
        for k, (a, b) in enumerate(G): a.hide_render = n > k + .5; b.hide_render = not n > k + .5
    graba("crono", s, [g, m, c, ag, pu], an, 234, 308, (gajos,))

if que == "timbre":      # «atención» (f325): el cursor del logo pulsa el timbre
    s = arma(80, 0, 1080, 1920, 18); M = paleta5(W); g = nulo("g"); _, ca, bo = timbre(M, g); cu = cursor(M)
    def an(f):
        u = ac(f, 374, 382); go = math.exp(-.12 * max(0, f - 326)) * math.sin(max(0, f - 326) * 1.5) * (f > 326); ll = math.exp(-.3 * max(0, f - 316)) * abs(math.sin(max(0, f - 316) * .5)) * (f > 316); y = lerp(-420, 1230, ac(f, 306, 316) ** 1.8) - 60 * ll + 1000 * entra(u, 2.2); pon(g, px(540, y), (.32 + .03 * go, .035 * go, 0), 1.3)
        ca.rotation_euler = (.03 * go, 0, .05 * go); p = math.sin(math.pi * ac(f, 324, 329)); bo.location = (0, .2 * p, 0); q = sale(ac(f, 314, 322), 3); pr = 1 - p; w = ac(f, 338, 350); x_, y_ = lerp(1240, 548, q) + 300 * suave(w), lerp(1500, 888, q) - 46 * math.sin(math.pi * ac(f, 319, 324)) + 20 * p - 60 * suave(w) + 9 * math.sin(f * .15) * w; pon(cu, px(x_, y_ + 1000 * entra(u, 2.2), -3.2), (0, .12, -.35 + .2 * w), .98 * min(1, q * 3) * (1 - .1 * p))
    graba("timbre", s, [g, ca, bo, cu], an, 306, 383)

if que == "papeles":      # «sin complicaciones» (f386): se amontonan · «innecesarias» (f413): el viento se los lleva hacia la cámara y al pasar dejan la toma siguiente
    s = arma(0, 0, 1080, 1920, 12, .9, frente=1500); M = paleta5(W); N = 15; H = [hoja_curva(3.3, 4.4, M["hoja"], (lambda j: lambda u, v: .30 * math.sin(u * 1.5 + j) + .22 * math.cos(v * 1.7 + j * 1.3))(j), None, gr=.014) for j in range(N)]; I = [(R.uniform(-1.1, 1.1), R.uniform(-.75, .75), R.uniform(-.55, .55), R.uniform(-1, 1)) for _ in H]
    F_ = [(-1.2, 1.5), (1.4, -2.2), (.2, 3.6), (-1.6, -3.4), (1.7, 2.4), (-.2, -.4)]      # las seis últimas pasan pegadas a la cámara y la tapan entre todas (f432–f439)
    def an(f):
        for j, (h, (dx, dz, ry, q)) in enumerate(zip(H, I)):
            t0 = 374 + j * 1.75; u = sale(ac(f, t0, t0 + 9), 3); sg = -1 if j % 2 else 1; b = px(540, 1200, .5 - j * .13); te = .035 * math.sin(f * .55 + j * 2) * ac(f, 398, 412); L = [b[0] + dx * u + sg * 8 * (1 - u), b[1], b[2] + dz + 3 * (1 - u)]; A = [.1 * q + te, ry * u + sg * 2.2 * (1 - u) + te, .28 * q + sg * 2.5 * (1 - u)]; e = 1.
            if j < N - 6:      # se van volando hacia los lados
                v = max(0, (f - 412 - j * .9) / 30); L = [L[0] + (9 * sg + 5 * q) * v + 26 * sg * v * v, L[1] - 5 * v, L[2] + (10 + 5 * dz) * v + 12 * v * v]; A = [A[0] + 5 * q * v, A[1] + 4 * sg * v, A[2] + 8 * sg * v]
            else:
                n = j - (N - 6); a0 = 417 + n * 1.1; k = ac(f, a0, a0 + 19); w = suave(ac(k, 0, .75)); de = lerp(D + L[1], 2.5 + .16 * n, w ** .8) if k < 1 else 2.5; tx, tz = F_[n]; sx, sz = tx * .36, tz * .30; L = [lerp(L[0], sx, w), -D + de, lerp(L[2] + 0, sz, w) + 1.6 * math.sin(math.pi * w)]; vv = ac(f, 438, 447); L[0] += 1.5 * (1 if tx > 0 else -1) * vv ** (1.5 + .12 * n); L[2] += .55 * vv ** 1.6 * (1 if tz > 0 else -1); b_ = max(0, f - a0 - 13); L[1] -= .022 * b_; L[0] += .007 * b_ * sg; ry_ = .012 * b_ * sg; A = [lerp(A[0], .12 * q, w) + math.sin(math.pi * w) * 1.3 * q, lerp(A[1], .22 * sg, w) + sg * 1.4 * math.sin(math.pi * w), sg * 1.1 * math.sin(math.pi * w) + sg * .9 * vv]; A[1] += ry_; e = lerp(1, .40, w)
            pon(h, tuple(L), tuple(A), 0 if f < t0 else e)
    graba("papeles", s, H, an, 374, 449)

if que == "estrella":      # «lo mejor» (f443–f455), sobre la palma que abre
    s = suelta(380, 380, 4.0); M = paleta5(W); g = estrella(M)
    graba("estrella", s, [g], lambda f: pon(g, (0, 0, .06 * math.sin(f * .2)), (0, .12 * math.sin(f * .17), lerp(-6.5, 0, sale(ac(f, 441, 456), 3)) + .3 * math.sin((f - 452) * .2)), muelle(f, 441, 6, 11) * (1 - entra(ac(f, 464, 470), 2))), 441, 471)

if que == "balanza":      # «cotizar» (f479): cae el artículo · «artículo» (f495): entran las monedas y se equilibra · «desde tu celular» (f517): todo entra en su teléfono
    s = arma(60, 400, 1020, 1920, 16); M = paleta5(W); g = nulo("g"); _, b, p1, p2 = balanza(M, g); mn = mando(M); C = lluvia(M, 7, .5); SEP = 2.4; ORD = [(-.34, 0), (.36, 0), (.02, 0), (-.3, 1), (.34, 1), (.02, 1), (.0, 2)]
    def an(f):
        k = muelle(f, 466, 6, 9); u = ac(f, 519, 531); pon(g, px(540, lerp(1800, 1300, sale(ac(f, 466, 477), 3)) + 900 * entra(u, 2.2)), (0, 0, lerp(1.2, .1, sale(ac(f, 466, 482))) - .1 * math.sin((f - 480) * .07)), 1.02 * k)
        a = -.21 * sale(ac(f, 485, 490), 2) * (1 + .5 * math.exp(-.2 * max(0, f - 490)) * math.sin(max(0, f - 490) * .8) * (f > 490)) * (1 - io(ac(f, 497, 508), 2)); a += .05 * math.exp(-.2 * max(0, f - 508)) * math.sin(max(0, f - 508) * .6) * (f > 508); b.rotation_euler = (0, a, 0); bal = .5 * a
        for q, sg in ((p1, -1), (p2, 1)): q.location = (sg * SEP * math.cos(a), -.25, .96 - sg * SEP * math.sin(a)); q.rotation_euler = (0, -bal * .4, 0)
        g_ = Matrix.Translation(g.location) @ g.rotation_euler.to_matrix().to_4x4() @ Matrix.Scale(max(1e-4, g.scale[0]), 4)
        def viaja(o, w0, rot, f1, esc):      # vuela en arco hasta el teléfono que tiene en la mano
            k = ac(f, f1, f1 + 11); w = io(k, 2.); fin = Vector(en(f, 536, 742, -2.2)); L = w0.lerp(fin, w); L.x += .9 * math.sin(math.pi * w) * (1 if o is not mn else -.6); L.z += .7 * math.sin(math.pi * w); pon(o, tuple(L), (rot[0] + 2 * w, rot[1], rot[2] + 5 * w), 0 if k >= 1 else esc * lerp(1, .16, w ** 1.3))
        d = ac(f, 477, 485) ** 1.7; w0 = g_ @ (p1.location + Vector((0, -.18, -1.0 + 6.5 * (1 - d)))); viaja(mn, w0, (-.35, .0, .15 + 2 * (1 - d)), 517, 0 if f < 477 else .7)
        for j, (c, (x, n)) in enumerate(zip(C, ORD)): t0 = 490 + j * 1.6; d = ac(f, t0, t0 + 7) ** 1.7; w0 = g_ @ (p2.location + Vector((x, -.25 + .3 * (j % 3 == 2), -1.26 + .15 * n + 6.5 * (1 - d)))); viaja(c, w0, (math.pi / 2 + .12 + 3 * (1 - d), 0, j), 519 + j * .8, 0 if f < t0 else .5)
    graba("balanza", s, [g, b, p1, p2, mn, *C], an, 466, 533)

if que in ("cadena", "eslabon", "hueco"):      # «sin compromiso» (f553–f583): la cadena se tensa y se rompe (f573); el eslabón libre viene a cámara y se entra por él
    s = arma(0, 960, 1080, 1700, 16) if que == "cadena" else arma(0, 0, 1080, 1920, 14, .8, frente=3800); M = paleta5(W); PASO = 1.44; X = [i for i in range(-3, 4) if i]; Es = [eslabon(M, "azulB" if abs(i) % 2 else "navyB", None) for i in X]; Me = [medio(M, "azulB", sg, None) for sg in (-1, 1) for _ in (0, 1)]; L0 = eslabon(M, "lima"); Y0 = 1250; CH = [bola(R.uniform(.05, .11), M["limaL"]) for _ in range(26)]; VC = [(R.uniform(-9, 9), R.uniform(-7, 0), R.uniform(-1, 13)) for _ in CH]
    hu = placa(2 * (.62 + .325), .65, .004, .3249, .001, mat("#ffffff", .5, emi=1.), None); hu.rotation_euler = (0, 0, 0)
    def an(f):
        te = sale(ac(f, 553, 561), 3); tm = .05 * math.sin(f * 2.4) * ac(f, 562, 572) * (f < 573); caida = max(0, (f - 573) / 30); O_ = px(540, Y0)
        for i, o in zip(X, Es):
            sg = 1 if i > 0 else -1; roto = abs(i) == 1; x = O_[0] + i * PASO + sg * 9 * (1 - te); z = O_[2] - .22 * (1 - ac(f, 558, 563)) * (4 - abs(i)) * .5 + tm * (1 - abs(i) * .2)
            pon(o, (x + sg * (5 + abs(i)) * caida, 0, z - 14 * caida * caida + (1.5 + .5 * abs(i)) * caida), (math.pi / 2 * (abs(i) % 2) + .35 + 5 * caida * sg, sg * 2.6 * caida, 0), 0 if (roto and f >= 573) else 1)
        for n, o in enumerate(Me):      # los eslabones vecinos del lima se parten en dos
            sg = -1 if n < 2 else 1; lad = -1 if n % 2 == 0 else 1; pon(o, (O_[0] + sg * PASO + (sg * 3.2 + lad * 3.5) * caida, -1.5 * caida, O_[2] + (4.5 + lad * sg * 1.5) * caida - 15 * caida * caida), (math.pi / 2 + .35 + 4 * caida, (lad * 5 + sg) * caida, 0), 0)
        for n, o in enumerate(Me): sg = -1 if n < 2 else 1; lad = -1 if n % 2 == 0 else 1; o.rotation_euler = (math.pi / 2 + .35 + 4 * caida, 7 * caida * lad, 0); S(o, 1 if f >= 573 else 0)
        for o, (vx, vy, vz) in zip(CH, VC): o.location = (O_[0] + (PASO * .5 if vx > 0 else -PASO * .5) + vx * caida, vy * caida, O_[2] + vz * caida - 14 * caida ** 2); S(o, 0 if f < 573 else max(0, 1 - caida * 2.4))
        k = ac(f, 573, 592); w = entra(k, 1.75); d = lerp(D, 1.28, w) if k < 1 else 1.28; vert = math.pi / 2 * io(ac(f, 574, 587), 2); z = lerp(O_[2] + tm, 0, sale(ac(f, 574, 589), 2)); gi = 2 * math.pi * (sale(ac(f, 573, 588), 2)); pon(L0, (O_[0] * (1 - w), -D + d, z), (.35 * (1 - ac(f, 573, 577)), vert, gi), te if te > .02 else 0)
        L0.location.x += 9 * (1 - te) * 0; pon(hu, tuple(L0.location), tuple(L0.rotation_euler), 1)
    lista = [*Es, *Me, L0, *CH, hu]
    def capa(f):
        for o in lista + [h for m in Me for h in m.children_recursive]: o.hide_render = True
        if que == "cadena":
            for o in Es + Me + CH + [h for m in Me for h in m.children_recursive] + ([L0] if f < 580 else []): o.hide_render = False
        else: (L0 if que == "eslabon" else hu).hide_render = False
    graba(que, s, lista, an, *((553, 587) if que == "cadena" else (580, 594)), (capa,), que == "cadena")

if que == "burbuja":      # «escríbenos» (f622)
    s = suelta(460, 460, 4.9); M = paleta5(W); g, DO = burbuja(M)
    def an(f):
        pon(g, (0, 0, .05 * math.sin(f * .2)), (0, .05 * math.sin(f * .15), lerp(2.4, -.28, sale(ac(f, 620, 634), 3)) + .16 * math.sin((f - 634) * .16)), .95 * muelle(f, 620, 6, 11))
        for j, o in enumerate(DO): o.location.z = .2 + .24 * max(0, math.sin((f - 630 - j * 4) * .32)) * (f > 630 + j * 4)
    graba("burbuja", s, [g, *DO], an, 620, 660)

if que == "torres":      # «cuánto podemos prestarte» (f655–f699): pilas de monedas que crecen a los lados, por detrás de ella
    s = arma(0, 700, 1080, 1920, 14, 1.05); M = paleta5(W); P_ = [(118, 1690, 2.6, 21), (300, 1560, 5.2, 28), (806, 1570, 5.0, 24), (968, 1700, 2.4, 17), (215, 1800, .8, 9), (884, 1810, .6, 7)]; CO = []; bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, px(0, 1830, .8)[2])); su = bpy.context.object; su.is_shadow_catcher = True; su.data.materials.append(mat("#b9a27a", .9)); SU = su.location.z; m0 = moneda(M, None, .78); M2 = {**M, "oro": M["azulB"], "oroO": M["navyB"], "azulB": M["lima"]}; m2 = moneda(M2, None, .78); FA = [fajo(M, 2.1, .62) for _ in range(2)]
    for (x, y, p, n) in P_:
        for k in range(n): CO.append((copia(m2 if k % 6 == 4 else m0), px(x, y, p)[0] + R.uniform(-.05, .05), p, k, n, R.uniform(0, 6)))
    [(S(q, 0), setattr(q, "hide_render", True), [setattr(h, "hide_render", True) for h in q.children_recursive]) for q in (m0, m2)]; T0 = [648, 650, 652, 654, 658, 660]; idx = [i for i, (_, _, _, n) in enumerate(P_) for _ in range(n)]
    def an(f):
        for (o, x, p, k, n, gi), i in zip(CO, idx): t0 = T0[i] + 30 * (k / n) ** .9; u = ac(f, t0, t0 + 5); go = .12 * math.exp(-.4 * max(0, f - t0 - 5)) * abs(math.sin(max(0, f - t0 - 5) * .8)); pon(o, (x, p, SU + .1 + .206 * k + 3.2 * (1 - u ** 1.6) + go), (math.pi / 2, 0, gi), 0 if f < t0 else .78)
        for j, o in enumerate(FA): t0 = 664 + 6 * j; u = ac(f, t0, t0 + 8); pon(o, (px((150, 930)[j], 0, -.9)[0], -.9, SU + .33 + 5 * (1 - u ** 1.6)), (-math.pi / 2 + 1.2 * (1 - u), 0, (.28, -.3)[j]), 0 if f < t0 else 1)
    graba("torres", s, [c[0] for c in CO] + FA, an, 648, 701, ajusta=False)      # después quedan quietas (el montaje las mantiene pegadas al suelo)

if que == "cursor":      # flecha del logo: llega, hace clic (f704)
    s = suelta(420, 420, 4.6); M = paleta5(W); g = cursor(M)
    graba("cursor", s, [g], lambda f: pon(g, (-.75, 0, 1.25), (0, 0, lerp(-3.2, .25, sale(ac(f, 690, 702), 3)) - .25 * ac(f, 702, 704)), .95 * (1 - .16 * math.sin(math.pi * ac(f, 702, 708)))), 690, 712)
if que in ("rayo", "persona"):
    s = suelta(240, 240, 3.3 if que == "rayo" else 3.1); M = paleta5(W); g = (rayo if que == "rayo" else persona)(M); f0 = 341 if que == "rayo" else 353
    graba(que, s, [g], lambda f: pon(g, None, (0, 0, lerp(-5.5, 0, sale(ac(f, f0, f0 + 14), 3)) + .4 * math.sin((f - f0 - 14) * .15) * (f > f0 + 14)), muelle(f, f0, 6, 11)), f0, 383)
print("LISTO", que)
