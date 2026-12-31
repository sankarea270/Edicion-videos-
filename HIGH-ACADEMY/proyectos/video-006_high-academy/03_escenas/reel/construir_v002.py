"""Vídeo 6 de High Academy, v002 (31-12-2026): = v001 aprobada con el cierre de las tres modalidades que mandó el cliente. Genera index.html.
Uso (desde 03_escenas/reel): python3 construir_v002.py. La base (tomas, cámara, letras en la fachada, el cielo y el suelo, carpetas, transiciones y cierre oficial) sale de ../../montar_v001.py.
Aquí van los subtítulos (etiqueta azul marino que crece con cada palabra, palabra clave en amarillo) y los títulos de detrás de su cabeza: el tratamiento v010 aprobado en el vídeo 5.
Tiempos: 01_transcripcion/T?V6_alineado.json (alineado forzado). Datos: solo los de la voz y la imagen de cierre."""
import json, pathlib
from PIL import ImageFont
R = pathlib.Path(__file__).parent; P = R.parent.parent; J = json.loads((P / "edl.json").read_text()); TOTAL = J["total"] / 30; DES = {s["seg"]: s["desfase"] for s in J["segmentos"]}
AL = {k: json.loads((P / f"01_transcripcion/T{k}V6_alineado.json").read_text()) for k in (1, 2, 3, 4)}
ARREGLO = {(1, 0): .58, (2, 0): 2.04, (3, 0): .66}      # primeras palabras: el alineado se adelanta al silencio; se toma el arranque real de la voz
def t(k, i): return round((ARREGLO.get((k, i), AL[k][i]["start"]) * 30 + DES[k]) / 30, 3)      # segundo del vídeo en que empieza la palabra i de la toma k
F = {w: ImageFont.truetype(str(P / f"02_recursos/tipografias/Poppins-{w}.ttf"), 200) for w in (800, 900)}
def an(s, px, w=800, tr=-.01): return F[w].getlength(s) * px / 200 + tr * px * len(s)
OV = "data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow"
CSS, HTML, JS = [], [], []
# ------------------------------------------------------------ subtítulo: una etiqueta por línea; nace con la primera palabra y crece con cada una
PAD = 32
def fila(id_, k, lineas, fin, y=1290, px=74, z=20):
    """lineas = [[(texto, índice en la toma, clave?), …], …]; fin = fotograma en que se va; y = centro del bloque."""
    alto = round(px * 1.05 + 22); paso = alto + 10; y0 = y - (paso * len(lineas) - 10) / 2; h = ""; T0 = t(k, lineas[0][0][1])
    for n, L in enumerate(lineas):
        an_ = [an(x, px, 900 if c else 800) for x, _, c in L]; es = an(" ", px) + .5; W = sum(an_) + es * (len(L) - 1); assert W + 2 * PAD <= 1000, (id_, W); x = (1080 - W) / 2; tl_ = []; h += f'<div class="ln" style="left:{x - PAD:.1f}px;top:{y0 + n * paso:.1f}px;width:{W + 2 * PAD:.1f}px;height:{alto}px"><i class="et" id="{id_}e{n}"></i>'; xx = PAD
        for m, ((tx, i, c), a) in enumerate(zip(L, an_)):
            h += f'<span class="w{" cl" if c else ""}" id="{id_}w{n}{m}" style="left:{xx:.1f}px">{tx}</span>'; xx += a; tl_.append((t(k, i), xx + PAD)); xx += es
        h += "</div>"; q = f"#{id_}e{n}"; JS.append(f'tl.fromTo("{q}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, ease: "power2.out", immediateRender: false }}, {tl_[0][0]});  tl.set("{q}", {{ width: {tl_[0][1]:.1f} }}, {tl_[0][0]});')
        ini = [tl_[0][0]] + [max(a - .12, tl_[0][0] + .05 * (m + 1)) for m, (a, _) in enumerate(tl_[1:])]
        for m in range(1, len(tl_)): d = min(.15, (ini[m + 1] if m + 1 < len(ini) else 99) - ini[m] - .001); JS.append(f'tl.fromTo("{q}", {{ width: {tl_[m - 1][1]:.1f} }}, {{ width: {tl_[m][1]:.1f}, duration: {d:.3f}, ease: "power2.out", immediateRender: false }}, {ini[m]:.3f});')
        for m, (a, _) in enumerate(tl_): JS.append(f'tl.fromTo("#{id_}w{n}{m}", {{ opacity: 0, y: 26, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.24, ease: "power3.out", immediateRender: false }}, {a});')
    HTML.append((z, f'<div class="fila" id="{id_}" style="z-index:{z}" {OV}>{h}</div>')); f = fin / 30; JS.append(f'tl.to("#{id_}", {{ opacity: 0, y: -14, duration: 0.14, ease: "power2.in" }}, {f - .14:.3f});  tl.set("#{id_}", {{ visibility: "hidden" }}, {f:.3f});')
