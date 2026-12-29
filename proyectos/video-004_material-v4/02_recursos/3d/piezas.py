"""Piezas 3D propias del vídeo 4 v003 (modeladas por código, sin modelos descargados): casa, edificio, terreno, isotipo de Habita, etiqueta, pin, lupa, moneda, cama, burbuja, llave y ciudad en miniatura.
Son ilustraciones: no representan propiedades reales ni montos."""
import os, random; from base3d import *
VERDE, AZUL = "#23A74F", "#2A98D5"
ac = lambda t, a, d: max(0., min(1., (t - a) / d)); lerp = lambda a, b, k: a + (b - a) * k; sale = lambda k: 1 - (1 - k) ** 4; suave = lambda k: k * k * (3 - 2 * k)
def muelle(t, t0, f=2.1, z=5.2):      # aparición con muelle amortiguado (se pasa un poco y se asienta), nada lineal
    u = t - t0; return 0. if u <= 0 else 1 - math.exp(-z * u) * math.cos(2 * math.pi * f * u)
def horiz(P, h, bev, m, padre=None, loc=(0, 0, 0)):      # losa tumbada: P en planta (x, y), grosor h, base en loc.z
    o = perfil(P, h, bev, m, None); o.data.transform(Matrix.Rotation(-math.pi / 2, 4, "X")); o.data.transform(Matrix.Translation((0, 0, h / 2))); o.parent = padre; o.location = loc; return o
def caja(w, d, h, m, padre=None, loc=(0, 0, 0), r=.03): return horiz(rr(w, d, r, 4), h, min(r * .6, h * .3), m, padre, loc)
def ruido(m, c1, c2, esc, rel=0.):      # color natural con variación y relieve
    T = m.node_tree; n = T.nodes; x = n.new("ShaderNodeTexNoise"); x.inputs["Scale"].default_value = esc; x.inputs["Detail"].default_value = 6; r = n.new("ShaderNodeValToRGB"); e = r.color_ramp.elements; e[0].position, e[1].position = .35, .68; e[0].color, e[1].color = lin(c1), lin(c2); b = n["Principled BSDF"]
    g = n.new("ShaderNodeTexCoord"); T.links.new(g.outputs["Object"], x.inputs["Vector"]); T.links.new(x.outputs["Fac"], r.inputs[0]); T.links.new(r.outputs[0], b.inputs["Base Color"])
    if rel: q = n.new("ShaderNodeBump"); q.inputs["Strength"].default_value = rel; q.inputs["Distance"].default_value = .05; T.links.new(x.outputs["Fac"], q.inputs["Height"]); T.links.new(q.outputs[0], b.inputs["Normal"])
    return m
def copa(r, m, padre, loc, sem, n=4):      # follaje: esfera con bultos orgánicos
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=n, radius=r); o = bpy.context.object; R = random.Random(sem); D = [(Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(), R.uniform(.1, .24)) for _ in range(26)]
    for v in o.data.vertices: u = v.co.normalized(); v.co *= 1 + max(a * max(0, 1 - (u - d).length / .55) for d, a in D)
    for f in o.data.polygons: f.use_smooth = True
    return _f(o, m, padre, loc)
