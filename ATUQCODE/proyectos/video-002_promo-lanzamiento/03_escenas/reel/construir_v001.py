"""AtuqCode · vídeo 2 (promo de lanzamiento), v001 (01-01-2027). Pedido: «elabora un vídeo nuevo, te pasé la referencia, es para promocionar nuestros servicios».
Referencia: anuncio de lanzamiento de una app (mano con móvil y letras de la marca, texto palabra a palabra sobre blanco con color abajo, anillo de tarjetas,
palabra con guías, logo, web que se aleja hasta un monitor, formulario, móvil, objetos 3D en rodillo con cursor, bolsa con código, cámara que se convierte en móvil, cierre).
Todo lo que se ve es propio de AtuqCode: su web, sus demos (rotuladas «demo»), su gato 3D y objetos hechos para este vídeo. Uso (desde esta carpeta): python3 construir_v001.py"""
import json, math, pathlib, random, re
from escaner import CSS as CSS_E, MARCO, ENLACE, IC, DY
R = pathlib.Path(__file__).parent; P = R / "../.."; J = json.load(open(P / "01_transcripcion/palabras.json")); W = J["palabras"]; b = J["pulso"]; TOTAL = J["total"]
def n(k): return round(k * b, 4)                       # segundo del pulso k
def q(k, d=-.05): return round(W[k]["i"] + d, 3)        # segundo en que empieza la palabra k (un pelo antes)
def Q(*ks): return [q(k) for k in ks]
C = dict(ideas=1.16, lanzar=5.50, anillo=7.16, simple=11.22, logo=n(28), web=n(32), form=n(36), clic=n(41), demos=n(42), rodillo=n(50), bolsa=n(60), movil=n(68), imaginas=n(74), realidad=n(78), fin=n(82))
SVG = re.sub(r"<\?xml.*?\?>", "", (R / "assets/img/marca_blanca.svg").read_text()); SG = json.load(open(R / "assets/img/signos.json"))
def ico(k): return f'<svg viewBox="0 0 256 256"><path d="{IC[k]}"/></svg>'
tr = [0]
def vid(i, src, ini, fin, st="", ms=0, cls=""):
    tr[0] += 1; return f'<video id="{i}" class="clip {cls}" style="{st}" data-start="{round(ini, 4)}" data-duration="{round(fin - ini, 4)}" data-media-start="{ms}" src="assets/video/{src}" muted playsinline data-track-index="{tr[0]}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if k == " " else k}</span></span>' for k in s)
def t(i, s, y, size, cls="", l=False): return f'<div class="t {cls}" id="{i}" style="top:{y}px;font-size:{size}px" data-layout-allow-overlap data-layout-allow-occlusion>{let(s) if l else pal(s)}</div>'
DEC = 'aria-hidden="true" data-layout-ignore data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion'
def obj(i, o, x, y, s, cls="", ext=""): return f'<div class="ob {cls}" id="{i}" style="left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s}px;height:{s}px;background-image:url(assets/img/s_{o}.webp);background-size:{48 * s}px {s}px{ext}" {DEC}></div>'
def pompa(i, o, x, y, s): return f'<div class="po" id="{i}" style="left:{x - s / 2:.0f}px;top:{y - s / 2:.0f}px;width:{s}px;height:{s}px" {DEC}>{obj(i + "o", o, s / 2, s / 2, round(s * .74))}<img src="assets/img/pompa.webp" alt=""></div>'
random.seed(8)
# ---- tarjetas del anillo: (imagen, ancho)
A1 = [("c_boceto", 236), ("p_ladera", 250), ("c_tipo", 176), ("p_forge_m", 128), ("c_codigo", 250), ("p_cereza", 160), ("c_carrito", 236), ("p_atuq", 250), ("c_paleta", 176), ("p_forge", 250), ("c_signos", 176)]
A2 = [("p_forge2", 290), ("c_tipo", 200), ("p_origen", 186), ("c_publicado", 270), ("p_atuq_m", 146), ("p_ladera", 290), ("c_signos", 200), ("c_codigo", 280), ("p_taza", 186), ("c_paleta", 200), ("p_forge", 290), ("c_boceto", 264), ("p_forge_m", 146), ("c_carrito", 264), ("p_cereza", 186), ("p_atuq", 290)]
G = []; tarj = {1: "", 2: ""}; CEL = [(x + random.randint(-34, 34), s * (y + random.randint(-26, 26))) for s in (-1, 1) for y in (365, 590, 820) for x in (-440, -218, 4, 226, 446)]   # sitios de las tarjetas sueltas, lejos del texto
for an, L, RA in ((1, A1, 545), (2, A2, 872)):
    for k, (im, w) in enumerate(L):
        a = 360 / len(L) * k + (0 if an == 1 else 9); i = f"g{an}_{k}"
        x, y = RA * math.sin(math.radians(a)), -RA * math.cos(math.radians(a))
        fx, fy = min(CEL, key=lambda c: (c[0] - x) ** 2 + (c[1] - y) ** 2); CEL.remove((fx, fy))   # antes de ordenarse flotan sueltas
        G.append(dict(i=i, x=round(x), y=round(y), r=round(a, 1), fx=fx, fy=fy, fr=random.randint(-16, 16), z=round(random.uniform(.74, 1.04), 2), d=round(random.uniform(0, .34), 2), an=an))
        tarj[an] += f'<div class="ta" id="{i}" style="width:{w}px" {DEC}><img src="assets/img/{im}.webp" alt=""></div>'
# ---- filas de objetos que cruzan
FI = [["web", "codigo", "tienda", "nube", "app", "tresd", "auto", "gato"], ["tresd", "auto", "app", "web", "nube", "codigo", "gato", "tienda"], ["nube", "tienda", "gato", "codigo", "auto", "web", "tresd", "app"], ["app", "gato", "tresd", "tienda", "web", "auto", "nube", "codigo"]]
def fila(i, L, y, s=250, g=300): return f'<div class="fi" id="{i}" style="top:{y}px" {DEC}>' + "".join(obj(f"{i}_{k}", o, k * g + s / 2, s / 2, s) for k, o in enumerate(L)) + "</div>"
# ---- rodillo de objetos
ROD = ["nube", "codigo", "tresd", "auto", "web", "gato", "nube", "tienda", "codigo", "tresd", "app"]; PASO = 760
def casilla(k, o):
    d = {4: ("web", n(52)), 7: ("tienda", n(55)), 10: ("app", n(58))}.get(k); s = 700; st = f"left:{540 - s / 2:.0f}px;top:{k * PASO - s / 2:.0f}px;width:{s}px;height:{s}px"
    return f'<img class="ro" id="ro{k}" style="{st}" src="assets/img/o_{o}.webp" alt="" {DEC}>' + (vid(f"vr{k}", f"{d[0]}.webm", d[1], min(d[1] + 1.6, C["bolsa"]), st) if d else "")
