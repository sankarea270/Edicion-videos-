"""Iconos 3D del vídeo 3 v013: casa sobre su terreno («casa o terreno»), celular con llamada («conectarnos con el propietario») y monedas de soles («comisión»).
Todo modelado aquí por código. Los tiempos son los locales de cada escena en construir_v013.py (30 fps), así los efectos de sonido siguen en su sitio.
Uso: python iconos_v013.py <carpeta de trabajo con cel.png y poppins800.ttf> <casa|celular|monedas> [f0 f1 [paso]]"""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from base3d import *
W, que = os.path.abspath(sys.argv[1]), sys.argv[2]; num = [int(a) for a in sys.argv[3:]]
ac = lambda t, a, d: max(0., min(1., (t - a) / d)); lerp = lambda a, b, k: a + (b - a) * k; sale = lambda k: 1 - (1 - k) ** 4; suave = lambda k: k * k * (3 - 2 * k)
def muelle(t, t0, f=2.1, z=5.2):      # aparición con muelle amortiguado (se pasa un poco y se asienta), nada lineal
    u = t - t0; return 0. if u <= 0 else 1 - math.exp(-z * u) * math.cos(2 * math.pi * f * u)
def guarda(s, d, f): os.makedirs(f"{W}/{d}", exist_ok=True); s.render.filepath = f"{W}/{d}/{f:04d}.png"; bpy.ops.render.render(write_still=True)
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
def trazo(d, esc, n=14):      # trazado SVG (M, L, C, Z) a puntos, centrado
    k = d.replace(",", " ").split(); P, i, c = [], 0, None
    while i < len(k):
        q = k[i]
        if q in "ML": P.append((float(k[i + 1]), float(k[i + 2]))); i += 3
        elif q == "C":
            a = P[-1]; b, c_, e = [(float(k[i + 1 + 2 * j]), float(k[i + 2 + 2 * j])) for j in range(3)]; i += 7
            for j in range(1, n + 1): t = j / n; u = 1 - t; P.append(tuple(u ** 3 * a[z] + 3 * u * u * t * b[z] + 3 * u * t * t * c_[z] + t ** 3 * e[z] for z in (0, 1)))
        else: i += 1
    if P[0] == P[-1]: P.pop()
    return [((x - 103) * esc, -(y - 97) * esc) for x, y in P]
VERDE, AZUL = "#23A74F", "#2A98D5"

def casa():
    g = nulo("todo"); base = nulo("base", g); cuerpo = nulo("cuerpo", g); tejado = nulo("tejado", g); arbol = nulo("arbol", g, (-1.12, -.3, 0)); setos = nulo("setos", g); lind = nulo("lindero", g)
    pasto = ruido(mat("#66b24a", .85), "#4c9a3a", "#84c95a", 7, .5); tierra = ruido(mat("#8a5f3d", .9), "#6f4a2e", "#a5764d", 5, .5); pared = mat("#fbf6ea", .7)
    teja, blanco, madera = mat(VERDE, .38, .0, .35), mat("#ffffff", .5, 0, .2), ruido(mat("#a4683a", .5, 0, .3), "#8a5229", "#bb7d49", 4, .1); vidrio = mat("#ffdf9e", .08, 0, 1., .42); piedra = ruido(mat("#d8d0c3", .8), "#c6bcae", "#e8e1d5", 6, .25); hoja, hoja2 = ruido(mat("#4a9a3c", .8), "#2f7a30", "#74bb4c", 5, .5), ruido(mat("#67ad45", .8), "#4c9238", "#92cc5d", 6, .5)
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