def _f(o, m, padre, loc): o.data.materials.clear(); o.data.materials.append(m); o.parent = padre; o.location = loc; return o
def casa(techo=VERDE, muro="#fbf6ea", cerca=True):
    g = nulo("todo"); base = nulo("base", g); cuerpo = nulo("cuerpo", g); tejado = nulo("tejado", g); arbol = nulo("arbol", g, (-1.12, -.3, 0)); setos = nulo("setos", g); lind = nulo("lindero", g)
    pasto = ruido(mat("#66b24a", .85), "#4c9a3a", "#84c95a", 7, .5); tierra = ruido(mat("#8a5f3d", .9), "#6f4a2e", "#a5764d", 5, .5); pared = mat(muro, .7)
    teja, blanco, madera = mat(techo, .38, .0, .35), mat("#ffffff", .5, 0, .2), ruido(mat("#a4683a", .5, 0, .3), "#8a5229", "#bb7d49", 4, .1); vidrio = mat("#ffdf9e", .08, 0, 1., .42); piedra = ruido(mat("#d8d0c3", .8), "#c6bcae", "#e8e1d5", 6, .25); hoja, hoja2 = ruido(mat("#4a9a3c", .8), "#2f7a30", "#74bb4c", 5, .5), ruido(mat("#67ad45", .8), "#4c9238", "#92cc5d", 6, .5)
    horiz(rr(3.05, 2.45, .3), .24, .07, tierra, base, (0, 0, -.32)); horiz(rr(3.1, 2.5, .32), .13, .06, pasto, base, (0, 0, -.12))
    for k in range(3): horiz(rr(.42 - .02 * k, .2, .06, 5), .035, .012, piedra, base, (.18 + .05 * k, -.78 - .2 * k, .005))
    w, d, h, c = 1.52, 1.2, .86, 1.5; perfil([(-w / 2, 0), (w / 2, 0), (w / 2, h), (0, c), (-w / 2, h)], d, .012, pared, cuerpo); caja(w + .1, d + .1, .07, piedra, cuerpo, (0, 0, 0), .03)
    f = -d / 2
    perfil(rr(.36, .64, .03, 4), .05, .012, blanco, cuerpo, (.18, f - .005, .37)); perfil(rr(.28, .56, .02, 4), .06, .012, madera, cuerpo, (.18, f - .015, .36)); bola(.022, mat("#e8c46a", .2, 1.), cuerpo, (.28, f - .055, .36)); caja(.46, .2, .05, piedra, cuerpo, (.18, f - .1, .02), .02)
    caja(.52, .24, .04, teja, cuerpo, (.18, f - .1, .74), .02)
    def ventana(x, y, z, a, b, gz):
        v = nulo("v", cuerpo, (x, y, z)); v.rotation_euler = (0, 0, gz); perfil(rr(a, b, .03, 4), .06, .012, blanco, v); perfil(rr(a - .08, b - .08, .015, 4), .066, .004, vidrio, v)
        placa(.026, b - .06, .08, .008, .005, blanco, v); placa(a - .06, .026, .08, .008, .005, blanco, v); caja(a + .08, .09, .035, piedra, v, (0, -.03, -b / 2 - .045), .015)
    ventana(-.38, f, .47, .42, .42, 0); ventana(w / 2, -.24, .47, .36, .42, math.pi / 2); ventana(w / 2, .28, .47, .36, .42, math.pi / 2); ventana(-w / 2, 0, .47, .5, .42, -math.pi / 2)
    disco(.15, .06, blanco, cuerpo, (0, f - .005, 1.06), bev=.015, n=48); disco(.115, .066, vidrio, cuerpo, (0, f - .008, 1.06), bev=.004, n=48)
    an = math.atan2(c - h, w / 2); L = (w / 2) / math.cos(an) + .2
    for s in (-1, 1):
        q = nulo("ag", tejado, (0, 0, c + .045)); q.rotation_euler = (0, s * an, 0); caja(L, d + .34, .075, teja, q, (s * L / 2 - s * .01, 0, 0), .025)
        for k in range(9): caja(L - .01, .028, .035, teja, q, (s * L / 2 - s * .005, -(d + .3) / 2 + .03 + k * (d + .24) / 8, .07), .012)
    barra((0, -(d + .36) / 2, c + .11), (0, (d + .36) / 2, c + .11), .055, teja, tejado)
    caja(.22, .22, .5, pared, tejado, (-.4, .22, 1.2), .02); caja(.29, .29, .06, piedra, tejado, (-.4, .22, 1.69), .02)
    barra((0, 0, 0), (.02, 0, .62), .05, ruido(mat("#7a5233", .85), "#5f3d25", "#946643", 8, .4), arbol); copa(.36, hoja, arbol, (0, 0, .82), 3); copa(.25, hoja2, arbol, (.17, -.1, .62), 5); copa(.24, hoja, arbol, (-.17, .04, .64), 8)
    for x, y, r, k in ((-.6, -.74, .15, 1), (-.4, -.78, .12, 2), (.62, -.74, .15, 6), (.95, -.5, .13, 7), (1.0, .5, .2, 9), (1.02, .16, .14, 4)): copa(r, hoja2 if k % 2 else hoja, setos, (x, y, r * .72), k, 3)
    R = random.Random(4)
    for k in range(16): x, y = R.uniform(-1.3, 1.35), R.uniform(-1.08, -.92); bola(.026, mat(("#ffffff", "#ffd34d", "#ff8f7a")[k % 3], .6), setos, (x, y, .05))
    # cerca blanca de madera alrededor del terreno, con la entrada libre delante de la puerta; cada tramo brota por separado
    est = mat("#fffdf6", .55, 0, .1); X, Y = 1.36, 1.06; TR = [((-X, -Y), (-.12, -Y), 4), ((.62, -Y), (X, -Y), 3), ((X, -Y), (X, Y), 6), ((X, Y), (-X, Y), 7), ((-X, Y), (-X, -Y), 6)]; pal, cu = [], []
    for a, b, n in TR:
        a, b = Vector((*a, 0)), Vector((*b, 0)); gz = math.atan2(b.y - a.y, b.x - a.x); t_ = nulo("tramo", lind, (a.x, a.y, 0)); t_.rotation_euler = (0, 0, gz); L = (b - a).length
        for z in (.13, .26): cu.append(caja(L, .03, .045, est, t_, (L / 2, .025, z), .012))
        for i in range(n): q = perfil([(-.042, 0), (.042, 0), (.042, .33), (0, .385), (-.042, .33)], .035, .006, est, t_, (L * i / (n - 1), 0, 0)); pal.append(q)
    return g, base, cuerpo, tejado, arbol, setos, pal, cu