# ---- servicios (los que anuncia atuqcode.com)
SER = [("web", "páginas", "web", 40, 300), ("tienda", "tiendas", "en línea", 590, 470), ("app", "aplicaciones", "móviles", 24, 735), ("tresd", "experiencias", "3D", 590, 905), ("auto", "automatizaciones", "a medida", 24, 1170), ("nube", "plataformas", "SaaS", 590, 1340)]
serv = "".join(f'<div class="se" id="se{k}" style="left:{x}px;top:{y}px;width:{540 if k == 4 else 466}px" data-layout-allow-overlap data-layout-allow-occlusion>{obj(f"seo{k}", o, 92, 88, 168)}<div>{a}<br><b>{c}</b></div></div>' for k, (o, a, c, x, y) in enumerate(SER))
MSG = "Hola, tengo una cafetería y quiero vender mi café por internet."
msg = "".join('<span class="pa">' + "".join(f"<i>{k}</i>" for k in w + " ").replace("<i> </i>", "<i>&nbsp;</i>") + "</span>" for w in MSG.split())
CUR = '<svg viewBox="0 0 120 150"><path d="M14 10 L14 112 L40 88 L58 130 L80 120 L62 80 L98 80 Z" fill="#0b0c0f" stroke="#fff" stroke-width="9" stroke-linejoin="round"/></svg>'
LX = [62, 250, 348, 580, 748, 838]   # no se usa como rejilla: solo referencia de las guías
html = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>AtuqCode · promo de lanzamiento v001</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
@font-face {{ font-family: "Hanken Grotesk"; src: url("assets/fonts/HankenGrotesk.woff2") format("woff2"); font-weight: 100 900; font-display: block; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #fff; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #fff; font-family: "Hanken Grotesk", sans-serif; color: #0b0c0f; }}
.sc {{ position: absolute; inset: 0; opacity: 0; overflow: hidden; }} .cam {{ position: absolute; inset: 0; will-change: transform; }} .lleno {{ left: 0; top: 0; width: 1080px; height: 1920px; }}
video {{ position: absolute; display: block; }}
.t {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; font-weight: 800; letter-spacing: -.056em; line-height: 1; }} .t.s {{ font-weight: 560; letter-spacing: -.042em; }} .bl {{ color: #fff; }}
.w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; will-change: transform, opacity, filter; }}
.ob {{ position: absolute; background-repeat: repeat-x; background-position: 0 0; }} .po {{ position: absolute; opacity: 0; will-change: transform; }} .po img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
.le {{ position: absolute; font-weight: 900; font-size: 470px; letter-spacing: -.06em; line-height: 1; color: #fff; opacity: 0; will-change: transform; }}
.fi {{ position: absolute; left: 0; width: 2400px; height: 250px; opacity: 0; will-change: transform; }}
.an {{ position: absolute; left: 540px; top: 960px; width: 0; height: 0; }} .ta {{ position: absolute; left: 0; top: 0; opacity: 0; transform-origin: 0 0; will-change: transform; }} .ta img {{ display: block; width: 100%; border-radius: 20px; box-shadow: 0 18px 44px rgba(16,30,90,.22); transform: translate(-50%, -50%); }}
.gu {{ position: absolute; background: #3d6cf0; }} #caja {{ position: absolute; left: 66px; top: 824px; width: 948px; height: 318px; border: 5px solid #3d6cf0; opacity: 0; }} #caja i {{ position: absolute; width: 30px; height: 30px; background: #fff; border: 5px solid #3d6cf0; }}
.cu {{ position: absolute; width: 120px; height: 150px; opacity: 0; filter: drop-shadow(0 14px 20px rgba(8,16,50,.35)); will-change: transform; }}
.azu {{ background: #3d6cf0; color: #fff; }}
.mk {{ position: absolute; opacity: 0; will-change: transform; }} .mk svg {{ display: block; width: 100%; height: auto; }} .ar {{ position: absolute; border-radius: 50%; border: 5px solid #fff; opacity: 0; }}
.wm {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; letter-spacing: .15em; padding-left: .15em; line-height: 1; color: #fff; font-weight: 300; }} .wm b {{ font-weight: 800; }}
#fo {{ opacity: 0; position: absolute; left: 66px; top: 560px; width: 948px; height: 800px; border-radius: 52px; background: #fff; box-shadow: 0 50px 120px rgba(6,20,84,.42); color: #0b0c0f; }} #fo .ro1 {{ position: absolute; left: 60px; top: 58px; font-size: 46px; font-weight: 600; letter-spacing: -.035em; color: #5d6676; line-height: 1; }}
#msg {{ position: absolute; left: 60px; top: 152px; width: 850px; font-size: 84px; font-weight: 700; letter-spacing: -.045em; line-height: 1.12; }} #msg .pa {{ display: inline-block; white-space: nowrap; }} #msg i {{ font-style: normal; opacity: 0; }} #car {{ position: absolute; left: 62px; top: 162px; width: 7px; height: 78px; background: #3d6cf0; }}
#env {{ position: absolute; right: 56px; bottom: 56px; width: 470px; height: 132px; border-radius: 66px; background: #3d6cf0; color: #fff; font-size: 54px; font-weight: 700; letter-spacing: -.035em; line-height: 126px; text-align: center; }}
.de {{ position: absolute; left: 54px; top: 1190px; height: 84px; padding: 0 42px; border-radius: 42px; background: #fff; color: #0b0c0f; font-size: 42px; font-weight: 600; letter-spacing: -.03em; line-height: 80px; white-space: nowrap; opacity: 0; box-shadow: 0 18px 44px rgba(16,30,90,.25); }}
.ro {{ position: absolute; }} #ven {{ position: absolute; inset: 0; -webkit-mask-image: linear-gradient(180deg, transparent 436px, #000 512px, #000 1196px, transparent 1264px); mask-image: linear-gradient(180deg, transparent 436px, #000 512px, #000 1196px, transparent 1264px); }} #col {{ position: absolute; left: 0; top: 860px; width: 1080px; height: 0; will-change: transform; }}
{CSS_E}
.esq, .enl {{ opacity: 0; will-change: transform; }}
.se {{ position: absolute; width: 466px; height: 176px; border-radius: 44px; background: rgba(255,255,255,.96); box-shadow: 0 30px 70px rgba(4,14,60,.38); opacity: 0; will-change: transform; }} .se > div:last-child {{ position: absolute; left: 184px; top: 42px; font-size: 42px; font-weight: 560; letter-spacing: -.04em; line-height: 46px; color: #0b0c0f; white-space: nowrap; }} .se b {{ font-weight: 800; font-size: 50px; letter-spacing: -.045em; }}
.mu {{ position: absolute; left: -54px; top: -96px; width: 1188px; height: 2112px; }}
#url {{ position: absolute; left: 130px; top: 1078px; width: 820px; height: 158px; border-radius: 79px; background: #fff; color: #0b0c0f; font-size: 94px; font-weight: 800; letter-spacing: -.05em; line-height: 146px; text-align: center; opacity: 0; }}
.co {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; align-items: center; gap: 20px; font-size: 50px; font-weight: 600; letter-spacing: -.03em; color: #fff; line-height: 1; opacity: 0; }} .co svg {{ width: 54px; height: 54px; fill: #fff; flex: none; }} .co span {{ width: 24px; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<!-- fondos compartidos -->
<div class="sc" id="fb">{vid("vb1", "fondo_blanco.mp4", C["ideas"] - .2, C["ideas"] + 11.8, "", 0, "lleno")}{vid("vb2", "fondo_blanco.mp4", C["ideas"] + 11.8, C["logo"] + .1, "", 0, "lleno")}</div>
<!-- 1 · mano con el móvil, letras de la marca detrás -->
<div class="sc" id="s1">{vid("vm1", "fondo_malla.mp4", 0, 1.6, "", 0, "lleno")}<div class="cam" id="k1">
{"".join(f'<div class="le" id="le{k}" style="left:{x}px;top:{y}px" {DEC}>{c}</div>' for k, (c, x, y) in enumerate([("A", 30, 120), ("T", 372, 60), ("U", 690, 130), ("Q", -40, 560), ("C", 800, 540), ("O", -70, 1010), ("D", 800, 960), ("E", 820, 1390)]))}
{vid("vmano", "mano.webm", 0, 1.8333, "left:-10px;top:400px;width:1110px;height:1542px")}{pompa("po1", "tienda", 190, 520, 300)}{pompa("po2", "codigo", 905, 380, 250)}{pompa("po3", "nube", 930, 1210, 270)}{pompa("po4", "tresd", 130, 1000, 220)}</div></div>
<!-- 2 · toda gran idea tiene una parte agotadora: hacerla realidad -->
<div class="sc" id="s2">{vid("ide", "tresd.webm", C["ideas"], C["ideas"] + 1.6, "left:270px;top:1040px;width:540px;height:540px;opacity:0")}{t("a1", "toda gran", 560, 170)}{t("a2", "idea", 700, 400, "", True)}{t("a3", "tiene una parte", 740, 120, "s")}{t("a4", "agotadora", 870, 232, "", True)}
{fila("fi1", FI[0], 250)}{fila("fi2", FI[1], 530)}{fila("fi3", FI[2], 1150)}{fila("fi4", FI[3], 1430)}{t("a5", "hacerla", 790, 120, "s")}{t("a6", "realidad", 890, 250, "", True)}</div>
<!-- 3 · tarjetas sueltas y anillo -->
<div class="sc" id="s3"><div class="cam" id="k3"><div class="an" id="an2">{tarj[2]}</div><div class="an" id="an1">{tarj[1]}</div></div>{t("b1", "tú solo quieres", 790, 112, "s")}{t("b2", "lanzarla", 886, 236, "", True)}
{t("b3", "pero antes", 800, 116, "s")}{t("b4", "toca resolver", 910, 150)}{t("b5", "toca resolver", 800, 80, "s")}{t("c1", "el diseño", 890, 196)}{t("c2", "el código", 890, 196)}{t("c3", "la tienda", 890, 196)}{t("c4", "el hosting", 890, 186)}</div>
<!-- 4 · ¿y si fuera simple? -->
<div class="sc" id="s4"><div class="cam" id="k4">{"".join(f'<div class="gu" id="gh{k}" style="left:0;top:{y}px;width:1080px;height:3px;opacity:0"></div>' for k, y in enumerate((824, 1139)))}{"".join(f'<div class="gu" id="gv{k}" style="left:{x}px;top:0;width:3px;height:1920px;opacity:0"></div>' for k, x in enumerate((66, 1011)))}
<div id="caja"><i style="left:-16px;top:-16px"></i><i style="right:-16px;top:-16px"></i><i style="left:-16px;bottom:-16px"></i><i style="right:-16px;bottom:-16px"></i></div>{t("d1", "¿y si fuera", 660, 124, "s")}{t("d2", "simple?", 856, 250, "", True)}<div class="cu" id="cu1" style="left:0;top:0">{CUR}</div></div></div>
<!-- 5 · somos atuqcode -->
<div class="sc azu" id="s5"><div class="cam" id="k5">{"".join(f'<div class="ar" id="ar{k}" style="left:240px;top:500px;width:600px;height:600px"></div>' for k in range(3))}<div class="mk" id="mk5" style="left:360px;top:560px;width:360px">{SVG}</div>{t("e1", "somos", 380, 100, "s bl")}<div class="wm" id="e2" style="top:1190px;font-size:142px" data-layout-allow-overlap><b>{let("ATUQ")}</b>{let("CODE")}</div></div></div>
<!-- 6 · la web a pantalla completa se aleja hasta el monitor; formulario -->
<div class="sc" id="s6"><div class="cam" id="k6">{vid("vmon", "monitor.mp4", C["web"] - .24, C["form"] + .06, "", 0, "lleno")}</div>{t("f1", "cuéntanos", 270, 110, "s bl")}{t("f2", "qué necesitas", 372, 166, "bl")}</div>
<div class="sc azu" id="s6b"><div class="cam" id="k6b"><div class="mk" id="mk6" style="left:455px;top:290px;width:170px">{SVG}</div><div id="fo"><div class="ro1">cuéntanos tu proyecto</div><div id="msg">{msg}</div><i id="car"></i><div id="env">enviar mensaje</div></div>{pompa("po9", "tienda", 900, 480, 300)}{pompa("po10", "web", 180, 1440, 320)}{"".join(f'<div class="ar" id="on{k}" style="left:523px;top:1038px;width:400px;height:400px"></div>' for k in range(3))}<div class="cu" id="cu2" style="left:0;top:0">{CUR}</div></div></div>
<!-- 7 · el móvil con las demos -->
<div class="sc" id="s7">{vid("vm7", "fondo_malla.mp4", C["demos"] - .3, C["rodillo"] + .3, "", 4, "lleno")}<div class="cam" id="k7">{vid("vdem", "tel_demos.webm", C["demos"] - .1, C["demos"] - .1 + 124 / 30, "left:96px;top:392px;width:888px;height:1580px")}</div>
{t("h0", "nosotros", 214, 96, "s")}{t("h1", "lo diseñamos", 306, 152)}{t("h2", "lo programamos", 306, 138)}{t("h3", "y lo publicamos", 306, 138)}<div class="de" id="de1" data-layout-allow-overlap data-layout-allow-occlusion>demo · Ladera</div><div class="de" id="de2" data-layout-allow-overlap data-layout-allow-occlusion>demo · Forge Fitness</div></div>
<!-- 8 · tu nueva web / tienda / aplicación -->
<div class="sc" id="s8">{vid("vb8", "fondo_blanco.mp4", C["rodillo"] - .3, C["bolsa"] + .05, "", 2, "lleno")}{t("j0", "tu nueva", 290, 150, "s")}<div id="ven"><div id="col">{"".join(casilla(k, o) for k, o in enumerate(ROD))}</div></div>{t("j1", "web", 1270, 330, "", True)}{t("j2", "tienda", 1270, 310, "", True)}{t("j3", "aplicación", 1290, 222, "", True)}<div class="cu" id="cu3" style="left:0;top:0">{CUR}</div></div>
<!-- 9 · la cámara lee el código de la bolsa -->
<div class="sc" id="s9"><div class="cam" id="k9" style="background:#b58d5c"><img src="assets/img/bolsa.webp" alt="" style="position:absolute;left:-54px;top:{DY - 326}px;width:1188px;height:2571px" {DEC}></div>{MARCO}{ENLACE}</div>
<!-- 10 · la cámara se vuelve móvil: la web y los servicios -->
<div class="sc azu" id="s10"><div class="cam" id="k10">{vid("vser", "tel_servicios.webm", C["movil"], C["realidad"] + .1, "", 0, "lleno")}{serv}</div>{t("m1", "tú la", 700, 210, "bl")}{t("m2", "imaginas", 880, 270, "bl", True)}</div>
<div class="sc" id="s9t">{t("l1", "solo", 146, 84, "s")}{t("l2", "escanea", 212, 176, "", True)}{t("l3", "y mira todo lo que", 172, 104, "s")}{t("l4", "podemos crear juntos", 274, 110)}</div>
<!-- 11 · nosotros la hacemos realidad -->
<div class="sc" id="s11">{vid("vb11", "fondo_blanco.mp4", C["realidad"] - .1, C["fin"] + .4, "", 6, "lleno")}<div class="cam" id="k11">{pompa("po5", "web", 150, 820, 240)}{pompa("po6", "tienda", 930, 900, 270)}{pompa("po7", "app", 170, 1440, 280)}{pompa("po8", "auto", 905, 1500, 230)}{vid("vgato", "gato.webm", C["realidad"] - .05, C["fin"] + .4, "left:170px;top:760px;width:740px;height:740px")}<img id="pg" src="assets/img/pompa.webp" alt="" style="position:absolute;left:150px;top:740px;width:780px;opacity:0" {DEC}></div>{t("o1", "nosotros la hacemos", 262, 104, "s")}{t("o2", "realidad", 366, 250, "", True)}</div>
<!-- 12 · cierre -->
<div class="sc azu" id="s12"><div class="cam" id="k12"><img class="mu" id="mu0" src="assets/img/muro_0.webp" alt="" {DEC}><img class="mu" id="mu1" src="assets/img/muro_1.webp" alt="" style="opacity:0" {DEC}><img class="mu" id="mu2" src="assets/img/muro_2.webp" alt="" style="opacity:0" {DEC}></div><div id="velo" style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 60% at 50% 50%, rgba(6,20,84,.66) 0%, rgba(6,20,84,.34) 62%, rgba(4,12,54,.62) 100%)" {DEC}></div>
<div class="mk" id="mk12" style="left:410px;top:236px;width:260px">{SVG}</div><div class="wm" id="p1" style="top:694px;font-size:136px" data-layout-allow-overlap><b>{let("ATUQ")}</b>{let("CODE")}</div>{t("p2", "software y diseño", 852, 92, "s bl")}{t("p3", "desde cusco", 948, 92, "bl")}
<div id="url">atuqcode.com</div><div class="co" id="co1" style="top:1296px">{ico("instagram")}@atuqcodesite<span></span>{ico("facebook")}Atuq Code</div><div class="co" id="co2" style="top:1380px">{ico("pin")}Cusco, Perú</div></div>
<audio id="aud" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="60" data-volume="1" src="assets/audio/mezcla_v001.wav"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}}; const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}, C = {json.dumps(C)}, FIN = {TOTAL}, B = {b}, AZ = "#3d6cf0", NE = "#0b0c0f";
const $ = s => document.querySelectorAll(s), ft = (s, a, z, t) => tl.fromTo(s, a, Object.assign({{}}, z, I), t), ON = (i, a, z) => {{ tl.set("#" + i, {{ opacity: 1 }}, a); if (z) tl.set("#" + i, {{ opacity: 0 }}, z); }};
// palabras: entran con la voz, con un destello del azul de la marca que se asienta en negro
const WD = (id, ts, d = .42, c = NE) => $("#" + id + " .i").forEach((e, k) => {{ ft(e, {{ opacity: 0, y: 34, scale: .94, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: d, ease: "power3.out" }}, ts[k]); if (c) ft(e, {{ color: AZ }}, {{ color: c, duration: .6, ease: "power2.in" }}, ts[k]); }});
const BG = (id, t, st = .024, c = NE) => {{ ft("#" + id + " .i", {{ opacity: 0, y: 110, scale: .8, rotation: 5, filter: "blur(18px)" }}, {{ opacity: 1, y: 0, scale: 1, rotation: 0, filter: "blur(0px)", duration: .55, ease: "expo.out", stagger: st }}, t); if (c) $("#" + id + " .i").forEach((e, k) => ft(e, {{ color: AZ }}, {{ color: c, duration: .7, ease: "power2.in" }}, t + k * st)); }};
const OUT = (ids, t, d = .18) => ids.split(" ").forEach(i => tl.to("#" + i, {{ opacity: 0, y: -46, filter: "blur(14px)", duration: d, ease: "power2.in" }}, t));
const SP = (id, a, z) => {{ const e = document.getElementById(id), s = parseFloat(e.style.width), k = Math.ceil((z - a) / 1.6); ft(e, {{ backgroundPosition: "0px 0px" }}, {{ backgroundPosition: (-48 * s) + "px 0px", duration: 1.6, ease: "steps(48)", repeat: k - 1 }}, a); }};
const PO = (id, t, z, dy = 26) => {{ ft("#" + id, {{ opacity: 0, scale: .2, y: 120 }}, {{ opacity: 1, scale: 1, y: 0, duration: .5, ease: "back.out(1.7)" }}, t); ft("#" + id, {{ y: 0 }}, {{ y: -dy, duration: Math.max(.3, z - t - .52), ease: "sine.inOut" }}, t + .52); SP(id + "o", t, z); }};
const ANI = (id, t, r0, r1, d = .7) => {{ tl.set("#" + id, {{ opacity: .9 }}, t); ft("#" + id, {{ scale: r0 }}, {{ scale: r1, duration: d, ease: "power2.out" }}, t); ft("#" + id, {{ opacity: .9 }}, {{ opacity: 0, duration: d * .6, ease: "power1.in" }}, t + d * .4); }};
const CUR = (id, t, x0, y0, x1, y1, d = .5) => {{ tl.set("#" + id, {{ opacity: 1 }}, t); ft("#" + id, {{ x: x0, y: y0 }}, {{ x: x1, y: y1, duration: d, ease: "power3.out" }}, t); }};
const TAP = (id, t) => {{ ft("#" + id, {{ scale: 1, transformOrigin: "14px 10px" }}, {{ scale: .8, duration: .08, ease: "power2.in" }}, t - .08); ft("#" + id, {{ scale: .8 }}, {{ scale: 1, duration: .22, ease: "back.out(2)" }}, t); }};
// 1 · arranque
ON("s1", 0, C.ideas + .24); [0, 1, 2, 3, 4, 5, 6, 7].forEach(k => {{ const t = .02 + [0, 1, 2, 3, 2, 4, 3, 5][k] * .035; tl.set("#le" + k, {{ opacity: 1 }}, t); ft("#le" + k, {{ scale: .1, rotation: -24 + k * 7, y: 420 - k * 40 }}, {{ scale: 1, rotation: [-9, 4, 9, -12, 10, -6, 8, 12][k], y: 0, duration: .55, ease: "back.out(1.5)" }}, t); }});
ft("#vmano", {{ y: 620, rotation: 10, scale: .92, transformOrigin: "40% 100%" }}, {{ y: 0, rotation: 0, scale: 1, duration: .5, ease: "expo.out" }}, 0); ft("#vmano", {{ scale: 1 }}, {{ scale: 1.03, duration: .5, ease: "none" }}, .52);
PO("po1", .22, 1.4); PO("po2", .30, 1.4); PO("po3", .38, 1.4); PO("po4", .44, 1.4);
ft("#vmano", {{ y: 0, rotation: 0 }}, {{ y: 1700, rotation: 14, duration: .36, ease: "power3.in" }}, C.ideas - .2); [0, 1, 2, 3, 4, 5, 6, 7].forEach(k => tl.to("#le" + k, {{ y: -900 - k * 60, duration: .34, ease: "power3.in" }}, C.ideas - .22 + k * .01)); [1, 2, 3, 4].forEach(k => tl.to("#po" + k, {{ scale: 1.5, opacity: 0, duration: .22, ease: "power2.in" }}, C.ideas - .12 + k * .02)); ft("#vm1", {{ opacity: 1 }}, {{ opacity: 0, duration: .3, ease: "power1.inOut" }}, C.ideas - .08);
// 2 · la idea y lo que cuesta
tl.set("#fb", {{ opacity: 1 }}, C.ideas - .1); tl.set("#fb", {{ opacity: 0 }}, C.logo); ON("s2", C.ideas, C.lanzar + .1);
WD("a1", {Q(0, 1)}); BG("a2", {q(2)}, .04); ft("#ide", {{ opacity: 0, scale: .3, y: 300 }}, {{ opacity: 1, scale: 1, y: 0, duration: .6, ease: "expo.out" }}, {q(0)} + .14); OUT("a1 a2", {q(3)} - .12); tl.to("#ide", {{ opacity: 0, scale: .5, y: -200, filter: "blur(14px)", duration: .22, ease: "power2.in" }}, {q(3)} - .12);
WD("a3", {Q(3, 4, 5)}); BG("a4", {q(6)}, .026); $("#a4 .i").forEach((e, k) => tl.to(e, {{ y: 26 + [30, 8, 44, 16, 52, 22, 60, 12, 38][k], rotation: [7, -5, 9, -8, 6, -10, 8, -6, 11][k], duration: .3, ease: "power2.in" }}, {q(6)} + .46 + k * .008)); $("#a4 .i").forEach((e, k) => tl.to(e, {{ y: 900, opacity: 0, duration: .26, ease: "power2.in" }}, {q(7)} - .16 + k * .006)); OUT("a3", {q(7)} - .16);
["fi1", "fi2", "fi3", "fi4"].forEach((i, k) => {{ const t = {q(7)} - .08 + k * .05, s = k % 2 ? 1 : -1; ft("#" + i, {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, t); ft("#" + i, {{ x: s > 0 ? -1900 : 500 }}, {{ x: s > 0 ? -520 : -1000, duration: C.lanzar - t + .05, ease: "power2.out" }}, t); tl.to("#" + i, {{ scale: .86, opacity: 0, filter: "blur(12px)", duration: .2, ease: "power2.in" }}, C.lanzar - .22); for (let j = 0; j < 8; j++) SP(i + "_" + j, t, C.lanzar); }});
WD("a5", {Q(7)}); BG("a6", {q(8)}, .03); OUT("a5 a6", C.lanzar - .16);
// 3 · tarjetas sueltas → anillo
const G = {json.dumps(G)}; ON("s3", C.lanzar - .1, C.logo); G.forEach(g => {{ const e = "#" + g.i, t = C.lanzar - .08 + g.d; ft(e, {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, t); ft(e, {{ x: g.fx * 2.1, y: g.fy * 1.9, rotation: g.fr * 3, scale: g.z * 1.5 }}, {{ x: g.fx, y: g.fy, rotation: g.fr, scale: g.z, duration: .9, ease: "expo.out" }}, t); ft(e, {{ x: g.fx, y: g.fy }}, {{ x: g.fx * .97, y: g.fy - 26, duration: C.anillo - t - .92, ease: "none" }}, t + .9); ft(e, {{ x: g.fx * .97, y: g.fy - 26, rotation: g.fr, scale: g.z }}, {{ x: g.x, y: g.y, rotation: g.r, scale: 1, duration: .62, ease: "power3.inOut" }}, C.anillo + g.d * .5); }});
WD("b1", {Q(9, 10, 11)}); BG("b2", {q(12)}, .03); OUT("b1 b2", {q(13)} - .14); WD("b3", {Q(13, 14)}); WD("b4", {Q(15, 16)}); OUT("b3 b4", {q(17)} - .1, .14); WD("b5", [{q(17)} - .02, {q(17)}], .3, "#5d6676");
const ST = {[q(17), q(19), q(21), q(23)]}, RO = [26, 54, 80, 106]; ft("#an1", {{ rotation: 0 }}, {{ rotation: RO[0], duration: ST[0] - C.anillo, ease: "power2.inOut" }}, C.anillo); ft("#an2", {{ rotation: 0 }}, {{ rotation: -RO[0] * .7, duration: ST[0] - C.anillo, ease: "power2.inOut" }}, C.anillo);
ST.forEach((t, k) => {{ const z = k < 3 ? ST[k + 1] : C.simple - .02, r0 = RO[k], r1 = k < 3 ? RO[k + 1] : 128; ft("#an1", {{ rotation: r0 }}, {{ rotation: r1, duration: z - t, ease: "power3.out" }}, t); ft("#an2", {{ rotation: -r0 * .7 }}, {{ rotation: -r1 * .7, duration: z - t, ease: "power3.out" }}, t); }});
[["c1", {Q(17, 18)}], ["c2", {Q(19, 20)}], ["c3", {Q(21, 22)}], ["c4", {Q(23, 24)}]].forEach(([i, ts], k, a) => {{ WD(i, ts, .34); OUT(i, k < 3 ? a[k + 1][1][0] - .12 : C.simple - .14, .13); }}); OUT("b5", C.simple - .14, .14);
ft("#k3", {{ scale: 1, rotation: 0 }}, {{ scale: 1.05, rotation: 0, duration: C.simple - C.anillo - .5, ease: "none" }}, C.anillo + .3); ft("#k3", {{ scale: 1.05, rotation: 0, opacity: 1, filter: "blur(0px)" }}, {{ scale: 0, rotation: 110, opacity: 0, filter: "blur(10px)", duration: .42, ease: "power3.in" }}, C.simple - .2);
// 4 · ¿y si fuera simple?
ON("s4", C.simple - .1, C.logo); WD("d1", {Q(25, 26, 27)}); const s0 = {q(28)}; $("#d2 .i").forEach((e, k) => {{ ft(e, {{ opacity: 0, x: (3 - k) * 120, filter: "blur(16px)" }}, {{ opacity: 1, x: (k - 3) * 17, filter: "blur(0px)", duration: .6, ease: "expo.out" }}, s0); ft(e, {{ color: AZ }}, {{ color: NE, duration: .5, ease: "power1.in" }}, s0 + .1); }});
["gh0", "gh1"].forEach((i, k) => ft("#" + i, {{ opacity: 1, scaleX: 0, transformOrigin: k ? "100% 50%" : "0% 50%" }}, {{ opacity: .5, scaleX: 1, duration: .45, ease: "expo.out" }}, s0 - .02)); ["gv0", "gv1"].forEach((i, k) => ft("#" + i, {{ opacity: 1, scaleY: 0, transformOrigin: k ? "50% 100%" : "50% 0%" }}, {{ opacity: .5, scaleY: 1, duration: .45, ease: "expo.out" }}, s0 + .04));
ft("#caja", {{ opacity: 0, scale: 1.12 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "power3.out" }}, s0 + .22); CUR("cu1", s0 + .16, 1120, 1560, 1000, 1128, .42); TAP("cu1", n26 = {n(26)});
const jn = {n(26)} + .12; ft("#k4", {{ scale: 1, rotation: 0 }}, {{ scale: .05, rotation: -8, duration: C.logo - jn, ease: "power4.in", transformOrigin: "540px 980px" }}, jn); OUT("d1", jn, .3); ft("#cu1", {{ opacity: 1 }}, {{ opacity: 0, duration: .12 }}, jn + .1);
// 5 · marca
ON("s5", C.logo, C.web + .3); ft("#mk5", {{ opacity: 1, scale: 2.6, filter: "blur(22px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: .5, ease: "expo.out" }}, C.logo); ft("#mk5", {{ scale: 1 }}, {{ scale: 1.05, duration: 1.1, ease: "none" }}, C.logo + .52); [0, 1, 2].forEach(k => ANI("ar" + k, C.logo + .04 + k * .13, .5, 2.9 + k * .3, .95)); WD("e1", {Q(29)}, .4, null); BG("e2", {q(30)}, .045, null); OUT("e1 e2", C.web - .2, .16);
ft("#mk5", {{ scale: 1.05, opacity: 1 }}, {{ scale: .2, opacity: 0, duration: .24, ease: "power3.in" }}, C.web - .24);
// 6 · web → monitor → formulario
ON("s6", C.web - .22, C.form + .04); ft("#s6", {{ clipPath: "circle(0px at 540px 745px)" }}, {{ clipPath: "circle(1500px at 540px 745px)", duration: .42, ease: "power2.inOut" }}, C.web - .2); WD("f1", {Q(32)}.map(x => Math.max(x, C.web + .3)), .4, null); WD("f2", {Q(33, 34)}, .4, null);
OUT("f1 f2", C.form - .36, .16); ft("#k6", {{ scale: 1, x: 0, y: 0, transformOrigin: "224px 1165px", filter: "blur(0px)" }}, {{ scale: 46, x: 316, y: -205, filter: "blur(2px)", duration: .4, ease: "power3.in" }}, C.form - .38);
ft("#s6b", {{ opacity: 0 }}, {{ opacity: 1, duration: .13, ease: "power1.in" }}, C.form - .14); tl.set("#s6b", {{ opacity: 0 }}, C.demos + .5); ft("#fo", {{ opacity: 0 }}, {{ opacity: 1, duration: .05 }}, C.form - .01); ft("#fo", {{ y: 900, scale: .8, rotation: 4 }}, {{ y: 0, scale: 1, rotation: 0, duration: .55, ease: "expo.out" }}, C.form); const ms = $("#msg i"), m0 = C.form + .30, m1 = C.clic - .52; ms.forEach((e, k) => {{ const x = m0 + (m1 - m0) * k / (ms.length - 1); tl.set(e, {{ opacity: 1 }}, x); tl.set("#car", {{ x: () => e.offsetLeft + e.offsetWidth, y: () => e.offsetTop }}, x); }});
ft("#mk6", {{ opacity: 0, y: 120, scale: .6 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.5)" }}, C.form + .18); PO("po9", C.form + 1.2, C.demos + .2); PO("po10", C.form + 1.62, C.demos + .2); CUR("cu2", C.clic - .62, 1180, 1750, 806, 1262, .5); TAP("cu2", C.clic); ft("#env", {{ scale: 1 }}, {{ scale: .92, duration: .08, ease: "power2.in" }}, C.clic - .07); ft("#env", {{ scale: .92 }}, {{ scale: 1, duration: .25, ease: "back.out(2)" }}, C.clic + .02); [0, 1, 2].forEach(k => ANI("on" + k, C.clic + k * .09, .3, 3.4 + k * .5, .6)); ft("#k6b", {{ scale: 1, transformOrigin: "723px 1238px" }}, {{ scale: 1.22, duration: .5, ease: "power2.in" }}, C.clic + .06);
// 7 · demos en el móvil
ON("s7", C.demos - .2, C.rodillo + .26); ft("#s7", {{ clipPath: "circle(0px at 723px 1238px)" }}, {{ clipPath: "circle(1700px at 723px 1238px)", duration: .46, ease: "power2.inOut" }}, C.demos - .18); WD("h0", {Q(35)}); WD("h1", {Q(36, 37)}); OUT("h1", {q(38)} - .1, .13); WD("h2", {Q(38, 39)}); OUT("h2", {q(40)} - .1, .13); WD("h3", {Q(40, 41, 42)});
ft("#de1", {{ x: -260, y: 0, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: .4, ease: "expo.out" }}, C.demos + .5); ft("#de1", {{ opacity: 1, x: 0 }}, {{ opacity: 0, x: -160, duration: .16, ease: "power2.in" }}, C.demos + 1.82); ft("#de2", {{ x: -260, y: 0, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: .4, ease: "expo.out" }}, C.demos + 2.5);
// 8 · rodillo
ft("#s7", {{ y: 0 }}, {{ y: -1920, duration: .46, ease: "power3.inOut" }}, C.rodillo - .2); ON("s8", C.rodillo - .24, C.bolsa); ft("#s8", {{ y: 1918 }}, {{ y: 0, duration: .46, ease: "power3.inOut" }}, C.rodillo - .2); WD("j0", {Q(43, 44)});
const PA = {PASO}, ROLL = (a, z, t, d) => {{ ft("#col", {{ y: -a * PA }}, {{ y: -z * PA, duration: d, ease: z > 4 ? "power3.inOut" : "power3.out" }}, t); ft("#col", {{ filter: "blur(9px)" }}, {{ filter: "blur(0px)", duration: d * .5, ease: "power2.in" }}, t + d * .45); }}; ROLL(0, 4, {n(50)}, {n(52)} - {n(50)}); ROLL(4, 7, {n(55)} - .62, .62); ROLL(7, 10, {n(58)} - .62, .62);
[[4, {n(52)}], [7, {n(55)}], [10, {n(58)}]].forEach(([k, t]) => {{ tl.set("#ro" + k, {{ opacity: 0 }}, t + .02); if (k < 10) tl.set("#ro" + k, {{ opacity: 1 }}, t + 1.58); }});
BG("j1", {q(45)}, .04); OUT("j1", {n(55)} - .5, .2); BG("j2", {q(48)}, .035); OUT("j2", {n(58)} - .5, .2); BG("j3", {q(51)}, .025);
CUR("cu3", {n(58)} + .1, 1160, 1500, 640, 960, .42); TAP("cu3", {n(59)}); ft("#cu3", {{ opacity: 1 }}, {{ opacity: 0, duration: .1 }}, {n(59)} + .2); OUT("j0 j3", C.bolsa - .26, .2); ft("#ven", {{ scale: 1, transformOrigin: "540px 860px" }}, {{ scale: 7, duration: .36, ease: "power3.in" }}, C.bolsa - .36);
// 9 · la bolsa y el código
ON("s9", C.bolsa, C.movil); ft("#k9", {{ scale: 1.7, rotation: -9, x: 60, y: 120, filter: "blur(16px)" }}, {{ scale: 1.045, rotation: 2.4, x: -8, y: 14, filter: "blur(0px)", duration: .8, ease: "expo.out" }}, C.bolsa); ft("#k9", {{ scale: 1.045, rotation: 2.4, x: -8, y: 14 }}, {{ scale: 1.03, rotation: -1.3, x: 8, y: 4, duration: {n(64)} - C.bolsa - .8, ease: "sine.inOut" }}, C.bolsa + .8); ft("#k9", {{ scale: 1.03, rotation: -1.3, x: 8, y: 4 }}, {{ scale: 1, rotation: 0, x: 0, y: 0, duration: .8, ease: "power2.inOut" }}, {n(64)});
ft("#esq", {{ opacity: 0, scale: 1.45 }}, {{ opacity: 1, scale: 1.1, duration: .5, ease: "expo.out" }}, C.bolsa + .35); ft("#esq", {{ scale: 1.1 }}, {{ scale: 1.06, duration: .9, ease: "sine.inOut" }}, C.bolsa + .86); ft("#esq", {{ scale: 1.06 }}, {{ scale: 1, duration: .32, ease: "back.out(2.4)" }}, {n(65)}); ft("#enl", {{ opacity: 0, scale: .5, y: 60 }}, {{ opacity: 1, scale: 1, y: 0, duration: .4, ease: "back.out(1.6)" }}, {n(66)}); ft("#enl", {{ scale: 1 }}, {{ scale: .93, duration: .1, ease: "power2.in" }}, C.movil - .2); ft("#enl", {{ scale: .93 }}, {{ scale: 1, duration: .09, ease: "power2.out" }}, C.movil - .1);
ON("s9t", C.bolsa, C.movil + .4); WD("l1", {Q(52)}); BG("l2", {q(53)}, .03); OUT("l1 l2", {q(54)} - .12, .16); WD("l3", {Q(54, 55, 56, 57, 58)}); WD("l4", {Q(59, 60, 61)}); OUT("l3 l4", C.movil + .12, .2);
// 10 · el móvil y los servicios
ON("s10", C.movil, C.realidad + .5); [0, 1, 2, 3, 4, 5].forEach(k => {{ const t = {n(68.8)} + [0, .5, 1.5, 2, 3, 3.5][k] * B, s = k % 2 ? 1 : -1, e = "#se" + k; ft(e, {{ opacity: 0, x: s * 420, y: 60, rotation: s * 16, scale: .6 }}, {{ opacity: 1, x: 0, y: 0, rotation: s * 2.4, scale: 1, duration: .55, ease: "expo.out" }}, t); ft(e, {{ y: 0 }}, {{ y: -14 - k * 3, duration: C.imaginas + .1 - t - .56 + .5, ease: "none" }}, t + .56); SP("seo" + k, t, C.imaginas + .7); ft(e, {{ x: 0, opacity: 1 }}, {{ x: s * 640, opacity: 0, duration: .34, ease: "power3.in" }}, C.imaginas - .06 + k * .02); }});
ft("#k10", {{ scale: 1, filter: "blur(0px) brightness(1)" }}, {{ scale: 1.14, filter: "blur(20px) brightness(.6)", duration: .5, ease: "power2.inOut" }}, {q(62)} - .08); WD("m1", {Q(62, 63)}, .4, null); BG("m2", {q(64)}, .03, null); OUT("m1 m2", C.realidad - .14, .16);
// 11 · nosotros la hacemos realidad
ON("s11", C.realidad - .06, C.fin + .4); ft("#s11", {{ clipPath: "circle(0px at 540px 1130px)" }}, {{ clipPath: "circle(1500px at 540px 1130px)", duration: .42, ease: "power2.inOut" }}, C.realidad - .06); ft("#vgato", {{ scale: .3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .6, ease: "expo.out" }}, C.realidad + .02); ft("#pg", {{ opacity: 0, scale: .2 }}, {{ opacity: 1, scale: 1, duration: .6, ease: "back.out(1.5)" }}, C.realidad + .08); PO("po5", C.realidad + .2, C.fin); PO("po6", C.realidad + .3, C.fin); PO("po7", C.realidad + .4, C.fin); PO("po8", C.realidad + .5, C.fin);
WD("o1", {Q(65, 66, 67)}); BG("o2", {q(68)}, .03); OUT("o1 o2", C.fin - .2, .16); ft("#k11", {{ scale: 1, transformOrigin: "540px 1130px" }}, {{ scale: 2.6, duration: .42, ease: "power3.in" }}, C.fin - .26);
// 12 · cierre
ON("s12", C.fin - .02); ft("#s12", {{ clipPath: "circle(0px at 540px 1130px)" }}, {{ clipPath: "circle(1700px at 540px 1130px)", duration: .44, ease: "power2.out" }}, C.fin - .02); ft("#k12", {{ scale: 1.12 }}, {{ scale: 1, duration: FIN - C.fin, ease: "power1.out" }}, C.fin); ft("#mu1", {{ opacity: 0 }}, {{ opacity: 1, duration: 2.4, ease: "sine.inOut" }}, C.fin + .2); ft("#mu2", {{ opacity: 0 }}, {{ opacity: 1, duration: 2.6, ease: "sine.inOut" }}, C.fin + 2.7);
ft("#mk12", {{ opacity: 0, scale: 2.2, filter: "blur(20px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: .6, ease: "expo.out" }}, C.fin + .02); BG("p1", {q(69)}, .045, null); WD("p2", {Q(71, 72, 73)}, .42, null); WD("p3", {Q(74, 75)}, .42, null);
ft("#url", {{ opacity: 0, y: 70, scale: .86 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.5)" }}, {n(88)} + .12); ["#co1", "#co2"].forEach((s, k) => ft(s, {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: .45, ease: "expo.out" }}, {n(88)} + .36 + k * .12));
window.__timelines["main"] = tl;
</script></body></html>
"""
html = html.replace("n26 = ", "")
if __name__ == "__main__":
    (R / "index.html").write_text(html); print("TOTAL", TOTAL, json.dumps(C))
