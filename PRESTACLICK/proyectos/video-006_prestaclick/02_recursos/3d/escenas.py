"""Escenas 3D del vídeo 6 v003. Uso: python escenas.py <carpeta de trabajo con cel.png y lap.png> <s5|escudo|s2|fotos|puerta> [f0 f1 [paso]] [--previa]
Los tiempos son los locales de cada escena en construir_v003.py (30 fps), para que los efectos de sonido sigan cayendo en su sitio."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from piezas import *
from bpy_extras.object_utils import world_to_camera_view as wcv
W, que = os.path.abspath(sys.argv[1]), sys.argv[2]; num = [int(a) for a in sys.argv[3:] if a.lstrip("-").isdigit()]; PREV = "--previa" in sys.argv
ac = lambda t, a, d: max(0., min(1., (t - a) / d)); lerp = lambda a, b, k: a + (b - a) * k
sale = lambda k: 1 - (1 - k) ** 4
def rebote(k, s=1.5): k -= 1; return k * k * ((s + 1) * k + s) + 1
suave = lambda k: k * k * (3 - 2 * k)
def guarda(s, d, f): os.makedirs(f"{W}/{d}", exist_ok=True); s.render.filepath = f"{W}/{d}/{f:04d}.png"; bpy.ops.render.render(write_still=True)
def luces(e=1.):
    luz((-9, -16, 13), (0, 0, -1), 3000 * e, 8); luz((13, -11, 4), (0, 0, -1), 1300 * e, 7, (.8, .87, 1)); luz((5, 11, 9), (0, 0, -1), 2300 * e, 6, (.88, 1, .6)); luz((-10, 8, 2), (0, 0, -1), 1500 * e, 5, (.6, .72, 1))
def px(x, y, prof=0.): k = (30 + prof) / 30; return ((x - 540) / 100 * k, prof, (960 - y) / 100 * k)      # punto del mundo que cae en ese píxel
def inter(a, b, k): return tuple(lerp(p, q, k) for p, q in zip(a, b))
def pop(o, t, t0, esc, giro): k = ac(t, t0, .42); o.scale = (max(1e-4, esc * rebote(k)),) * 3; o.rotation_euler[2] += (1 - sale(k)) * giro
BORDE = {'s5': (180 / 1080, 910 / 1080, 1 - 1560 / 1920, 1 - 790 / 1920), 's2': (110 / 1080, 970 / 1080, 1 - 1330 / 1920, 1 - 890 / 1920)}      # zona que se renderiza (x0, x1, y0, y1): así se coloca luego el vídeo
M = paleta()
if que in ("s5", "s2"):
    s = escena(1080, 1920, 14 if PREV else 20, borde=BORDE[que]); M = paleta(); s.render.resolution_percentage = 33 if PREV else 100; camara_vista((0, -30, 0), (0, 0, 0), 19.2); luces()
if que == "s5":
    cel, man, cam = celular(M, W + "/cel.png"), mando(M), camara(M); bov, pue, rue, lu = boveda(M); BY, BE = 3.4, 1.06; bov.location = px(540, 1180, BY - 1.3)[0], BY, px(540, 1180, BY - 1.3)[2]
    b = bov.location; O = [(cel, px(336, 1040), 1.02, (.06, -.13, -.42), (-1.45, -.15, -.22)), (man, px(540, 1262, -1.2), 1.1, (-.42, .0, .16), (.0, -.5, -.62)), (cam, px(748, 1050), .97, (.08, .05, .46), (1.45, -.1, -.55))]
    led = lu.node_tree.nodes["Principled BSDF"].inputs
    def anima(f):
        t = f / 30
        for k, (o, p, e, g, c) in enumerate(O):
            v = math.sin((t - 1.1) * 2.6 + k * 1.3); o.rotation_euler = (g[0] + .05 * v, g[1], g[2] + (.34 * math.sin((t - 1.06) * 1.75 + k * .5)) * (1 if k != 1 else .8)); o.location = (p[0], p[1], p[2] + .1 * v); pop(o, t, 1.06 + k * .07, e, -2.6 + k * 2.6)
            j = suave(ac(t, 2.80, .30)); o.location = inter(tuple(o.location), px(*((452, 1010, -.6), (548, 1300, -1.9), (690, 1040, -.2))[k]), j); o.scale = tuple(v * lerp(1, .86, j) for v in o.scale)      # se juntan delante del hueco, para no cruzar la puerta
            q = ac(t, 3.08 + (.0, .16, .08)[k], .42)
            if q > 0:      # entra en la bóveda por la puerta abierta
                m = suave(q); fin = (b.x + c[0] * BE, b.y + c[1] * BE, b.z + c[2] * BE); L = inter(tuple(o.location), fin, m); o.location = (L[0], L[1], L[2] + .9 * math.sin(math.pi * m)); o.scale = (lerp(e * .86, .5, m),) * 3; o.rotation_euler = inter(tuple(o.rotation_euler), (.0 if k != 1 else -.5, 0, (-.25, 0, .25)[k]), m)
        k = ac(t, 2.94, .5); bov.scale = (max(1e-4, BE * rebote(k, 1.1)),) * 3; bov.location.z = b0z - 1.6 * (1 - sale(k)); bov.rotation_euler = (0, 0, lerp(.34, 0, suave(ac(t, 3.9, .85))) + .5 * (1 - sale(k))); bov.hide_render = t < 2.94
        for h in bov.children_recursive: h.hide_render = t < 2.94
        k = ac(t, 3.46, .42); pue.rotation_euler = (0, 0, -1.98 * (1 - k ** 2.4) - .03 * math.sin(math.pi * ac(t, 3.88, .16))); rue.rotation_euler = (0, math.radians(225) * rebote(ac(t, 4.02, .42), 1.4), 0)
        k = ac(t, 4.36, .08); led["Base Color"].default_value = lin("#DEF989") if k else lin("#bcc7fa"); led["Emission Color"].default_value = lin("#c8f04e"); led["Emission Strength"].default_value = k * lerp(2.2, 1.2, ac(t, 4.44, .3))
    b0z = b.z; f0, f1, paso = (num + [31, 155, 1][len(num):])[:3]
    for f in range(f0, f1, paso):
        if not PREV and os.path.exists(f"{W}/s5/{f:04d}.png"): continue
        anima(f); guarda(s, "s5p" if PREV else "s5", f)
    anima(133); bpy.context.view_layer.update(); c = wcv(s, s.camera, pue.matrix_world @ Vector((4.1, -.3, 1.78))); print("PILOTO", round(c.x * 1080), round((1 - c.y) * 1920)); c = wcv(s, s.camera, rue.matrix_world.translation); print("RUEDA", round(c.x * 1080), round((1 - c.y) * 1920))
if que == "s2":
    cel, lap, cam = celular(M, W + "/cel.png"), laptop(M, W + "/lap.png"), camara(M); O = [(cel, px(262, 1098), .84, (.06, -.1, -.42)), (lap, px(528, 1112), .78, (.1, 0, .26)), (cam, px(816, 1112), .84, (.08, .05, .46))]
    f0, f1, paso = (num + [40, 80, 1][len(num):])[:3]
    for f in range(f0, f1, paso):
        t = f / 30
        for k, (o, p, e, g) in enumerate(O): v = math.sin((t - 1.3) * 2.6 + k); o.location = (p[0], p[1], p[2] + .05 * v); o.rotation_euler = (g[0], g[1], g[2] + .26 * math.sin((t - 1.3) * 1.9 + k * .5)); pop(o, t, 1.34 + k * .07, e, -2.2 + k * 2.2)
        guarda(s, "s2p" if PREV else "s2", f)
if que == "escudo":      # insignia: gira al entrar (local 1,78) y se queda viva
    s = escena(420, 420, 30); M = paleta(); camara_vista((0, -14, .6), (0, 0, 0), 3.1); luz((-6, -9, 7), (0, 0, 0), 900, 5); luz((7, -6, 2), (0, 0, 0), 350, 4, (.8, .87, 1)); luz((2, 6, 6), (0, 0, 0), 700, 4); e = escudo(M)
    for f in range(*(num or [53, 97])): t = f / 30; k = ac(t, 1.78, .5); e.scale = (max(1e-4, rebote(ac(t, 1.78, .36), 1.8)),) * 3; e.rotation_euler = (0, 0, -5.6 * (1 - sale(k)) + .32 * math.sin((t - 1.9) * 2.6)); guarda(s, "escudo", f)
if que == "medallas":      # S6: escudo (local 0,24) y corazón (local 1,16), con el mismo giro de entrada
    for n, t0, f0, f1 in (("medalla1", .24, 7, 58), ("medalla2", 1.16, 34, 58)):
        if num and str(num[0]) != n[-1]: continue
        s = escena(420, 420, 30); M = paleta(); camara_vista((0, -14, .6), (0, 0, 0), 3.1); luz((-6, -9, 7), (0, 0, 0), 900, 5); luz((7, -6, 2), (0, 0, 0), 350, 4, (.8, .87, 1)); luz((2, 6, 6), (0, 0, 0), 700, 4); e = (escudo if n == "medalla1" else corazon)(M)
        for f in range(f0, f1, 23 if PREV else 1): t = f / 30; e.scale = (max(1e-4, rebote(ac(t, t0, .36), 1.8)),) * 3; e.rotation_euler = (0, 0, -5.6 * (1 - sale(ac(t, t0, .5))) + .32 * math.sin((t - t0 - .1) * 2.6)); guarda(s, n, f)
if que == "fotos":
    for n, fondo, piso in (("celular", "#DEF989", "#cfee78"), ("mando", "#2f56ff", "#1d46ff"), ("camara", "#CAD2F8", "#b9c4f7")):
        s = escena(820, 820, 40, transp=False); M = paleta(); camara_vista((0, -15, 2.4), (0, 0, -.05), 3.9 if n != "celular" else 4.3); luz((-6, -8, 9), (0, 0, 0), 620, 4); luz((7, -6, 3), (0, 0, 0), 200, 4, (.85, .9, 1)); luz((3, 4, 7), (0, 0, 0), 190, 3); s.world.node_tree.nodes['Background'].inputs[1].default_value = .42
        m = mat(fondo, .75); pf = [(-16, 0)] + [(3 + 3 * math.sin(math.radians(a)), 3 - 3 * math.cos(math.radians(a))) for a in range(0, 91, 9)] + [(6, 20)]; me = bpy.data.meshes.new("c"); me.from_pydata([(x, y, z) for y, z in pf for x in (-20, 20)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pf) - 1)])
        for q in me.polygons: q.use_smooth = True
        o = bpy.data.objects.new("c", me); s.collection.objects.link(o); o.data.materials.append(m)
        if n == "celular": g = celular(M, W + "/cel.png"); g.rotation_euler = (-.12, -.1, -.42); o.location.z = -1.72
        if n == "mando": g = mando(M); g.rotation_euler = (-.42, .0, .3); o.location.z = -1.22
        if n == "camara": g = camara(M); g.rotation_euler = (0, 0, .46); g.location.z = -.05; o.location.z = -.96
        s.render.filepath = f"{W}/foto_{n}.png"; bpy.ops.render.render(write_still=True)
if que == "puerta":      # puerta de la bóveda a pantalla completa (fin de S5 y principio de S6) y su rueda aparte, para girarla
    for n in ("puertaG", "ruedaG"):
        s = escena(1080, 1920, 36, transp=n == "ruedaG"); M = paleta(); camara_vista((0, -30, 0), (0, 0, 0), 19.2); luz((-26, -22, 26), (0, 0, 0), 9000, 14); luz((24, -20, -8), (0, 0, 0), 3600, 12, (.8, .87, 1)); luz((4, -14, 22), (0, 0, 0), 2200, 8)
        if n == "puertaG":
            placa(13, 22, .8, .5, .2, M["azul"], None, (0, .6, 0)); placa(9.9, 18.3, .1, .9, .04, M["azulM"], None, (0, .17, 0)); aro(4.0, .14, M["cromo"], None, (0, .1, 0)); disco(3.86, .16, M["navy"], None, (0, .12, 0), bev=.06)
            for a in range(0, 360, 30): r = math.radians(a + 15); disco(.17, .2, M["cromo"], None, (4.42 * math.cos(r), .1, 4.42 * math.sin(r)), bev=.07, n=32)
            for sx in (-1, 1):
                for z in (-8.2, -6.6, 6.6, 8.2): disco(.2, .2, M["cromo"], None, (sx * 4.3, .1, z), bev=.07, n=32)
        else: g = rueda(M); g.scale = (2.6,) * 3
        s.render.filepath = f"{W}/{n}.png"; bpy.ops.render.render(write_still=True)
print("LISTO", que)