# ---------- isotipo oficial (iso-habita.svg, caja 92 66 329 380) en relieve
ISO_I = [(92, 66), (191, 66), (191, 204), (92, 282)]; ISO_D = [(321, 66), (420, 66), (420, 282), (321, 204)]
ISO_C = [(92, 339), (256, 208), (420, 339), (420, 446), (321, 446), (321, 384)] + [(256 + 65 * math.cos(math.radians(a)), 384 - 65 * math.sin(math.radians(a))) for a in range(6, 180, 6)] + [(191, 384), (191, 446), (92, 446)]
def iso(alto, prof, bev, padre=None, loc=(0, 0, 0), az=None, ve=None):
    """Isotipo de frente (−Y), centrado; devuelve (padre, barra izquierda, barra derecha, casa)."""
    k = alto / 380; g = nulo("iso", padre, loc); az = az or mat(AZUL, .22, 0, .8); ve = ve or mat(VERDE, .22, 0, .8); P = lambda Q: [((x - 256) * k, (256 - y) * k) for x, y in Q]
    return g, perfil(P(ISO_I), prof, bev, az, g), perfil(P(ISO_D), prof, bev, az, g), perfil(P(ISO_C), prof, bev, ve, g)

def suelo(w, d, mats=None):      # placa de césped con su canto de tierra
    b = nulo("base"); pasto = ruido(mat("#66b24a", .85), "#4c9a3a", "#84c95a", 7, .5); tierra = ruido(mat("#8a5f3d", .9), "#6f4a2e", "#a5764d", 5, .5)
    horiz(rr(w - .05, d - .05, .3), .24, .07, tierra, b, (0, 0, -.32)); horiz(rr(w, d, .32), .13, .06, pasto, b, (0, 0, -.12)); return b
HOJA = lambda: (ruido(mat("#4a9a3c", .8), "#2f7a30", "#74bb4c", 5, .5), ruido(mat("#67ad45", .8), "#4c9238", "#92cc5d", 6, .5))
def arbolito(x, y, r, alt, s, padre=None, H=None):
    H = H or HOJA(); a = nulo("arbol", padre, (x, y, 0)); barra((0, 0, 0), (.02, 0, alt), .045, ruido(mat("#7a5233", .85), "#5f3d25", "#946643", 8, .4), a); copa(r, H[0], a, (0, 0, alt + r * .55), s); copa(r * .68, H[1], a, (r * .46, -r * .3, alt + r * .1), s + 2); copa(r * .64, H[0], a, (-r * .46, r * .1, alt + r * .12), s + 5); return a