# ------------------------------------------------------------ título de detrás de la cabeza
SP = ' style="width:.34em"'      # el espacio, a su ancho (las letras van muy juntas)
def titulo(id_, tx, y, px, t0, fin, color="bl", z=3, st=.022, ancho=968, sal=.22):
    px = min(px, int(ancho / (an(tx, 1000, 900, -.045) / 1000))); L = "".join(f'<span class="c"{SP}>&nbsp;</span>' if c == " " else f'<span class="c">{c}</span>' for c in tx)
    HTML.append((z, f'<div class="tit {color}" id="{id_}" style="top:{y}px;font-size:{px}px;z-index:{z}" {OV}>{L}</div>'))
    JS.append(f'tl.fromTo("#{id_} .c", {{ opacity: 0, y: {round(px * .34)}, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "power3.out", stagger: {st}, immediateRender: false }}, {t0 - .05:.3f});')
    JS.append(f'tl.to("#{id_}", {{ y: -46, opacity: 0, filter: "blur(14px)", duration: {sal}, ease: "sine.in" }}, {fin / 30 - sal:.3f});')
    JS.append(f'tl.set("#{id_}", {{ visibility: "hidden" }}, {fin / 30:.3f});')
def ficha(id_, tx, y, ini, fin):      # la modalidad queda de encabezado mientras se dice para quién es
    HTML.append((22, f'<div class="ficha" id="{id_}" style="top:{y}px;z-index:22" {OV}><span>{tx}</span></div>'))
    JS.append(f'tl.fromTo("#{id_} span", {{ opacity: 0, clipPath: "inset(0% 50% 0% 50% round 22px)" }}, {{ opacity: 1, clipPath: "inset(0% 0% 0% 0% round 22px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {ini / 30:.3f});  tl.to("#{id_}", {{ opacity: 0, y: -18, duration: 0.16, ease: "power2.in" }}, {fin / 30 - .16:.3f});  tl.set("#{id_}", {{ visibility: "hidden" }}, {fin / 30:.3f});')
vid = lambda id_, src, a, b, tr, z: f'<video id="{id_}" class="clip full" data-start="{a / 30:.4f}" data-duration="{(b - a) / 30:.4f}" data-media-start="0" src="assets/video/{src}" muted playsinline data-track-index="{tr}" style="z-index:{z}" {"data-layout-allow-occlusion" if z > 1 else ""}></video>'
SIL = [(196, 272), (312, 344), (745, 789), (862, 905), (942, 1076)]