if que == "casa":      # s2, local 3,12 → 4,42 (sale con 4,22)
    s = escena(520, 420, 40); camara_vista((0, -15.4, 7.4), (0, 0, .55), 4.15); luz((-7, -9, 11), (0, 0, .4), 1050, 3.2, (1, .95, .86)); luz((8, -7, 4), (0, 0, .4), 330, 6, (.86, .93, 1)); luz((3, 9, 8), (0, 0, .6), 700, 4, (1, .97, .88))
    g, base, cuerpo, tejado, arbol, setos, pal, cu = casa(); f0, f1, paso = (num + [93, 135, 1][len(num):])[:3]
    for f in range(f0, f1, paso):
        t = f / 30; e = lambda o, v: setattr(o, "scale", tuple(max(1e-3, x) for x in (v if isinstance(v, tuple) else (v,) * 3)))
        g.rotation_euler = (0, 0, lerp(-1.75, .5, sale(ac(t, 3.08, .8))) + .16 * suave(ac(t, 3.3, 1.2)) + .02 * math.sin(t * 3)); g.location.z = -.02 + .035 * math.sin((t - 3.1) * 3.1); e(base, muelle(t, 3.08, 1.9, 6.5))
        k = muelle(t, 3.16, 2.2, 6.5); e(cuerpo, (min(1, k * 1.05), min(1, k * 1.05), k)); q = ac(t, 3.24, .2); e(tejado, sale(q)); tejado.location.z = .9 * (1 - suave(q)) ** 2 - .05 * math.exp(-9 * max(0, t - 3.44)) * math.sin(max(0, t - 3.44) * 24)
        k = muelle(t, 3.3, 2.3, 5.); e(arbol, (k, k, k * (1 + .06 * math.sin(max(0, t - 3.3) * 14) * math.exp(-4 * max(0, t - 3.3))))); arbol.rotation_euler = (0, .05 * math.sin(t * 5.2), 0); e(setos, muelle(t, 3.34, 2.1, 5.6))
        for i, p in enumerate(pal): p.scale = (1, 1, max(1e-3, muelle(t, 3.52 + .012 * i, 2.3, 6.2))); p.hide_render = t <= 3.52 + .012 * i      # «terreno»: la cerca lo rodea
        for i, o in enumerate(cu): o.scale = (max(1e-3, suave(ac(t, 3.58 + .03 * i, .24))), 1, 1); o.hide_render = t < 3.58 + .03 * i
        guarda(s, "casa", f)
if que == "celular":      # s4, local 0,55 → 3,10 (sale con 2,90)
    s = escena(340, 460, 40); camara_vista((0, -20, 0), (0, 0, 0), 4.6); luz((-6, -10, 8), (0, 0, 0), 900, 4, (1, .97, .92)); luz((7, -8, -1), (0, 0, 0), 260, 5, (.88, .95, 1)); luz((3, 7, 6), (0, 0, 0), 900, 4)
    g = nulo("cel"); marco, vid, neg = mat("#e9ecea", .22, .95), mat("#06120c", .1, 0, 1.), mat("#c9d2cd", .3, .9)
    placa(1.72, 3.5, .2, .34, .07, marco, g); placa(1.64, 3.42, .03, .31, .012, vid, g, (0, -.095, 0)); pant = mat("#000000", .3, img=W + "/cel.png"); pant.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = .16; cara(1.55, 3.26, .26, pant, g, (0, -.1115, 0))
    for z, h in ((.95, .2), (.6, .36), (.18, .36)): placa(.06, h, .09, .03, .02, neg, g, (-.865, 0, z))
    placa(.06, .56, .09, .03, .02, neg, g, (.865, 0, .55))
    b = nulo("boton"); verde = mat("#2fc566", .3, 0, .7); disco(.46, .2, verde, b, bev=.08); tel = nulo("tel", b, (0, -.13, 0)); perfil(trazo("M 58 24 C 46 24 30 40 30 58 C 30 120 80 170 142 170 C 160 170 176 154 176 142 L 176 128 C 176 122 172 118 166 116 L 134 106 C 128 104 122 106 118 112 L 110 124 C 86 112 88 114 76 90 L 88 82 C 94 78 96 72 94 66 L 84 34 C 82 28 78 24 72 24 Z", .0033), .1, .022, mat("#ffffff", .4, 0, .4), tel)
    A = []
    for k in range(2):
        m = mat("#35c96d", .5, emi=.95); o = aro(.5, .02, m, None); A.append((o, m.node_tree.nodes["Principled BSDF"].inputs["Alpha"]))
    f0, f1, paso = (num + [16, 95, 1][len(num):])[:3]
    for f in range(f0, f1, paso):
        t = f / 30; k = muelle(t, .55, 1.7, 5.4); g.scale = (max(1e-3, k),) * 3
        tim = sum(math.exp(-3.4 * max(0, t - a)) * math.sin(max(0, t - a) * 41) * ac(t, a, .06) for a in (1.02, 1.95))      # vibra al sonar, dos veces, y se calma
        v = math.sin((t - .55) * 2.3); g.rotation_euler = (.06 + .03 * v, .09 + .055 * tim, lerp(-1.9, .34, sale(ac(t, .53, .75))) + .09 * v); g.location = (.16 + .012 * tim, 0, .06 + .04 * v - 1.1 * (1 - sale(ac(t, .53, .5))))
        k = muelle(t, .82, 2.2, 5.6); pul = 1 + .05 * math.exp(-5 * ((t - 1.02) % .93)) * (t > 1.02); b.scale = (max(1e-3, k * pul),) * 3; b.location = (-.86, -.75, -1.42 + .05 * math.sin((t - .5) * 2.3 + .8)); b.rotation_euler = (0, 0, .22 + .1 * v); tel.rotation_euler = (0, .16 * tim * 1.6, 0)
        for i, (o, al) in enumerate(A): u = ((t - 1.02 - .26 * i) % .93) / .93; on = t > 1.02 + .26 * i; o.location = (b.location.x, b.location.y + .12, b.location.z); o.rotation_euler = b.rotation_euler; q = lerp(.9, 1.5, sale(u)); o.scale = (q, q, q); al.default_value = (1 - u) ** 1.6 * .9 if on else 0; o.hide_render = not on
        guarda(s, "celular", f)