def edificio(pisos=5):
    """Edificio de departamentos: devuelve (grupo, base, [pisos], azotea, [verdes])."""
    g = nulo("todo"); base = suelo(2.7, 2.3); base.parent = g; piedra = ruido(mat("#d8d0c3", .8), "#c6bcae", "#e8e1d5", 6, .25); muro, muro2 = mat("#fbf6ea", .7), mat("#e4ddcd", .7); blanco, vd = mat("#ffffff", .5, 0, .2), mat(VERDE, .38, 0, .35); vid = mat("#9fc9dd", .06, .1, 1.); luzv = mat("#ffdf9e", .1, 0, 1., .5); bar = mat("#cfe6ee", .05, 0, 1.); bar.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = .45
    w, d, h = 1.5, 1.15, .5; P = []; R = random.Random(7)
    for k in range(pisos):
        p = nulo("piso", g, (0, 0, k * h)); P.append(p); caja(w, d, h - .05, muro if k else muro2, p, (0, 0, 0), .04); caja(w + .07, d + .07, .06, blanco, p, (0, 0, h - .06), .03); f = -d / 2
        if k == 0:
            perfil(rr(.4, .36, .03, 4), .05, .01, blanco, p, (.0, f - .005, .2)); perfil(rr(.33, .32, .02, 4), .06, .01, vid, p, (0, f - .012, .19)); caja(.6, .3, .04, vd, p, (0, f - .12, .4), .02)
            for x in (-.5, .5): perfil(rr(.34, .26, .02, 4), .05, .01, blanco, p, (x, f - .003, .23)); perfil(rr(.29, .21, .015, 4), .056, .004, luzv, p, (x, f - .006, .23))
        else:
            for x in (-.4, .4):
                perfil(rr(.52, .3, .02, 4), .05, .01, blanco, p, (x, f - .003, .22)); perfil(rr(.47, .25, .015, 4), .056, .004, luzv if R.random() < .5 else vid, p, (x, f - .006, .22)); placa(.018, .25, .07, .005, .003, blanco, p, (x, f - .008, .22))
                caja(.62, .22, .035, blanco, p, (x, f - .11, .015), .015); caja(.6, .02, .13, bar, p, (x, f - .205, .05), .008); caja(.62, .03, .02, vd, p, (x, f - .205, .18), .008)
                if R.random() < .7: copa(.055, HOJA()[k % 2], p, (x + .2, f - .12, .09), k, 2)
        for y in (-.28, .28):
            for s in (-1, 1): perfil(rr(.36, .28, .02, 4), .05, .01, blanco, p, (s * w / 2, y, .22), (0, 0, s * math.pi / 2)); perfil(rr(.31, .23, .015, 4), .056, .004, luzv if R.random() < .45 else vid, p, (s * w / 2, y, .22), (0, 0, s * math.pi / 2))
    z = nulo("azotea", g, (0, 0, pisos * h)); caja(w + .02, d + .02, .1, blanco, z, (0, 0, -.03), .03); caja(.5, .42, .26, muro2, z, (.35, .2, .05), .03); caja(.58, .5, .05, vd, z, (.35, .2, .31), .02)
    for x, y, r in ((-.5, -.3, .11), (-.3, -.36, .08), (-.52, .1, .1)): copa(r, HOJA()[0], z, (x, y, .13), int(x * 50), 2)
    H = HOJA(); V = [arbolito(-1.05, -.55, .24, .42, 3, g, H), arbolito(1.06, -.3, .2, .36, 6, g, H)]
    for x, y, r in ((-.62, -.86, .12), (.66, -.84, .13), (.9, -.74, .1), (-.86, .7, .15)): V.append(copa(r, H[1], g, (x, y, r * .7), int(x * 90), 3))
    for k in range(3): horiz(rr(.44, .17, .05, 5), .03, .01, piedra, base, (0, -.76 - .17 * k, .005))
    return g, base, P, z, V