# ============ 1 · fachada
fila("a1", 1, [[("¿Quieres", 0, 0), ("ser", 1, 0)], [("el", 2, 0), ("próximo", 3, 1)]], 48)
fila("a2", 1, [[("de", 5, 0), ("la", 6, 0)]], 64)
fila("a3", 1, [[("Entonces,", 8, 0), ("únete", 9, 1)]], 94)
fila("a4", 1, [[("a", 10, 0), ("la", 11, 0), ("academia", 12, 1)]], 122)
fila("a5", 1, [[("del", 15, 0), ("Cusco", 16, 1)]], 172, 1560)      # abajo: la cámara sube y su cara baja hasta la altura habitual
# ============ 2 · plaza
fila("b1", 2, [[("Para", 0, 0), ("este", 1, 0)]], 206)
titulo("t-ver", "VERANO", 250, 250, t(2, 2), 266, "bl")
fila("b2", 2, [[("tenemos", 3, 0)], [("tres", 4, 1), ("modalidades", 5, 1)]], 268)
fila("b3", 2, [[("para", 7, 0), ("los", 8, 0), ("chicos", 9, 1), ("que", 10, 0)]], 314, 1240)
ficha("f1", "Ordinario", 130, 314, 343)
titulo("t-ya", "YA TERMINARON", 248, 118, t(2, 11), 344, "bl", sal=.11)
titulo("t-co", "EL COLE", 362, 236, 321 / 30, 344, "or", sal=.11)
fila("b4", 2, [[("para", 17, 0), ("los", 18, 0), ("chicos", 19, 1), ("de", 20, 0)]], 400, 1240)
ficha("f2", "Primera Opción", 170, 400, 444)
fila("b5", 2, [[("de", 24, 0), ("secundaria", 25, 1)]], 444, 1560)
fila("b6", 2, [[("para", 29, 0), ("los", 30, 0), ("chicos", 31, 1), ("de", 32, 0)]], 517, 1130)
ficha("f3", "Reforzamiento Escolar", 170, 516, 577)
fila("b7", 2, [[("de", 37, 0), ("secundaria", 38, 1)]], 584, 1130)
# ============ 3 · banco, dron y carpetas
fila("c1", 3, [[("Recuerda", 0, 1)], [("que", 1, 0), ("somos", 2, 0), ("la", 3, 0)]], 640)
HTML.append((2, '<div id="cielo-dron"></div>')); JS.append(f'tl.fromTo("#cielo-dron", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "sine.out", immediateRender: false }}, {632 / 30:.3f});  tl.to("#cielo-dron", {{ opacity: 0, duration: 0.22, ease: "sine.in" }}, {668 / 30 - .22:.3f});')      # sombra de arriba: solo en la toma del dron, para que la palabra se lea sobre las tejas
titulo("t-un", "ÚNICA", 300, 330, t(3, 4) + .02, 668, "bl")
fila("c2", 3, [[("academia", 5, 1), ("que", 6, 0)], [("trabajamos", 7, 0), ("con", 8, 0)]], 677, 1420)
fila("c3", 3, [[("alumnos", 10, 1), ("por", 11, 0), ("salón", 12, 1)]], 732, 767)
fila("c4", 3, [[("para", 13, 0)]], 754)
titulo("t-or", "ORDINARIO", 150, 200, t(3, 14), 788, "bl")
fila("c5", 3, [[("y", 15, 0)]], 778)
titulo("t-pr", "PRIMERA OPCIÓN", 330, 150, t(3, 16), 788, "or")
fila("c6", 3, [[("y", 18, 0), ("solo", 19, 1), ("con", 20, 0)]], 830, 767)
fila("c7", 3, [[("alumnos", 22, 1)]], 848, 767)
fila("c8", 3, [[("para", 23, 0)]], 872)
titulo("t-re", "REFORZAMIENTO", 170, 160, t(3, 24), 904, "bl")
titulo("t-es", "ESCOLAR", 300, 230, t(3, 25), 904, "or", st=.014)
# ============ 4 · reserva
fila("d1", 4, [[("Reserva", 0, 1), ("tu", 1, 0)]], 957)
titulo("t-va", "VACANTE", 150, 240, t(4, 2), 976, "or")
fila("d2", 4, [[("y", 3, 0), ("ya", 4, 0), ("sabes,", 5, 0)]], 984)
fila("d3", 4, [[("High", 6, 1), ("Academy:", 7, 1)]], 1006)
fila("d4", 4, [[("no", 8, 0)]], 1025)
titulo("t-no", "ÚNICOS,", 200, 240, t(4, 9), 1040, "bl")
HTML.append((3, f'<div class="tacha" id="tacha" {OV}></div>')); JS.append(f'tl.fromTo("#tacha", {{ opacity: 1, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, duration: 0.26, ease: "power3.inOut", immediateRender: false }}, {1024 / 30:.3f});  tl.to("#tacha", {{ y: -46, opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "sine.in" }}, {1040 / 30 - .22:.3f});  tl.set("#tacha", {{ visibility: "hidden" }}, {1040 / 30:.3f});')      # «no únicos»: un trazo dorado la tacha
fila("d5", 4, [[("pero", 10, 0), ("sí", 11, 1)]], 1052)
titulo("t-ex", "EXCLUSIVOS", 190, 260, t(4, 12), 1075, "or", st=.018)
HTML.append((3, f'<div id="logo" {OV}><img src="assets/img/logo-high-academy_disco-blanco.png" alt="High Academy"></div>'))
tl_ = t(4, 6); JS.append(f'tl.fromTo("#logo", {{ opacity: 0, scale: 0.35, rotation: -70, y: 160 }}, {{ opacity: 1, scale: 1, rotation: 0, y: 0, duration: 0.55, ease: "back.out(1.35)", immediateRender: false }}, {tl_ - .06:.3f});  tl.to("#logo", {{ opacity: 0, scale: 0.8, y: -60, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {1013 / 30 - .2:.3f});  tl.set("#logo", {{ visibility: "hidden" }}, {1013 / 30:.3f});')
nl = "\n    "
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>High Academy — Tres modalidades (vídeo 6, v002)</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-display: block; }}
  @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-900-normal.woff2") format("woff2"); font-weight: 900; font-display: block; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #12284c; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Poppins", sans-serif; background: #12284c; }}
  .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
  .fila {{ position: absolute; inset: 0; pointer-events: none; }} .ln {{ position: absolute; }}
  .et {{ position: absolute; left: 0; top: 0; height: 100%; width: 100%; border-radius: 22px; background: rgba(12,26,54,.86); box-shadow: 0 14px 36px rgba(6,14,34,.26); opacity: 0; }}
  .w {{ position: absolute; top: 3px; color: #fff; font-weight: 800; font-size: 74px; line-height: 1.12; letter-spacing: -0.01em; white-space: nowrap; opacity: 0; text-shadow: 0 2px 10px rgba(4,10,24,.45); }}
  .cl {{ color: #F9D14E; font-weight: 900; }}
  .tit {{ position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: 1; letter-spacing: -0.045em; white-space: nowrap; }} .c {{ display: inline-block; opacity: 0; }}
  .bl {{ color: #fff; text-shadow: 0 3px 0 rgba(4,10,24,.35), 0 0 34px rgba(4,10,24,.35), 0 16px 44px rgba(4,10,24,.55); }} .or {{ color: #f6c445; text-shadow: 0 3px 0 rgba(4,10,24,.45), 0 0 34px rgba(4,10,24,.40), 0 16px 44px rgba(4,10,24,.60); }}
  .ficha {{ position: absolute; left: 0; width: 1080px; text-align: center; }} .ficha span {{ display: inline-block; padding: 12px 34px 16px; border-radius: 22px; background: #F9D14E; color: #12284c; font-weight: 800; font-size: 58px; line-height: 1.1; letter-spacing: -0.02em; box-shadow: 0 14px 32px rgba(0,0,0,.24); opacity: 0; }}
  #cielo-dron {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1000px; opacity: 0; z-index: 2; background: linear-gradient(180deg, rgba(8,18,42,.66) 0%, rgba(8,18,42,.60) 58%, rgba(8,18,42,0) 100%); }}
  .tacha {{ position: absolute; left: 96px; top: 322px; width: 868px; height: 20px; border-radius: 10px; background: #f6c445; transform: rotate(-2.4deg); transform-origin: 0% 50%; opacity: 0; z-index: 3; box-shadow: 0 6px 18px rgba(4,10,24,.45); }}
  #logo {{ position: absolute; left: 320px; top: 30px; width: 440px; height: 440px; opacity: 0; z-index: 3; filter: drop-shadow(0 18px 40px rgba(4,10,24,.45)); }} #logo img {{ width: 100%; height: 100%; object-fit: contain; }}
</style></head><body>
  <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
    {vid("base", "base_v002.mp4", 0, J["total"], 0, 1)}
    {nl.join(vid(f"sil{a}", f"sil_{a:04d}.webm", a, b, 1, 5) for a, b in SIL)}
    <audio id="mezcla" src="assets/audio/mezcla_v001.wav" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-volume="1"></audio>
    {nl.join(h for _, h in HTML)}
  </div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }});
  {(chr(10) + "  ").join(JS)}
  window.__timelines["main"] = tl;
</script></body></html>
""")
print("ok", len(HTML), "piezas", round(TOTAL, 2), "s")