if que == "monedas":      # s5, local 3,35 → 4,84
    s = escena(420, 380, 48, mundo=[(.1, "#4a3012"), (.36, "#b98a45"), (.47, "#ffedc9"), (.58, "#e2bd7c"), (.78, "#fffaf0"), (.95, "#e9f0ff")], fuerza=1.05); camara_vista((0, -16, 1.6), (0, 0, 0), 3.8); luz((-5, -8, 7), (0, 0, 0), 620, 3, (1, .96, .86)); luz((6, -7, 1), (0, 0, 0), 260, 4, (1, .93, .8)); luz((1, 6, 5), (0, 0, 0), 420, 3)
    oro, oro2, mate = mat("#ffcb52", .19, 1.), mat("#f2ab2c", .32, 1.), mat("#d98f1c", .46, 1.); fu = bpy.data.fonts.load(W + "/poppins800.ttf")
    def moneda(r):
        g = nulo("m"); q = r / .8
        torno([(0, -.045), (.63, -.045), (.655, -.095), (.70, -.115), (.755, -.115), (.79, -.095), (.8, -.06), (.8, .06), (.79, .095), (.755, .115), (.70, .115), (.655, .095), (.63, .045), (0, .045)], oro, g, n=120)
        for k in range(72): a = 2 * math.pi * k / 72; barra((.797 * math.cos(a), -.07, .797 * math.sin(a)), (.797 * math.cos(a), .07, .797 * math.sin(a)), .012, oro2, g)
        aro(.595, .012, oro2, g, (0, -.047, 0)); aro(.595, .012, oro2, g, (0, .047, 0))
        for s_ in (1, -1):
            disco(.585, .012, mate, g, (0, -.046 * s_, 0), bev=.004, n=96)      # fondo satinado: el «S/» pulido resalta
            for tx, dx, dz, tam in (("S", -.13, .0, 1.02), ("/", .235, .0, .86)):
                c = bpy.data.curves.new("t", "FONT"); c.body = tx; c.font = fu; c.size = tam; c.align_x = "CENTER"; c.align_y = "CENTER"; c.extrude = .034; c.bevel_depth = .016; c.bevel_resolution = 3; c.shear = .3 if tx == "/" else 0; o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o)
                o.data.materials.append(oro); o.parent = g; o.rotation_euler = (math.pi / 2, 0, 0 if s_ > 0 else math.pi); o.location = (dx * s_, -.062 * s_, dz)
        g.scale = (q,) * 3; return g, q
    M = [(*moneda(.92), (.0, .0, .02), 3.30, (0, -.4, -2.2), 11.2, .28), (*moneda(.62), (1.12, .5, -.62), 3.40, (.2, .3, -2.0), 8.6, -.42), (*moneda(.5), (-1.14, .45, .74), 3.47, (-.3, .3, -2.4), 9.8, .5)]      # (pieza, escala, sitio, inicio, origen, giro, pose)
    f0, f1, paso = (num + [99, 146, 1][len(num):])[:3]
    for f in range(f0, f1, paso):
        t = f / 30
        for i, (g, q, p, t0, o, gi, po) in enumerate(M):
            k = ac(t, t0, .55); a = sale(k); u = max(0, t - t0 - .3); g.hide_render = t < t0
            for h in g.children_recursive: h.hide_render = t < t0
            g.location = (p[0] + o[0] * (1 - a), p[1] + o[1] * (1 - a), p[2] + o[2] * (1 - a) + .3 * math.sin(math.pi * k) + .05 * math.sin((t - t0) * 2.6 + i) * a); g.scale = (max(1e-3, q * lerp(.35, 1, sale(ac(t, t0, .3)))),) * 3
            g.rotation_euler = (.1 * math.sin(t * 2.2 + i), .1 * math.sin(t * 1.9 + i * 2) - .1 * i, po - gi * math.exp(-4.6 * max(0, t - t0)) + .3 * math.exp(-1.6 * u) * math.sin(u * 7.5))      # giro que pierde fuerza y se balancea al parar
        guarda(s, "monedas", f)
print("LISTO", que)