def terreno():
    """Lote en venta: césped, estacas con cordel y letrero con el isotipo. Devuelve (grupo, base, [estacas], [cordeles], letrero, [verdes])."""
    g = nulo("todo"); base = suelo(3.3, 2.6); base.parent = g; est, cor = mat("#fffdf6", .55, 0, .1), mat("#35c96d", .4, emi=.5); X, Y = 1.36, 1.02; E = [(-X, -Y), (0, -Y), (X, -Y), (X, 0), (X, Y), (0, Y), (-X, Y), (-X, 0)]; S, C = [], []
    for x, y in E: q = nulo("e", g, (x, y, 0)); barra((0, 0, 0), (0, 0, .44), .036, est, q); bola(.05, mat(VERDE, .3, 0, .6), q, (0, 0, .46)); S.append(q)
    for i in range(8): a, b = E[i], E[(i + 1) % 8]; o = barra((0, 0, 0), (b[0] - a[0], b[1] - a[1], 0), .014, cor, g); o.location = (a[0], a[1], .34); C.append(o)
    L = nulo("letrero", g, (.12, -.05, 0)); mad = ruido(mat("#a4683a", .5, 0, .3), "#8a5229", "#bb7d49", 4, .1)
    for x in (-.34, .34): barra((x, .03, 0), (x, .03, .62), .035, mad, L)
    placa(1.06, .86, .09, .12, .03, mat("#ffffff", .35, 0, .5), L, (0, 0, .92)); iso(.56, .05, .012, L, (0, -.06, .92))
    H = HOJA(); V = [arbolito(-.82, .45, .27, .46, 4, g, H), arbolito(.98, .55, .2, .34, 9, g, H)]
    for x, y, r in ((-.95, -.5, .12), (-.72, -.62, .09), (.9, -.55, .11), (.35, .72, .14)): V.append(copa(r, H[1], g, (x, y, r * .7), int(x * 70), 3))
    R = random.Random(9)
    for k in range(22): x, y = R.uniform(-1.2, 1.2), R.uniform(-.85, -.3); bola(.024, mat(("#ffffff", "#ffd34d", "#ff8f7a")[k % 3], .6), base, (x, y, .04))
    return g, base, S, C, L, V

def gota(R, alto, m, padre=None, n=96):
    """Pin de mapa de revolución con la punta en el origen."""
    c = alto - R; a0 = math.acos(R / c); P = [(0, 0)] + [(R * math.sin(a), -(c - R * math.cos(a))) for a in [a0 + (math.pi - a0) * k / 40 for k in range(41)]]
    P = [(.03, -.0)] + P[1:-1] + [(0, -alto)]; P[0] = (.0, .02); P.insert(1, (.045, -.02)); o = torno(P, m, padre, (0, 0, 0), (0, 0, 0), n); o.rotation_euler = (-math.pi / 2, 0, 0); return o
def pin(R=.62, alto=2., color=VERDE, marca=True, mate=False):
    g = nulo("pin"); gota(R, alto, mat(color, .16, 0, 1.), g); c = alto - R; disco(R * .74, R * .42, mat("#ffffff", .7 if mate else .25, 0, 0 if mate else .6), g, (0, -R * .84, c), bev=.05)
    if marca: iso(R * .98 if mate else R * .88, .08, .02, g, (0, -R * 1.05 - .03, c), *((mat(AZUL, .75), mat(VERDE, .75)) if mate else ()))
    else: disco(R * .4, .1, mat(color, .16, 0, 1.), g, (0, -R * 1.05 - .02, c), bev=.04)
    return g
def burbuja():
    g = nulo("bur"); bl = mat("#ffffff", .16, 0, 1.); w, h, r = 2.5, 2.05, .62; P = rr(w, h, r, 14); q = max(range(len(P)), key=lambda i: (-P[i][1] * 3 - abs(P[i][0] + .5)) if P[i][1] < -h / 2 + .02 else -99)
    placa(w, h, .5, r, .2, bl, g); perfil([(-.78, -.8), (-.18, -.8), (-.92, -1.5)], .3, .11, bl, g); iso(1.22, .2, .05, g, (0, -.3, .02)); return g
