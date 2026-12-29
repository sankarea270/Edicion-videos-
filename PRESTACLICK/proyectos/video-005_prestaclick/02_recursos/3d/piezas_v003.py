"""Piezas 3D nuevas del vídeo 5 v003 (Blender/bpy, modeladas por código; sin modelos de terceros). Reutiliza el juego de piezas del vídeo 6 v003.
Miran hacia −Y; X a la derecha, Z arriba; 1 unidad = 100 px en el plano y = 0."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "video-006_prestaclick/02_recursos/3d")); from piezas import *; from piezas import _fin
import random
FUENTE = [None]
def paleta5(W):
    M = paleta(); M.update(oro=mat("#e4fb7c", .22, .46, .6, .1), oroO=mat("#c3e045", .3, .4, .3, .06), cuero=mat("#0a34f0", .42, .0, .35), cueroN=mat("#081c66", .45, .0, .3), hilo=mat("#dfe5ff", .5), papel=mat("#ffffff", .6), acero=mat("#c3ccf0", .16, 1.), azulB=mat("#0b38ff", .2, .3, 1.), navyB=mat("#071a5e", .2, .3, 1.), cromo=mat("#eef2ff", .08, 1.))
    M["billete"], M["recibo"], M["hoja"], M["tag"] = (textura(f"{W}/{n}.png", r) for n, r in (("billete", .5), ("recibo", .6), ("hoja", .6), ("tag", .3))); FUENTE[0] = bpy.data.fonts.load(str(pathlib.Path(W).parent / "Rubik-800.ttf")); return M
def textura(ruta, rug=.5):
    m = bpy.data.materials.new("t"); m.use_nodes = True; T = m.node_tree; b = T.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rug; t = T.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(ruta); t.extension = "EXTEND"; T.links.new(t.outputs[0], b.inputs["Base Color"]); T.links.new(t.outputs[1], b.inputs["Alpha"]); return m
def copia(o, padre=None):
    """Copia un objeto con todos sus hijos compartiendo la malla."""
    q = o.copy(); bpy.context.scene.collection.objects.link(q); q.parent = padre
    for h in list(o.children): copia(h, q)
    return q
def texto(s, alto, prof, m, padre=None, loc=(0, 0, 0), rz=0., bev=.012):
    c = bpy.data.curves.new("x", "FONT"); c.body = s; c.font = FUENTE[0]; c.size = alto; c.extrude = prof / 2; c.bevel_depth = bev; c.bevel_resolution = 2; c.align_x, c.align_y = "CENTER", "CENTER"; o = bpy.data.objects.new("x", c); bpy.context.scene.collection.objects.link(o)
    d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); bpy.data.objects.remove(o); me.transform(Matrix.Rotation(math.pi / 2, 4, "X")); o = bpy.data.objects.new("x", me); bpy.context.scene.collection.objects.link(o); return _fin(o, m, padre, loc, (0, 0, rz))
def hoja_curva(w, h, m, curva, padre=None, loc=(0, 0, 0), rot=(0, 0, 0), gr=.012, nx=26, nz=20):
    """Lámina con textura; curva(u, v) → desplazamiento en Y (u, v de −1 a 1)."""
    V = [((-.5 + i / nx) * w, curva(-1 + 2 * i / nx, -1 + 2 * j / nz), (-.5 + j / nz) * h) for j in range(nz + 1) for i in range(nx + 1)]; F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx)]
    me = bpy.data.meshes.new("h"); me.from_pydata(V, [], F); u = me.uv_layers.new()
    for l in me.loops: v = l.vertex_index; u.data[l.index].uv = ((v % (nx + 1)) / nx, (v // (nx + 1)) / nz)
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("h", me); bpy.context.scene.collection.objects.link(o)
    if gr: s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = gr
    return _fin(o, m, padre, loc, rot)
def tubo(P, r, m, padre=None, cerrado=False, res=8, loc=(0, 0, 0), rot=(0, 0, 0)):
    c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True; s = c.splines.new("POLY"); s.points.add(len(P) - 1); s.use_cyclic_u = cerrado; s.use_smooth = True
    for p, q in zip(s.points, P): p.co = (*q, 1)
    o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); bpy.data.objects.remove(o); o = bpy.data.objects.new("t", me); bpy.context.scene.collection.objects.link(o)
    for f in me.polygons: f.use_smooth = True
    return _fin(o, m, padre, loc, rot)
def mullido(P, prof, bev, m, padre=None, loc=(0, 0, 0), vox=.035, it=14, fac=.5):
    """Silueta con volumen y cantos suaves de verdad (remallado y suavizado): sin defectos en las puntas."""
    o = perfil(P, prof, bev, m, padre, loc, res=2); o.modifiers.clear(); q = o.modifiers.new("r", "REMESH"); q.mode = "VOXEL"; q.voxel_size = vox; q.use_smooth_shade = True; a = o.modifiers.new("s", "SMOOTH"); a.factor = fac; a.iterations = it; bpy.context.view_layer.update(); d = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(d)); o.modifiers.clear(); o.data = me; o.data.materials.clear(); o.data.materials.append(m)
    for f in me.polygons: f.use_smooth = True
    return o
# ------------------------------------------------------------------ piezas
def moneda(M, padre=None, r=1.):
    """Moneda con canto estriado, aro levantado y «S/» en relieve por las dos caras."""
    g = nulo("moneda", padre); n = 88; V, F = [], []
    for i in range(n * 2):
        a = math.pi * i / n; q = 1. if i % 2 else .972; V += [(q * math.cos(a), -.085, q * math.sin(a)), (q * math.cos(a), .085, q * math.sin(a))]
    for i in range(n * 2): j = (i + 1) % (n * 2); F.append((2 * i, 2 * i + 1, 2 * j + 1, 2 * j))
    me = bpy.data.meshes.new("e"); me.from_pydata(V, [], F); o = bpy.data.objects.new("e", me); bpy.context.scene.collection.objects.link(o); _fin(o, M["oroO"], g, (0, 0, 0))
    for s in (-1, 1): torno([(.975, s * .085), (.965, s * .115), (.93, s * .13), (.86, s * .13), (.825, s * .115), (.81, s * .075), (0, s * .075)], M["oro"], g); texto("S/", 1.02, .08, M["azulB"], g, (-.02 * -s, s * .09, .0), 0 if s < 0 else math.pi, .014)
    g.scale = (r,) * 3; return g
def billete(M, w=2.6, padre=None, curva=lambda u, v: .16 * math.sin(u * 2.2)): return hoja_curva(w, w * .467, M["billete"], curva, padre)
def fajo(M, w=2.5, n=.5, padre=None):
    """Fajo de billetes con su faja azul."""
    g = nulo("fajo", padre); h = w * .467; placa(w, h, n, .05, .02, M["lav"], g); [placa(w * 1.004, h * 1.004, .012, .05, .004, M["oroO"], g, (0, -n / 2 + n * k / 7, 0)) for k in range(1, 7)]
    hoja_curva(w, h, M["billete"], lambda u, v: 0, g, (0, -n / 2 - .012, 0), gr=0, nx=1, nz=1); placa(w * .2, h * 1.03, n * 1.08, .04, .02, M["azulB"], g); return g
def cartera(M, padre=None):
    """Billetera abierta: tapa trasera, bolsillo delantero con costura y broche. Los billetes se añaden aparte (entre y = −0,1 y y = 0,1)."""
    g = nulo("cartera", padre); placa(4.5, 3.0, .2, .46, .09, M["cueroN"], g, (0, .3, .22)); placa(4.2, 2.7, .05, .36, .02, M["navy"], g, (0, .18, .2)); placa(4.56, 2.36, .34, .46, .15, M["cuero"], g, (0, -.3, -.2)); P = rr(4.14, 1.94, .3, 14); L = [0.]
    for a, b in zip(P, P[1:] + P[:1]): L.append(L[-1] + math.dist(a, b))
    Q = P + P[:1]; pt = lambda d: next((tuple(a[k] + (b[k] - a[k]) * (d - l0) / max(1e-6, l1 - l0) for k in (0, 1)) for a, b, l0, l1 in zip(Q, Q[1:], L, L[1:]) if d <= l1), P[0]); n = 62
    for k in range(n): a, b = pt(L[-1] * k / n), pt(L[-1] * (k + .58) / n); barra((a[0], -.475, a[1] - .2), (b[0], -.475, b[1] - .2), .026, M["hilo"], g)
    placa(1.5, .92, .2, .4, .08, M["cueroN"], g, (1.72, -.5, -.1)); disco(.3, .2, M["cromo"], g, (1.42, -.62, -.1), bev=.06); disco(.21, .2, M["lima"], g, (1.42, -.68, -.1), bev=.07); return g
def carrito(M, padre=None):
    g = nulo("carrito", padre); az, li, cr = M["azulB"], M["lima"], M["cromo"]; T, B = [(-1.75, .95), (1.75, .95)], [(-1.35, -.55), (1.5, -.55)]; Zt, Zb, Dt, Db = .95, -.55, .95, .68
    p = lambda u, k, s: (lerp_(lerp_(-1.8, 1.75, u), lerp_(-1.35, 1.5, u), k), s * lerp_(Dt, Db, k), lerp_(Zt, Zb, k))      # u a lo largo, k de arriba abajo, s = cara (±1)
    for s in (-1, 1):
        for i in range(9): barra(p(i / 8, 0, s), p(i / 8, 1, s), .034, az, g)
        for k in (.27, .52, .77): barra(p(0, k, s), p(1, k, s), .034, az, g)
    for u in (0, 1):
        for q in (-.5, 0, .5): a, b = p(u, 0, 1), p(u, 1, 1); barra((a[0], a[1] * q, a[2]), (b[0], b[1] * q, b[2]), .034, az, g)
        for k in (.27, .52, .77): barra(p(u, k, -1), p(u, k, 1), .034, az, g)
    for q in range(-3, 4): barra((-1.35, .2 * q, Zb), (1.5, .2 * q, Zb), .03, az, g)
    aro_ = [p(0, 0, -1), p(1, 0, -1), p(1, 0, 1), p(0, 0, 1)]; tubo(redondea(aro_, .22), .075, li, g, True); tubo(redondea([p(0, 1, -1), p(1, 1, -1), p(1, 1, 1), p(0, 1, 1)], .16), .05, cr, g, True)
    for s in (-.72, .72): tubo(redondea([(1.35, s, Zb), (1.2, s, -1.2), (-1.3, s, -1.2), (-1.1, s, Zb)], .2, False), .05, cr, g); tubo(redondea([(-1.78, s * 1.25, .92), (-2.25, s * 1.25, 1.42), (-2.6, s * 1.25, 1.42)], .2, False), .06, cr, g)
    barra((-2.62, -1.02, 1.42), (-2.62, 1.02, 1.42), .13, li, g); R_ = []
    for x in (-1.12, 1.05):
        for s in (-.72, .72): r = nulo("r", g, (x, s, -1.42)); disco(.27, .17, M["navyO"], r, bev=.07); disco(.13, .2, li, r, bev=.04); [barra((0, -.1, 0), (.2 * math.cos(a), -.1, .2 * math.sin(a)), .02, cr, r) for a in (0, 2.09, 4.19)]; R_.append(r)
    return g, R_
lerp_ = lambda a, b, k: a + (b - a) * k
def redondea(V, r, cerrado=True, n=8):
    O = []; N = len(V)
    for i in range(N):
        b = Vector(V[i])
        if not cerrado and i in (0, N - 1): O.append(tuple(b)); continue
        a, c = Vector(V[i - 1]), Vector(V[(i + 1) % N]); u, v = (a - b).normalized(), (c - b).normalized(); p, q = b + u * r, b + v * r; O += [tuple(p * (1 - t) ** 2 + b * 2 * t * (1 - t) + q * t * t) for t in (k / n for k in range(n + 1))]
    return O
def bolsa(M, padre=None, m="azulB"):
    g = nulo("bolsa", padre); placa(1.15, 1.35, .62, .09, .05, M[m], g); placa(1.17, .16, .64, .06, .03, M["lima"], g, (0, 0, .62)); disco(.27, .03, M["lima"], g, (0, -.325, -.06), bev=.01)
    for s in (-.16, .16): tubo([(-.27, s, .66)] + [(-.27 * math.cos(math.radians(a)), s, .86 + .28 * math.sin(math.radians(a))) for a in range(0, 181, 9)] + [(.27, s, .66)], .035, M["lima"], g)
    return g
def caja(M, padre=None, c="lav"): g = nulo("caja", padre); placa(1.1, .95, .95, .07, .05, M[c], g); placa(.22, .97, .97, .02, .01, M["azulB"], g); placa(1.12, .2, .97, .02, .01, M["azulB"], g); return g
def cronometro(M, padre=None):
    """Radio de la caja ≈ 2,3. Devuelve (grupo, aguja, pulsador, gajos que se encienden)."""
    g = nulo("crono", padre); torno([(0, .3), (2.0, .3), (2.24, .2), (2.34, .02), (2.34, -.14), (2.26, -.3), (2.12, -.36), (1.98, -.34), (1.93, -.24)], M["azulB"], g); aro(2.13, .07, M["cromo"], g, (0, -.34, 0)); disco(1.95, .1, mat("#ffffff", .35, 0, .6), g, (0, -.16, 0), bev=.02); G = []
    for k in range(60):
        a0, a1 = math.pi / 2 - 2 * math.pi * (k + .12) / 60, math.pi / 2 - 2 * math.pi * (k + .88) / 60; r0, r1 = 1.5, 1.8; P = [(r1 * math.cos(a0), r1 * math.sin(a0)), (r1 * math.cos(a1), r1 * math.sin(a1)), (r0 * math.cos(a1), r0 * math.sin(a1)), (r0 * math.cos(a0), r0 * math.sin(a0))][::-1]
        V = [(x, -.215, z) for x, z in P] + [(x, -.245, z) for x, z in P]; me = bpy.data.meshes.new("j"); me.from_pydata(V, [], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); par = []
        for m in ("lav", "limaG"):
            o = bpy.data.objects.new("j", me.copy()); bpy.context.scene.collection.objects.link(o); par.append(_fin(o, M[m], g, (0, 0, 0)))
        G.append(par)
    for k in range(12): a = math.pi / 2 - 2 * math.pi * k / 12; r0 = 1.12 if k % 3 else 1.02; barra((r0 * math.cos(a), -.23, r0 * math.sin(a)), (1.32 * math.cos(a), -.23, 1.32 * math.sin(a)), .045 if k % 3 else .065, M["navyB"], g)
    ag = nulo("aguja", g, (0, -.33, 0)); perfil([(-.085, -.35), (.085, -.35), (.05, 1.42), (0, 1.52), (-.05, 1.42)][::-1], .08, .018, M["azul"], ag); disco(.2, .14, M["azulB"], ag, bev=.05); disco(.09, .2, M["lima"], ag, bev=.04)
    disco(.36, .55, M["cromo"], g, (0, 0, 2.5), (math.pi / 2, 0, 0), bev=.06); pu = nulo("pulsa", g, (0, 0, 2.9)); disco(.46, .36, M["lima"], pu, (0, 0, 0), (math.pi / 2, 0, 0), bev=.12)
    for s in (-1, 1): q = nulo("b", g, (s * 1.78, 0, 1.78)); q.rotation_euler = (0, s * math.pi / 4, 0); disco(.17, .4, M["cromo"], q, (0, 0, .1), (math.pi / 2, 0, 0), bev=.04); disco(.26, .2, M["navyB"], q, (0, 0, .34), (math.pi / 2, 0, 0), bev=.06)
    return g, ag, pu, G
def timbre(M, padre=None):
    """Timbre de recepción: base azul noche, campana pulida lima y pulsador. Se ve un poco desde arriba."""
    g = nulo("timbre", padre); V = nulo("v", g); V.rotation_euler = (-math.pi / 2, 0, 0)      # revolución alrededor de Z: el eje Y local apunta hacia abajo
    torno([(0, 1.32), (2.3, 1.32), (2.42, 1.26), (2.45, 1.12), (2.36, .98), (2.2, .92), (0, .92)], M["navyB"], V, n=120); torno([(2.13, .93), (2.12, .8), (2.04, .74), (0, .74)], M["cromo"], V, n=120); ca = nulo("campana", V)
    P = [(2.02, .72), (2.06, .66), (2.03, .58), (1.94, .5)] + [(1.86 * math.cos(math.radians(a)), .42 - 1.5 * math.sin(math.radians(a))) for a in range(0, 86, 3)] + [(.1, -1.079), (0, -1.08)]; torno(P, M["oro"], ca, n=120); torno([(.34, -1.04), (.34, -1.12), (.28, -1.18), (0, -1.18)], M["cromo"], ca)
    bo = nulo("boton", V); torno([(.11, -1.1), (.11, -1.4)], M["cromo"], bo); torno([(0, -1.36), (.32, -1.38), (.37, -1.46), (.34, -1.56), (.2, -1.62), (0, -1.64)], M["azulB"], bo); return g, ca, bo
FLECHA = [(0, 0), (.0, -2.05), (.52, -1.6), (.92, -2.46), (1.4, -2.24), (1.0, -1.42), (1.62, -1.36)]
def cursor(M, padre=None):
    """Flecha del logo, con borde blanco. La punta está en el origen."""
    g = nulo("cursor", padre); P = [(x, z) for x, z in FLECHA]; perfil(suaviza(P, .13), .34, .07, M["navyB"], g); Q = [(x + dx, z + dz) for (x, z), (dx, dz) in zip(P, ((-.17, .36), (-.17, -.42), (-.0, -.2), (-.12, -.24), (.24, -.05), (.0, -.0), (.4, .06)))]
    Q = [(-.16, .36), (-.16, -2.42), (.44, -1.92), (.82, -2.72), (1.62, -2.34), (1.24, -1.55), (2.02, -1.46)]; perfil(suaviza(Q, .16), .24, .06, M["blanco"], g, (0, .1, 0)); return g
def suaviza(V, r, n=6):
    O = []; N = len(V)
    for i in range(N):
        b, a, c = Vector(V[i]), Vector(V[i - 1]), Vector(V[(i + 1) % N]); u, v = (a - b), (c - b); q = min(r, u.length * .45, v.length * .45); p, s = b + u.normalized() * q, b + v.normalized() * q; O += [tuple(p * (1 - t) ** 2 + b * 2 * t * (1 - t) + s * t * t) for t in (k / n for k in range(n + 1))]
    return O
def balanza(M, padre=None):
    """Devuelve (grupo, brazo, plato izq., plato der.). Los platos cuelgan del brazo (separación ±2,35; cadena 1,5)."""
    g = nulo("balanza", padre); V = nulo("v", g); V.rotation_euler = (-math.pi / 2, 0, 0); torno([(0, 2.5), (1.35, 2.5), (1.42, 2.44), (1.42, 2.3), (1.3, 2.2), (.62, 2.06), (.3, 1.86), (.18, 1.5), (.13, .6), (.13, -.9), (.18, -1.1), (0, -1.12)], M["navyB"], V, n=96); aro_v = lambda r, y: torno([(r, y - .05), (r + .05, y), (r, y + .05)], M["cromo"], V)
    aro_v(1.4, 2.32); aro_v(.2, 1.45); aro_v(.17, -.85); b = nulo("brazo", g, (0, -.05, 1.0)); P = [(x, -.2, .16 * math.cos(x / 2.4 * math.pi / 2) - .04) for x in [-2.4 + 4.8 * k / 40 for k in range(41)]]; tubo(P, .085, M["azulB"], b); bola(.2, M["lima"], b, (0, -.24, .13)); disco(.34, .12, M["cromo"], b, (0, -.14, .12), bev=.04)
    for s in (-1, 1): bola(.12, M["lima"], b, (s * 2.4, -.2, -.04))
    pl = []
    for s in (-1, 1):
        q = nulo("plato", g)
        for k in range(3): a = 2 * math.pi * k / 3 + math.pi / 2; barra((0, 0, 0), (1.12 * math.cos(a), 1.12 * math.sin(a) * .9, -1.62), .022, M["cromo"], q)
        w = nulo("w", q, (0, 0, -1.62)); w.rotation_euler = (-math.pi / 2, 0, 0); torno([(1.22, -.05), (1.24, .0), (1.18, .06), (.95, .22), (.5, .31), (0, .33)], M["azulB"], w); torno([(1.18, .0), (.94, .15), (.5, .24), (0, .26)], M["cromo"], w); torno([(1.2, -.03), (1.245, -.055), (1.24, .01)], M["lima"], w); pl.append(q)
    return g, b, pl[0], pl[1]
def eslabon(M, m, padre=None, L=.62, R=.52, r=.2):
    P = [(L + R * math.cos(a), 0, R * math.sin(a)) for a in [math.radians(-90 + 180 * k / 20) for k in range(21)]] + [(-L + R * math.cos(a), 0, R * math.sin(a)) for a in [math.radians(90 + 180 * k / 20) for k in range(21)]]; return tubo(P, r, M[m], padre, True, 10)
def medio(M, m, s, padre=None, L=.62, R=.52, r=.2):
    P = [(.06, 0, R)] + [(L + R * math.cos(a), 0, R * math.sin(a)) for a in [math.radians(90 - 180 * k / 20) for k in range(21)]] + [(.06, 0, -R)]; g = nulo("medio", padre); o = tubo([(s * x, y, z) for x, y, z in P], r, M[m], g, False, 10); [bola(r * .985, M["limaL"], g, (s * .06, 0, z), (.3, 1, 1)) for z in (R, -R)]; return g
def estrella(M, padre=None):
    g = nulo("estrella", padre); P = lambda R: suaviza([((R if k % 2 == 0 else R * .5) * math.sin(math.pi * k / 5), (R if k % 2 == 0 else R * .5) * math.cos(math.pi * k / 5)) for k in range(10)][::-1], .2 * R); mullido(P(1.34), .5, .03, M["azulB"], g); mullido(P(1.04), .34, .03, M["oro"], g, (0, -.2, 0), it=12); return g
def burbuja(M, padre=None):
    g = nulo("burbuja", padre); mullido(suaviza([(-1.55, 1.25), (1.55, 1.25), (1.55, -.85), (-.12, -.85), (-1.12, -1.55), (-1.0, -.85), (-1.55, -.85)][::-1], .5, 10), .62, .06, M["lima"], g, vox=.05, it=16); D = [bola(.24, M["azulB"], g, (x, -.34, .2), (1, .7, 1)) for x in (-.78, 0, .78)]; return g, D
def rayo(M, padre=None): g = nulo("rayo", padre); P = [(.25, 1.35), (-.85, -.22), (-.12, -.22), (-.3, -1.35), (.85, .26), (.1, .26)]; mullido(suaviza(P, .12)[::-1], .5, .03, M["oro"], g, it=16); return g
def persona(M, padre=None):
    g = nulo("persona", padre); bola(.52, M["oro"], g, (0, 0, .72)); torno([(0, .1)] + [(1.04 * math.sin(math.radians(a)), -.92 + 1.02 * math.cos(math.radians(a))) for a in range(6, 91, 6)] + [(1.02, -1.0), (.96, -1.05), (0, -1.05)], M["oro"], g, (0, 0, 0), (math.pi / 2, 0, 0)); return g