def chispa(r, m, padre=None, loc=(0, 0, 0), n=18):
    """Destello de cuatro puntas, abombado como un cojín (malla directa: las puntas finas no admiten el bisel de perfil())."""
    B = []
    for k in range(4):
        a = math.pi / 2 * k
        for j in range(n): t = j / n * math.pi / 2; x, y = math.cos(t) ** 2.7 + .0, math.sin(t) ** 2.7; B.append((r * (x * math.cos(a) - y * math.sin(a)), r * (x * math.sin(a) + y * math.cos(a))))
    N = len(B); V, F = [], []; E_ = [(1, 0), (.9, .075), (.7, .14), (.42, .185), (.18, .2)]
    for s_ in (-1, 1):
        o = len(V); V += [(x * e, s_ * d * r, z * e) for e, d in E_ for x, z in B] + [(0, s_ * .205 * r, 0)]
        for q in range(len(E_) - 1): F += [(o + q * N + i, o + q * N + (i + 1) % N, o + (q + 1) * N + (i + 1) % N, o + (q + 1) * N + i) for i in range(N)]
        F += [(o + (len(E_) - 1) * N + i, o + (len(E_) - 1) * N + (i + 1) % N, o + len(E_) * N) for i in range(N)]
    me = bpy.data.meshes.new("ch"); me.from_pydata(V, [], F); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = True
    o = bpy.data.objects.new("ch", me); bpy.context.scene.collection.objects.link(o); return _f(o, m, padre, loc)

# ---------- barrio en miniatura (inventado, sin nombres de calles: no representa una zona real)
def _malla(V, F, M, mats):
    me = bpy.data.meshes.new("k"); me.from_pydata(V, [], F); [me.materials.append(m) for m in mats]
    for f, k in zip(me.polygons, M): f.material_index = k
    return me
def casita(w, d, h, c, muro, techo, vid):      # cuerpo, tejado a dos aguas con alero y ventanas; origen en el suelo
    a, b = w / 2, d / 2; V = [(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0), (-a, -b, h), (a, -b, h), (a, b, h), (-a, b, h), (0, -b, c), (0, b, c)]; F = [(0, 1, 5, 8, 4), (1, 2, 6, 5), (2, 3, 7, 9, 6), (3, 0, 4, 7)]; M = [0] * 4
    al, q, g = .07, (c - h) / a, .05; e = h - al * q; n = len(V); V += [(-a - al, -b - al, e + g), (0, -b - al, c + g), (a + al, -b - al, e + g), (a + al, b + al, e + g), (0, b + al, c + g), (-a - al, b + al, e + g), (-a - al, -b - al, e), (0, -b - al, c), (a + al, -b - al, e), (a + al, b + al, e), (0, b + al, c), (-a - al, b + al, e)]
    F += [(n, n + 1, n + 4, n + 5), (n + 1, n + 2, n + 3, n + 4), (n + 6, n + 7, n + 1, n), (n + 7, n + 8, n + 2, n + 1), (n + 9, n + 10, n + 4, n + 3), (n + 10, n + 11, n + 5, n + 4), (n + 11, n + 6, n, n + 5), (n + 8, n + 9, n + 3, n + 2)]; M += [1] * 8
    def vent(p, u, an, al_):
        n = len(V); p, u = Vector(p), Vector(u); z = Vector((0, 0, 1)); V.extend(tuple(p + u * s * an / 2 + z * t * al_ / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))); F.append((n, n + 1, n + 2, n + 3)); M.append(2)
    for x in (-a * .5, a * .5): vent((x, -b - .006, h * .5), (1, 0, 0), a * .5, h * .42)
    for y in (-b * .5, b * .5): vent((a + .006, y, h * .5), (0, 1, 0), b * .45, h * .42); vent((-a - .006, y, h * .5), (0, -1, 0), b * .45, h * .42)
    return _malla(V, F, M, [muro, techo, vid])
def pon(me, loc, gz=0, e=1., padre=None):
    o = bpy.data.objects.new("k", me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (0, 0, gz); o.scale = (e,) * 3; o.parent = padre; return o
def barrio(PINES, nx=5, ny=9, L=3.1, cal=.62, sem=5):
    """Manzanas con casas de teja, parques y un río. PINES = manzanas (i, j) cuya casa principal lleva tejado verde; devuelve sus posiciones."""
    R = random.Random(sem); pas = L + cal; suelo_ = mat("#dfe5dc", .9); bpy.ops.mesh.primitive_plane_add(size=120); bpy.context.object.data.materials.append(suelo_); man, ace, par = mat("#f2efe6", .9), mat("#fbfaf5", .9), ruido(mat("#8cc76a", .9), "#7dbb5c", "#a5d680", 1.6, .2); muros = [mat(c, .75) for c in ("#fdf9ef", "#f6ead4", "#ffffff", "#f3dfc6")]; tejas = [mat(c, .85) for c in ("#c4623f", "#b5543a", "#d27a52", "#a84c33")]; ve = mat(VERDE, .75); vid = mat("#8fb6c4", .1, 0, .8)
    MC = []
    for k in range(9): h = R.uniform(.4, .82); MC.append(casita(R.uniform(.72, .95), R.uniform(.72, 1.), h, h + R.uniform(.26, .4), muros[k % 4], tejas[(k * 3) % 4], vid))
    MV = casita(1.12, 1.05, .8, 1.26, muros[2], ve, vid); H = HOJA(); COP = [copa(.3, H[k % 2], None, (0, 0, -50), 11 + k, 3).data for k in range(4)]; tr = mat("#7a5233", .85); bpy.ops.mesh.primitive_cylinder_add(radius=.035, depth=.34, vertices=10, location=(0, 0, -60)); TR = bpy.context.object.data; TR.materials.append(tr)
    def arb(x, y, e=1.): pon(TR, (x, y, .14 * e + .06), 0, e); pon(COP[R.randrange(4)], (x, y, .5 * e + .06), R.uniform(0, 6), e * R.uniform(.8, 1.15))
    linea = mat("#ffffff", .8); S = {}; J = lambda o: (setattr(o, "location", (0, 0, -70)), o.data)[1]
    ma, mm, mp, me_, mj = (J(q) for q in (horiz(rr(L + .16, L + .16, .3, 5), .05, .012, ace), horiz(rr(L - .06, L - .06, .24, 5), .05, .012, man), horiz(rr(L - .06, L - .06, .24, 5), .05, .012, par), horiz(rr(.9, .7, .33, 8), .04, .01, mat("#7cc7e8", .08, 0, 1.)), horiz(rr(1.9, 1.8, .2, 5), .03, .008, par))); ml = J(horiz(rr(.04, .3, .015, 2), .004, .001, linea))      # piezas repetidas: una sola malla para todas
    for i in range(-nx, nx + 1):
        for j in range(-ny, ny + 1):
            x0, y0 = i * pas, j * pas; parque = (i, j) in ((1, -1), (-2, 2), (2, 3), (-1, -3), (0, 5), (3, -3), (-3, -1)); pon(ma, (x0, y0, 0)); pon(mp if parque else mm, (x0, y0, .025))
            if parque:
                for _ in range(12): arb(x0 + R.uniform(-1.25, 1.25), y0 + R.uniform(-1.25, 1.25), R.uniform(.8, 1.35))
                pon(me_, (x0 + .2, y0 - .1, .05)); continue
            esp = (i, j) in PINES
            if esp: S[(i, j)] = (x0, y0); pon(MV, (x0, y0 - .1, .07), R.choice((0, math.pi / 2)) * 0 + .0); pon(mj, (x0, y0 - .1, .05))
            for a, b in ((-1, -1), (0, -1), (1, -1), (-1, 0), (0, 0), (1, 0), (-1, 1), (0, 1), (1, 1)):
                if esp and abs(a) + abs(b) < 2: continue
                x, y = x0 + a * 1.02, y0 + b * 1.02
                if R.random() < (.2 if (a, b) != (0, 0) else .75): arb(x + R.uniform(-.2, .2), y + R.uniform(-.2, .2), R.uniform(.8, 1.2)); continue
                pon(R.choice(MC), (x + R.uniform(-.05, .05), y + R.uniform(-.05, .05), .07), R.choice((0, math.pi / 2, math.pi, -math.pi / 2)), R.uniform(.86, 1.0))
            for k in range(4):
                if R.random() < .8: s = R.choice((-1, 1)); arb(x0 + R.uniform(-1.4, 1.4), y0 + s * 1.5, .62)
        for k in range(-60, 61): pon(ml, (i * pas + pas / 2, k * .62, .0)) if abs(k * .62) < 24 and i in (-2, -1, 0, 1) else None
    return S
