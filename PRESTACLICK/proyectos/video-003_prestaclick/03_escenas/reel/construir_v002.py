"""Genera las composiciones HyperFrames del vídeo 3 de Prestaclick: «Cusco, si se acerca la fecha de pago de tu crédito…», v002.
v002 (correcciones del cliente sobre la v001): «Seg 0:12 – cambiar el ícono de audífonos por una consola; cambiar la música de
fondo por la subida; subir más y mejorar el volumen de la voz.» Los audífonos de la cinta transportadora pasan a ser el mando de
consola del vídeo 2 v003 (mismo formato de ilustración con volumen); mientras la cinta corre, sus botones se encienden en
secuencia, los sticks se mueven y la barra de luz late. Audio en mezcla_v002.py.

Estilo de marca igual que los vídeos 1 y 2 (Rubik, paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4, titulares arriba con frase
pequeña + palabra grande, caja lima del logo, baldosas 3D, lo secundario a la altura del ombligo con velo azul noche,
imagen de cierre del cliente). Pedido del usuario: mismo estilo de marca con efectos DIFERENTES → animaciones nuevas en este vídeo:
cinta lima que se despliega (Cusco), calendario 3D que pasa hojas, barra de dinero que se queda a medias y tiembla,
marcador lima que subraya, logo revelado con máscara, líneas de velocidad, cifra tipo odómetro con monedas que estallan,
cinta transportadora de artículos, sello de garantía con golpe de cámara, destellos de estrella, etiqueta «se vende» tachada
que cae, anillo de pago que se completa, escena clara con lupa que escanea (tasación), burbuja de chat con puntos de escritura.
Transiciones distintas al vídeo 2: barrido lateral con desenfoque de movimiento y apertura circular.
Voz en off (T5, mano y plaza): solo su audio, con la escena gráfica clara encima.
Datos: solo lo que dice la voz (Cusco, hasta dos mil soles) y el contacto de la imagen de cierre (917 661 758).
Caras: y≈450–760 en las tomas; titulares en y 130–440 y lo demás desde y≈1080.
"""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

NAVY, BLUE, LIME, LAV, CREMA = "#021242", "#002BE8", "#DEF989", "#CAD2F8", "#F8F7F4"

FONTS = '\n    @font-face { font-family: "Rubik"; src: url("assets/fonts/Rubik-variable.ttf") format("truetype"); font-weight: 300 900; font-style: normal; font-display: block; }'

BASE = f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; background: {NAVY}; font-family: "Rubik", sans-serif; }}
    .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .cam video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    /* sombra superior azul noche para leer los titulares sobre el cielo (no llega a la cara) */
    .sombra {{ position: absolute; left: 0; top: 0; width: 1080px; height: 640px; pointer-events: none;
      background: linear-gradient(180deg, rgba(2,18,66,.62) 0%, rgba(2,18,66,.42) 45%, rgba(2,18,66,0) 100%); }}
    /* Ref 01: frase pequeña + palabra grande, centradas arriba */
    .tt {{ position: absolute; left: 60px; width: 960px; text-align: center; color: #fff; z-index: 8; }}
    .tt .sm {{ display: block; font-weight: 500; font-size: 54px; line-height: 1.1; letter-spacing: -0.01em; opacity: 0; margin-bottom: 4px;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}
    .tt .bg {{ display: block; font-weight: 800; line-height: .98; letter-spacing: -0.035em; white-space: nowrap;
      text-shadow: 0 6px 30px rgba(2,18,66,.6), 0 2px 6px rgba(2,18,66,.5); }}
    .tt .c {{ display: inline-block; opacity: 0; }}
    .tt.navy {{ color: {NAVY}; }} .tt.navy .sm, .tt.navy .bg {{ text-shadow: none; }}
    .tt.blue .bg {{ color: {BLUE}; text-shadow: none; }}
    /* caja lima del logo («click»): palabra clave */
    .chip {{ display: inline-block; position: relative; margin-top: 10px; padding: .04em .2em .08em; border-radius: .16em; transform: rotate(-2.5deg);
      background: {LIME}; color: {NAVY}; font-weight: 800; line-height: 1; letter-spacing: -0.035em; white-space: nowrap; opacity: 0;
      box-shadow: 0 14px 40px rgba(2,18,66,.35); }}
    .chip .c {{ display: inline-block; opacity: 0; }}
    /* Ref 02: baldosa «3D» azul con icono blanco */
    .tile {{ position: absolute; width: 200px; height: 200px; border-radius: 46px; opacity: 0; z-index: 7;
      background: linear-gradient(145deg, #3a63ff 0%, {BLUE} 55%, #0020b0 100%);
      box-shadow: inset 0 6px 0 rgba(255,255,255,.28), inset 0 -10px 0 rgba(0,10,60,.25), 0 26px 50px rgba(2,18,66,.38); }}
    .tile svg {{ position: absolute; left: 30px; top: 30px; width: 140px; height: 140px; overflow: visible; }}
    .tile svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }}
    .tile svg .lima {{ stroke: {LIME}; }}
    .tile.lima {{ background: linear-gradient(145deg, #f0ffbe 0%, {LIME} 55%, #b9d968 100%); }}
    .tile.lima svg * {{ stroke: {NAVY}; }}
    /* cursor del isotipo con destellos */
    .cursor {{ position: absolute; width: 130px; height: 130px; opacity: 0; z-index: 12; overflow: visible; }}
    .cursor .flecha {{ fill: {NAVY}; stroke: #fff; stroke-width: 5; stroke-linejoin: round; }}
    .cursor .rayo {{ fill: none; stroke: {BLUE}; stroke-width: 9; stroke-linecap: round; }}
    .flash {{ position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0;
      background: radial-gradient(70% 55% at 50% 40%, rgba(255,255,255,.95), rgba(222,249,137,.45) 50%, rgba(248,247,244,0) 85%); }}
    /* velo azul noche suave a la altura del ombligo, solo mientras hay rótulo ahí */
    .sombrab {{ position: absolute; left: 0; top: 900px; width: 1080px; height: 620px; pointer-events: none; opacity: 0; z-index: 6;
      background: radial-gradient(60% 50% at 50% 50%, rgba(2,18,66,.42) 0%, rgba(2,18,66,.22) 55%, rgba(2,18,66,0) 100%); }}
    .crema {{ position: absolute; inset: 0; background: {CREMA}; overflow: hidden; }}
    .crema .marca {{ position: absolute; opacity: .55; }}"""

JS_HELPERS = """
      const SM = (tl, sel, t) => tl.fromTo(sel + " .sm", { opacity: 0, y: 12, filter: "blur(5px)" },
        { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, t);
      // Ref 01: las letras grandes saltan desde abajo, una a una
      const BG = (tl, sel, t, st = 0.025) => tl.fromTo(sel + " .bg .c", { opacity: 0, y: 36, scale: 1.1, filter: "blur(6px)" },
        { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.38, ease: "back.out(1.2)", stagger: st, immediateRender: false }, t);
      // caja lima: se abre de izquierda a derecha y luego entran las letras
      const CHIP = (tl, sel, t, st = 0.025) => {
        tl.fromTo(sel + " .chip", { opacity: 0, scaleX: 0, rotate: -5, transformOrigin: "0% 50%" },
          { opacity: 1, scaleX: 1, rotate: -2.5, duration: 0.32, ease: "expo.out", immediateRender: false }, t);
        tl.fromTo(sel + " .chip .c", { opacity: 0, y: 18, filter: "blur(4px)" },
          { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.28, ease: "power3.out", stagger: st, immediateRender: false }, t + 0.1);
        tl.fromTo(sel + " .chip", { scale: 1 }, { scale: 1.03, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, t + 0.32); };
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, y: -18, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }, t);
      // baldosa: entra girando con rebote; el icono se dibuja
      const TILE = (tl, sel, t, rot = -14) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.6, rotate: rot * 0.5, y: 24 }, { opacity: 1, scale: 1, rotate: rot / 4, y: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 600, strokeDashoffset: 600 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: 0.05, immediateRender: false }, t + 0.12);
        tl.to(sel, { y: -8, duration: 1.4, ease: "sine.inOut" }, t + 0.5); };
      const TOUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.8, filter: "blur(5px)", duration: 0.24, ease: "power2.in" }, t);
      // cursor que llega y hace clic (destellos del isotipo)
      const CLICK = (tl, sel, t, dx = 160, dy = 140) => {
        tl.fromTo(sel, { opacity: 0, x: dx, y: dy }, { opacity: 1, x: 0, y: 0, duration: 0.38, ease: "power3.out", immediateRender: false }, t - 0.38);
        tl.to(sel + " .flecha", { scale: 0.82, transformOrigin: "20% 20%", duration: 0.08, ease: "power2.in", yoyo: true, repeat: 1 }, t);
        tl.fromTo(sel + " .rayo", { opacity: 0, scale: 0.6, transformOrigin: "0% 100%" }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(1.8)", stagger: 0.04, immediateRender: false }, t + 0.04); };
      const SBIN = (tl, sel, t) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, t);
      const SBOUT = (tl, sel, t) => tl.to(sel, { opacity: 0, duration: 0.25, ease: "power2.in" }, t);
      // corte: zoom que se asienta con desenfoque y destello
      const ENTER = (tl, cams, flash, o, s0) => {
        tl.fromTo(cams, { scale: s0 + 0.06, filter: "blur(7px)", transformOrigin: o }, { scale: s0, filter: "blur(0px)", duration: 0.36, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.45 }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0); };"""


def comp(cid, dur, css, body, js):
    (C / f"{cid}.html").write_text(f"""<template>
  <style>{FONTS}{BASE}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});{JS_HELPERS}
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
""")


def vid(id_, src, dur):
    return (f'<video id="{id_}" class="clip" data-start="0" data-duration="{dur}" src="{src}" '
            f'data-hf-media-start-basis="local" muted playsinline></video>')


def letras(s):
    return "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c">&nbsp;</span>' for c in s)


def tt(id_, sm, bg, top, size=150, chip=None, chsize=None, cls="", z=8):
    """Titular de la ref 01: frase pequeña (sm) + palabra grande (bg) + palabra clave en caja lima (chip)."""
    sm_h = f'<div class="sm">{sm}</div>' if sm else ""
    bg_h = f'<div class="bg" style="font-size:{size}px">{letras(bg)}</div>' if bg else ""
    ch_h = f'<div class="chip" style="font-size:{chsize or size}px">{letras(chip)}</div>' if chip else ""
    return (f'<div class="tt {cls}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>'
            f'{sm_h}{bg_h}{ch_h}</div>')


def tile(id_, icon, x, y, size=200, cls=""):
    s = f"left:{x}px;top:{y}px" + (f";width:{size}px;height:{size}px;border-radius:{size * .23:.0f}px" if size != 200 else "")
    sv = "" if size == 200 else f' style="left:{size * .15:.0f}px;top:{size * .15:.0f}px;width:{size * .7:.0f}px;height:{size * .7:.0f}px"'
    return f'<div class="tile {cls}" id="{id_}" style="{s}" data-layout-allow-overlap><svg viewBox="0 0 100 100"{sv}>{icon}</svg></div>'


def cursor(id_, x, y):
    return (f'<svg class="cursor" id="{id_}" viewBox="0 0 100 100" style="left:{x}px;top:{y}px" data-layout-allow-overlap>'
            '<path class="rayo" d="M30 14 L30 2"/><path class="rayo" d="M44 22 L54 12"/><path class="rayo" d="M50 36 L62 36"/>'
            '<path class="flecha" d="M24 30 L80 58 L56 64 L70 92 L58 98 L44 70 L26 86 Z"/></svg>')


# Iconos de línea (viewBox 100): dibujados aquí, sin imágenes de stock
I_TIENDA = '<path d="M14 40 L20 18 L80 18 L86 40"/><path d="M14 40 C14 50 30 50 30 40 C30 50 46 50 46 40 C46 50 62 50 62 40 C62 50 86 50 86 40"/><path d="M20 50 L20 84 L80 84 L80 50"/><path class="lima" d="M40 84 L40 64 L60 64 L60 84"/>'
I_BILLETE = '<rect x="8" y="26" width="84" height="48" rx="8"/><circle class="lima" cx="50" cy="50" r="12"/><path d="M20 38 L20 38 M80 62 L80 62"/>'
I_REGALO = '<rect x="14" y="40" width="72" height="16" rx="4"/><path d="M20 56 L20 86 L80 86 L80 56"/><path class="lima" d="M50 40 L50 86"/><path class="lima" d="M50 40 C40 22 22 26 30 36 C34 40 50 40 50 40 C50 40 66 40 70 36 C78 26 60 22 50 40"/>'
I_CAJA = '<path d="M50 12 L86 30 L86 70 L50 88 L14 70 L14 30 Z"/><path d="M14 30 L50 48 L86 30"/><path d="M50 48 L50 88"/><path class="lima" d="M32 21 L68 39"/>'
I_BOLSA = '<path d="M18 34 L82 34 L76 88 L24 88 Z"/><path class="lima" d="M36 46 L36 28 C36 12 64 12 64 28 L64 46"/>'
I_SUBE = '<path d="M14 86 L86 86"/><rect x="20" y="60" width="14" height="22"/><rect x="43" y="46" width="14" height="36"/><rect x="66" y="30" width="14" height="52"/><path class="lima" d="M18 46 L46 24 L60 34 L86 12 M70 12 L86 12 L86 28"/>'
I_CELULAR = '<rect x="28" y="8" width="44" height="84" rx="10"/><path d="M42 18 L58 18"/><circle class="lima" cx="50" cy="78" r="5"/>'
I_LAPTOP = '<rect x="18" y="20" width="64" height="44" rx="6"/><path d="M8 78 L92 78 L84 66 L16 66 Z"/><path class="lima" d="M30 52 L44 38 L54 46 L70 32"/>'
I_AUDIFONOS = '<path d="M16 62 L16 52 C16 30 32 16 50 16 C68 16 84 30 84 52 L84 62"/><rect x="10" y="56" width="18" height="30" rx="7"/><rect x="72" y="56" width="18" height="30" rx="7"/><path class="lima" d="M40 46 L46 46 M54 46 L60 46"/>'
I_CAMARA = '<rect x="10" y="30" width="80" height="56" rx="10"/><path d="M34 30 L40 18 L60 18 L66 30"/><circle class="lima" cx="50" cy="58" r="15"/>'
I_CANDADO = '<rect x="18" y="44" width="64" height="46" rx="10"/><path d="M32 44 L32 30 C32 8 68 8 68 30 L68 44"/><path class="lima" d="M50 60 L50 74"/>'
I_ESCUDO = '<path d="M50 8 L84 20 L84 46 C84 68 68 84 50 92 C32 84 16 68 16 46 L16 20 Z"/><path class="lima" d="M34 50 L46 62 L68 38"/>'
I_COHETE = '<path d="M50 10 C66 22 70 44 64 66 L36 66 C30 44 34 22 50 10 Z"/><circle cx="50" cy="38" r="8"/><path d="M36 54 L22 70 L36 70 M64 54 L78 70 L64 70"/><path class="lima" d="M44 76 L42 90 M56 76 L58 90 M50 76 L50 94"/>'
I_CHAT = '<path d="M50 12 C72 12 88 26 88 46 C88 66 72 80 50 80 C44 80 38 79 33 77 L14 86 L20 70 C14 63 12 55 12 46 C12 26 28 12 50 12 Z"/><path class="lima" d="M36 38 C36 52 48 62 62 62 L66 54 L58 50 L54 54 C48 52 44 48 42 42 L46 38 L42 30 Z"/>'

E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}
FIN_VOZ = round(sum(D.values()), 4)
CIERRE = 3.5
TOTAL = round(FIN_VOZ + CIERRE, 4)
V = lambda n: "assets/video/" + next(f"seg{s['seg']:02d}_{s['toma']}.mp4" for s in E if s["seg"] == n)
r = lambda x: round(x, 3)

# ---------------------------------------------------------------- ref 03: cristal, botones 3D, teléfono, escena azul con cuadrícula
REF3 = f"""
    .gw {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; pointer-events: none; }}
    .glass {{ position: relative; display: flex; align-items: center; gap: 18px; padding: 0 44px 0 22px; height: 112px; border-radius: 56px; opacity: 0; z-index: 9;
      background: linear-gradient(135deg, rgba(255,255,255,.62), rgba(202,210,248,.34)); border: 2px solid rgba(255,255,255,.75);
      backdrop-filter: blur(16px); -webkit-backdrop-filter: blur(16px);
      box-shadow: 0 22px 50px rgba(2,18,66,.32), inset 0 2px 0 rgba(255,255,255,.8); color: {NAVY}; font-weight: 700; font-size: 54px; letter-spacing: -0.02em; white-space: nowrap; }}
    .glass .ic {{ width: 72px; height: 72px; border-radius: 50%; background: {BLUE}; display: flex; align-items: center; justify-content: center; flex: none; }}
    .glass .ic svg {{ width: 46px; height: 46px; overflow: visible; }}
    .glass .ic svg * {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .glass .ic svg .lima {{ stroke: {LIME}; }}
    /* botón 3D brillante de la ref 03 («Secure», «Connected») con los colores de marca */
    .b3 {{ position: absolute; width: 290px; height: 290px; border-radius: 74px; opacity: 0; z-index: 9;
      background: linear-gradient(160deg, #ffffff 0%, #f3f5ff 55%, {LAV} 100%);
      box-shadow: inset 0 -16px 0 rgba(2,18,66,.10), inset 0 10px 0 #fff, 0 34px 60px rgba(2,18,66,.38); overflow: hidden; }}
    .b3 svg {{ position: absolute; left: 85px; top: 42px; width: 120px; height: 120px; overflow: visible; }}
    .b3 svg * {{ fill: none; stroke: {BLUE}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    .b3 svg .lima {{ stroke: {NAVY}; }}
    .b3 .lb {{ position: absolute; left: 0; right: 0; bottom: 40px; text-align: center; color: {NAVY}; font-weight: 800; font-size: 38px; letter-spacing: -0.02em; }}
    .b3 .brillo {{ position: absolute; top: -40px; left: -160px; width: 90px; height: 400px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9), rgba(255,255,255,0)); }}
    .b3.lima {{ background: linear-gradient(160deg, #f6ffd6 0%, {LIME} 60%, #c3e070 100%); }}
    /* teléfono 3D (ref 03) con la marca en pantalla */
    .tel {{ position: absolute; width: 400px; height: 800px; border-radius: 66px; background: {NAVY}; padding: 14px; opacity: 0; z-index: 9;
      box-shadow: 0 40px 80px rgba(2,18,66,.5), inset 0 0 0 3px #2a3a78; }}
    .tel .pant {{ position: relative; width: 100%; height: 100%; border-radius: 54px; overflow: hidden;
      background: linear-gradient(170deg, {CREMA} 0%, #eef0fb 60%, {LAV} 100%); }}
    .tel .isla {{ position: absolute; left: 50%; top: 20px; width: 110px; height: 32px; margin-left: -55px; border-radius: 16px; background: {NAVY}; z-index: 2; }}
    .tel .pant img.logo {{ position: absolute; left: 36px; top: 250px; width: 300px; }}
    .tel .pant img.iso {{ position: absolute; left: 60px; top: 420px; width: 260px; opacity: .22; }}
    /* escena gráfica azul de la ref 03 */
    .azul {{ position: absolute; inset: 0; overflow: hidden; background: radial-gradient(90% 60% at 50% 30%, #1a46ff 0%, {BLUE} 35%, #0a1d8f 70%, {NAVY} 100%); }}
    .azul .piso {{ position: absolute; left: -540px; top: 1100px; width: 2160px; height: 1400px; transform: perspective(900px) rotateX(64deg); transform-origin: 50% 0%;
      background-image: linear-gradient(rgba(202,210,248,.28) 2px, transparent 2px), linear-gradient(90deg, rgba(202,210,248,.28) 2px, transparent 2px);
      background-size: 120px 120px; }}
    .azul .muro {{ position: absolute; inset: 0; background-image: linear-gradient(rgba(202,210,248,.08) 1px, transparent 1px), linear-gradient(90deg, rgba(202,210,248,.08) 1px, transparent 1px);
      background-size: 90px 90px; }}
    .azul .orbe {{ position: absolute; border-radius: 50%; filter: blur(60px); }}
    .pill {{ position: absolute; left: 120px; width: 780px; height: 140px; border-radius: 70px; opacity: 0; display: flex; align-items: center; gap: 26px; padding-left: 26px;
      background: linear-gradient(135deg, rgba(255,255,255,.26), rgba(255,255,255,.07)); border: 2px solid rgba(255,255,255,.45);
      box-shadow: 0 24px 50px rgba(2,8,40,.35), inset 0 2px 0 rgba(255,255,255,.35); color: #fff; font-weight: 700; font-size: 50px; letter-spacing: -0.02em; }}
    .pill .ic {{ width: 92px; height: 92px; border-radius: 50%; background: {LIME}; display: flex; align-items: center; justify-content: center; flex: none; }}
    .pill .ic svg {{ width: 56px; height: 56px; overflow: visible; }}
    .pill .ic svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .pill.top {{ background: {LIME}; color: {NAVY}; border-color: #f2ffc4; }}
    .pill.top .ic {{ background: {NAVY}; }} .pill.top .ic svg * {{ stroke: {LIME}; }}"""

JS_REF3 = """
      // ref 03: píldora de cristal que se infla con rebote suave
      const GLASS = (tl, sel, t) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.6, y: 26, filter: "blur(8px)" }, { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "back.out(1.5)", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.04, immediateRender: false }, t + 0.1); };
      // botón 3D: cae girando en 3D, se asienta y le pasa un brillo
      const B3 = (tl, sel, t) => {
        tl.fromTo(sel, { opacity: 0, y: 90, rotationX: 55, scale: 0.7, transformPerspective: 900 }, { opacity: 1, y: 0, rotationX: 0, scale: 1, duration: 0.55, ease: "back.out(1.4)", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 500, strokeDashoffset: 500 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: 0.05, immediateRender: false }, t + 0.12);
        tl.fromTo(sel + " .brillo", { x: 0 }, { x: 560, duration: 0.6, ease: "power2.inOut", immediateRender: false }, t + 0.3);
        tl.to(sel, { y: -10, duration: 1.2, ease: "sine.inOut" }, t + 0.55); };
      // píldora de la lista azul: entra deslizando desde la derecha
      const PILL = (tl, sel, t) => {
        tl.fromTo(sel, { opacity: 0, x: 160, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }, t);
        tl.fromTo(sel + " .ic", { scale: 0, rotate: -90 }, { scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.8)", immediateRender: false }, t + 0.08);
        tl.fromTo(sel + " svg *", { strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.04, immediateRender: false }, t + 0.15); };"""

I_PIN = '<path d="M50 92 C50 92 20 60 20 38 C20 20 34 8 50 8 C66 8 80 20 80 38 C80 60 50 92 50 92 Z"/><circle class="lima" cx="50" cy="38" r="11"/>'
I_RAYO = '<path d="M58 6 L22 56 L48 56 L40 94 L78 42 L52 42 Z"/>'
I_MEDALLA = '<circle cx="50" cy="40" r="26"/><path class="lima" d="M38 40 L47 49 L63 33"/><path d="M34 62 L26 92 L42 84 L50 96 L56 66 M66 62 L74 92 L58 84"/>'
I_CALEND = '<rect x="12" y="20" width="76" height="68" rx="10"/><path d="M12 40 L88 40 M32 10 L32 28 M68 10 L68 28"/><path d="M32 62 L44 72 L68 52"/>'
I_ALERTA = '<path d="M50 10 L92 86 L8 86 Z"/><path d="M50 38 L50 60 M50 72 L50 74"/>'

def glass(id_, icon, txt, x, y):
    """Píldora de cristal centrada en horizontal (x se ignora: siempre centrada)."""
    return (f'<div class="gw" style="top:{y}px" data-layout-allow-overlap><div class="glass" id="{id_}" data-layout-allow-overlap>'
            f'<div class="ic"><svg viewBox="0 0 100 100">{icon}</svg></div>{txt}</div></div>')

def b3(id_, icon, txt, x, y, cls=""):
    return (f'<div class="b3 {cls}" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap><svg viewBox="0 0 100 100">{icon}</svg>'
            f'<div class="lb">{txt}</div><div class="brillo"></div></div>')

def pill(id_, icon, txt, y, cls=""):
    return f'<div class="pill {cls}" id="{id_}" style="top:{y}px" data-layout-allow-overlap><div class="ic"><svg viewBox="0 0 100 100">{icon}</svg></div><span>{txt}</span></div>'

# v002: artículos ilustrados con volumen (degradados de marca), dentro de la baldosa 3D
OBJ_DEFS = """<defs>
<linearGradient id="gPant" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5b7bff"/><stop offset="1" stop-color="#0a1f8f"/></linearGradient>
<linearGradient id="gCuer" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#cfd7fa"/></linearGradient>
<linearGradient id="gNavy" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#22357a"/><stop offset="1" stop-color="#021242"/></linearGradient>
<linearGradient id="gBase" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9edff"/><stop offset="1" stop-color="#9aa8e6"/></linearGradient>
<radialGradient id="gLente" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#6d8cff"/><stop offset=".55" stop-color="#0a1f8f"/><stop offset="1" stop-color="#020a30"/></radialGradient>
</defs>"""
O_CELULAR = (OBJ_DEFS + '<rect x="27" y="5" width="46" height="90" rx="11" fill="url(#gCuer)"/>'
             '<rect x="31" y="11" width="38" height="76" rx="7" fill="url(#gPant)"/>'
             '<rect x="43" y="14" width="14" height="4" rx="2" fill="#021242"/>'
             '<rect x="36" y="26" width="12" height="12" rx="3" fill="#DEF989"/><rect x="52" y="26" width="12" height="12" rx="3" fill="#CAD2F8"/>'
             '<rect x="36" y="42" width="12" height="12" rx="3" fill="#CAD2F8"/><rect x="52" y="42" width="12" height="12" rx="3" fill="#DEF989"/>'
             '<rect x="36" y="64" width="28" height="14" rx="7" fill="#DEF989"/>'
             '<path d="M33 13 L50 13 L33 50 Z" fill="#fff" opacity=".16"/>')
O_LAPTOP = (OBJ_DEFS + '<rect x="16" y="14" width="68" height="48" rx="6" fill="url(#gNavy)"/>'
            '<rect x="20" y="18" width="60" height="40" rx="3" fill="url(#gPant)"/>'
            '<path d="M27 48 L39 36 L49 43 L63 27 L72 31" fill="none" stroke="#DEF989" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            '<circle cx="63" cy="27" r="3.4" fill="#fff"/>'
            '<path d="M6 66 L94 66 L88 78 Q87 80 84 80 L16 80 Q13 80 12 78 Z" fill="url(#gBase)"/>'
            '<rect x="40" y="66" width="20" height="4" rx="2" fill="#021242" opacity=".45"/>'
            '<path d="M22 20 L44 20 L22 46 Z" fill="#fff" opacity=".14"/>')
O_AUDIFONOS = (OBJ_DEFS + '<path d="M17 60 L17 50 C17 28 32 13 50 13 C68 13 83 28 83 50 L83 60" fill="none" stroke="url(#gNavy)" stroke-width="8" stroke-linecap="round"/>'
               '<rect x="7" y="52" width="24" height="38" rx="11" fill="url(#gNavy)"/><rect x="69" y="52" width="24" height="38" rx="11" fill="url(#gNavy)"/>'
               '<rect x="22" y="56" width="10" height="30" rx="5" fill="#002BE8"/><rect x="68" y="56" width="10" height="30" rx="5" fill="#002BE8"/>'
               '<rect x="11" y="58" width="5" height="16" rx="2.5" fill="#fff" opacity=".35"/><rect x="73" y="58" width="5" height="16" rx="2.5" fill="#fff" opacity=".35"/>')
# v002: mando de consola (el mismo del vídeo 2 v003), sustituye a los audífonos
O_CONSOLA = (OBJ_DEFS + '<path d="M24 32 Q15 32 12 42 L5 68 Q2 82 13 84 Q21 86 27 76 L33 67 L67 67 L73 76 Q79 86 87 84 Q98 82 95 68 L88 42 Q85 32 76 32 Z" fill="url(#gNavy)"/>'
             '<path d="M24 32 L76 32 Q83 32 86 39 L14 39 Q17 32 24 32 Z" fill="#fff" opacity=".16"/>'
             '<rect class="cbar" x="42" y="36" width="16" height="4" rx="2" fill="#DEF989"/>'
             '<rect x="22" y="46" width="15" height="6" rx="2" fill="#DEF989"/><rect x="26.5" y="41.5" width="6" height="15" rx="2" fill="#DEF989"/>'
             '<circle class="cbt" cx="73" cy="42.5" r="3.8" fill="#DEF989"/><circle class="cbt" cx="80" cy="49" r="3.8" fill="#CAD2F8"/>'
             '<circle class="cbt" cx="73" cy="55.5" r="3.8" fill="#5b7bff"/><circle class="cbt" cx="66" cy="49" r="3.8" fill="#ffffff"/>'
             '<circle cx="39" cy="61" r="7.5" fill="#021242"/><circle class="cstk" cx="39" cy="61" r="5.5" fill="url(#gCuer)"/>'
             '<circle cx="61" cy="61" r="7.5" fill="#021242"/><circle class="cstk" cx="61" cy="61" r="5.5" fill="url(#gCuer)"/>')
O_CAMARA = (OBJ_DEFS + '<path d="M36 28 L41 18 Q42 16 45 16 L57 16 Q60 16 61 18 L66 28 Z" fill="url(#gBase)"/>'
            '<rect x="8" y="26" width="84" height="60" rx="12" fill="url(#gCuer)"/>'
            '<rect x="8" y="44" width="84" height="26" fill="#CAD2F8" opacity=".6"/>'
            '<circle cx="50" cy="57" r="22" fill="url(#gNavy)"/><circle cx="50" cy="57" r="16" fill="url(#gLente)"/>'
            '<circle cx="44" cy="51" r="4.5" fill="#fff" opacity=".85"/><circle cx="56" cy="63" r="2" fill="#fff" opacity=".5"/>'
            '<rect x="72" y="32" width="12" height="7" rx="3" fill="#DEF989"/><circle cx="19" cy="36" r="4" fill="#002BE8"/>')

def _estilo(svg):
    """Pasa fill/stroke a style=: la regla CSS heredada de .tile (fill:none) anula los atributos de presentación."""
    import re
    def f(m):
        attrs = re.findall(r'\s(fill|stroke|stroke-width|stroke-linecap|stroke-linejoin|opacity)="([^"]*)"', m.group(0))
        tag = re.sub(r'\s(fill|stroke|stroke-width|stroke-linecap|stroke-linejoin|opacity)="[^"]*"', '', m.group(0))
        if not attrs: return tag
        st = ";".join(f"{k}:{v}" for k, v in attrs)
        return tag[:-2] + f' style="{st}"/>' if tag.endswith("/>") else tag[:-1] + f' style="{st}">'
    return re.sub(r'<(rect|path|circle)\b[^>]*>', f, svg)


def objeto(id_, icon, x, y, size=190, cls=""):
    icon = _estilo(icon)
    """Baldosa 3D (misma de v001) con ilustración rellena, brillo que la cruza y flotación propia."""
    return (f'<div class="tw" id="{id_}" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px" data-layout-allow-overlap>'
            f'<div class="tile obj {cls}" style="width:{size}px;height:{size}px;border-radius:{size * .23:.0f}px">'
            f'<svg viewBox="0 0 100 100" style="left:{size * .13:.0f}px;top:{size * .13:.0f}px;width:{size * .74:.0f}px;height:{size * .74:.0f}px">{icon}</svg>'
            f'<div class="brillo"></div></div></div>')


def comp2(cid, dur, css, body, js):
    comp(cid, dur, REF3 + "\n" + css, body, JS_REF3 + "\n" + js)



# ================================================================= vídeo 3: efectos nuevos
V3 = f"""
    .ttx .sm2 {{ display: block; font-weight: 500; font-size: 54px; line-height: 1.1; opacity: 0; margin-top: 6px;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}
    /* cinta lima con chincheta (Cusco) */
    .cinta {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; }}
    .cinta .in {{ position: relative; display: flex; align-items: center; gap: 16px; height: 104px; padding: 0 46px 0 28px; background: {LIME}; color: {NAVY};
      font-weight: 800; font-size: 60px; letter-spacing: -0.02em; border-radius: 18px; transform: rotate(-3deg); box-shadow: 0 18px 40px rgba(2,18,66,.35); }}
    .cinta svg {{ width: 64px; height: 64px; overflow: visible; }}
    .cinta svg * {{ fill: {BLUE}; stroke: {NAVY}; stroke-width: 5; }}
    .cinta svg circle {{ fill: {LIME}; }}
    /* calendario 3D */
    .cal {{ position: absolute; left: 340px; width: 400px; height: 400px; z-index: 9; perspective: 1200px; opacity: 0; }}
    .cal .cuerpo {{ position: absolute; inset: 0; border-radius: 48px; background: linear-gradient(170deg, #fff, #eef1ff); box-shadow: 0 34px 70px rgba(2,18,66,.42); overflow: hidden; }}
    .cal .cab {{ position: absolute; left: 0; top: 0; width: 100%; height: 96px; background: linear-gradient(135deg, #2b55ff, {BLUE}); }}
    .cal .aro {{ position: absolute; top: -18px; width: 26px; height: 60px; border-radius: 13px; background: {NAVY}; z-index: 3; }}
    .cal .rej {{ position: absolute; left: 44px; top: 128px; width: 312px; display: grid; grid-template-columns: repeat(5, 1fr); gap: 14px; }}
    .cal .rej i {{ display: block; height: 42px; border-radius: 10px; background: {LAV}; opacity: .8; }}
    .cal .rej i.hoy {{ background: {BLUE}; opacity: 1; }}
    .cal .hoja {{ position: absolute; left: 0; top: 96px; width: 100%; height: 304px; background: #fff; transform-origin: 50% 0%; border-top: 3px solid #e4e8fb; z-index: 2; }}
    .cal svg.circ {{ position: absolute; left: 0; top: 0; width: 400px; height: 400px; overflow: visible; z-index: 4; }}
    /* barra de dinero que no se completa */
    .barra {{ position: absolute; left: 140px; width: 800px; height: 150px; z-index: 9; opacity: 0; }}
    .barra .pista {{ position: absolute; left: 120px; top: 40px; width: 680px; height: 70px; border-radius: 35px; overflow: hidden;
      background: rgba(255,255,255,.28); border: 3px solid rgba(255,255,255,.7); box-shadow: 0 18px 40px rgba(2,18,66,.35); backdrop-filter: blur(10px); }}
    .barra .lleno {{ position: absolute; left: 0; top: 0; height: 100%; width: 100%; border-radius: 35px; transform-origin: 0 50%;
      background: linear-gradient(90deg, #c6ea5f, {LIME}); }}
    .barra .meta {{ position: absolute; right: 14px; top: 8px; width: 48px; height: 48px; border-radius: 50%; border: 5px dashed {NAVY}; opacity: .55; }}
    .barra .ic {{ position: absolute; left: 0; top: 0; width: 150px; height: 150px; border-radius: 40px; background: linear-gradient(145deg, #3a63ff, {BLUE} 55%, #0020b0);
      box-shadow: inset 0 6px 0 rgba(255,255,255,.28), 0 20px 40px rgba(2,18,66,.38); }}
    .barra .ic svg {{ position: absolute; left: 25px; top: 25px; width: 100px; height: 100px; overflow: visible; }}
    .barra .ic svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; }} .barra .ic svg .lima {{ stroke: {LIME}; }}
    /* marcador lima detrás de una palabra */
    .marca-l {{ position: absolute; left: -.08em; right: -.08em; top: .52em; height: .42em; background: {LIME}; border-radius: .08em; z-index: -1; transform-origin: 0 50%; opacity: 0; }}
    .bgw {{ position: relative; display: inline-block; z-index: 0; }}
    /* tarjeta del logo */
    .logo-c {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; }}
    .logo-c .in {{ opacity: 0; position: relative; padding: 34px 56px; border-radius: 40px; background: #fff; box-shadow: 0 26px 60px rgba(2,18,66,.4); overflow: hidden; }}
    .logo-c img {{ display: block; width: 520px; }}
    .logo-c .brillo {{ position: absolute; top: -60px; left: -160px; width: 90px; height: 360px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.95), rgba(255,255,255,0)); }}
    /* líneas de velocidad */
    .vel {{ position: absolute; left: 0; width: 1080px; height: 220px; z-index: 7; pointer-events: none; }}
    .vel i {{ position: absolute; height: 8px; border-radius: 4px; background: linear-gradient(90deg, rgba(222,249,137,0), {LIME}); opacity: 0; }}
    /* odómetro */
    .odo {{ display: inline-flex; align-items: flex-start; gap: 2px; height: 1em; line-height: 1; overflow: hidden; font-size: 170px; font-weight: 800; letter-spacing: -0.03em;
      padding: .06em .22em .1em; border-radius: .16em; background: {LIME}; color: {NAVY}; transform: rotate(-2.5deg); box-shadow: 0 14px 40px rgba(2,18,66,.35); box-sizing: content-box; opacity: 0; }}
    .odo .col {{ display: inline-block; height: 1em; overflow: hidden; }}
    .odo .col .tira {{ display: block; }}
    .odo .tira > span {{ display: block; height: 1em; }}
    .odo .fijo {{ display: inline-block; }}
    .moneda {{ position: absolute; width: 46px; height: 46px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #fbffe8, {LIME} 55%, #a9cc4c);
      box-shadow: 0 6px 14px rgba(2,18,66,.35); opacity: 0; z-index: 10; }}
    /* cinta transportadora de artículos */
    .banda {{ position: absolute; left: 0; width: 1080px; height: 260px; overflow: hidden; z-index: 8; opacity: 0;
      -webkit-mask-image: linear-gradient(90deg, transparent, #000 14%, #000 86%, transparent); mask-image: linear-gradient(90deg, transparent, #000 14%, #000 86%, transparent); }}
    .banda .riel {{ position: absolute; left: 0; top: 30px; height: 200px; width: 3000px; }}
    .banda .tw {{ opacity: 1; }}
    .tw {{ position: absolute; opacity: 0; z-index: 7; }}
    .tile.obj {{ position: relative; left: 0; top: 0; opacity: 1; overflow: hidden; }}
    .tile.obj .brillo {{ position: absolute; top: -40px; left: -120px; width: 70px; height: 300px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); }}
    /* sello de garantía */
    .sello {{ position: absolute; left: 330px; width: 420px; height: 420px; z-index: 11; opacity: 0; }}
    .sello .disco {{ position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(circle at 40% 35%, #f4ffd0, {LIME} 60%, #b8d95f);
      box-shadow: 0 30px 70px rgba(2,18,66,.5), inset 0 0 0 14px rgba(2,18,66,.08); }}
    .sello .aro2 {{ position: absolute; inset: 30px; border-radius: 50%; border: 6px dashed {NAVY}; opacity: .7; }}
    .sello svg {{ position: absolute; left: 140px; top: 70px; width: 140px; height: 140px; overflow: visible; }}
    .sello svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }} .sello svg .lima {{ stroke: {BLUE}; }}
    .sello .tx {{ position: absolute; left: 0; right: 0; top: 232px; text-align: center; color: {NAVY}; font-weight: 800; font-size: 62px; letter-spacing: .02em; }}
    /* estrellas */
    .estrella {{ position: absolute; width: 90px; height: 90px; opacity: 0; z-index: 9; overflow: visible; }}
    .estrella path {{ fill: {LIME}; }}
    /* etiqueta «se vende» */
    .etq {{ position: absolute; left: 300px; width: 480px; height: 300px; z-index: 9; opacity: 0; overflow: visible; }}
    .etq .cuerda {{ fill: none; stroke: #fff; stroke-width: 6; }}
    .etq .tag {{ fill: #fff; filter: drop-shadow(0 20px 30px rgba(2,18,66,.4)); }}
    .etq .ojo {{ fill: {LAV}; }}
    .etq text {{ font-family: "Rubik", sans-serif; font-weight: 800; font-size: 74px; fill: {NAVY}; letter-spacing: -0.02em; }}
    .etq .equis {{ fill: none; stroke: {BLUE}; stroke-width: 24; stroke-linecap: round; }}
    /* anillo de pago */
    .anillo {{ position: absolute; left: 290px; width: 500px; height: 500px; z-index: 9; opacity: 0; }}
    .anillo svg.r {{ position: absolute; inset: 0; width: 500px; height: 500px; transform: rotate(-90deg); overflow: visible; }}
    .anillo .pista {{ fill: rgba(2,18,66,.35); stroke: rgba(202,210,248,.55); stroke-width: 26; }}
    .anillo .arco {{ fill: none; stroke: {LIME}; stroke-width: 26; stroke-linecap: round; filter: drop-shadow(0 0 12px rgba(222,249,137,.6)); }}
    .anillo .ok {{ position: absolute; right: 18px; top: 18px; width: 120px; height: 120px; border-radius: 50%; background: {LIME}; box-shadow: 0 14px 30px rgba(2,18,66,.4); }}
    .anillo .ok svg {{ position: absolute; left: 22px; top: 22px; width: 76px; height: 76px; overflow: visible; }}
    .anillo .ok svg * {{ fill: none; stroke: {NAVY}; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }}
    /* escena clara (tasación) */
    .claro {{ position: absolute; inset: 0; overflow: hidden; background: linear-gradient(170deg, {CREMA} 0%, #eef0fb 55%, {LAV} 100%); }}
    .claro .puntos {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(0,43,232,.16) 3px, transparent 3px); background-size: 54px 54px; }}
    .claro .mancha {{ position: absolute; border-radius: 50%; filter: blur(70px); }}
    .pedestal {{ position: absolute; left: 240px; width: 600px; height: 520px; z-index: 6; }}
    .pedestal .base {{ position: absolute; left: 60px; bottom: 0; width: 480px; height: 90px; border-radius: 50%; background: radial-gradient(50% 50% at 50% 40%, #fff, {LAV}); opacity: 0; box-shadow: 0 20px 40px rgba(2,18,66,.18); }}
    .pedestal .escan {{ position: absolute; left: 100px; width: 400px; height: 14px; border-radius: 7px; background: {BLUE}; box-shadow: 0 0 30px 8px rgba(0,43,232,.45); opacity: 0; z-index: 3; }}
    .lupa {{ position: absolute; width: 300px; height: 300px; z-index: 8; opacity: 0; overflow: visible; }}
    .lupa .vidrio {{ fill: rgba(202,210,248,.35); stroke: {NAVY}; stroke-width: 14; }}
    .lupa .mango {{ fill: none; stroke: {NAVY}; stroke-width: 26; stroke-linecap: round; }}
    .lupa .refl {{ fill: none; stroke: #fff; stroke-width: 8; stroke-linecap: round; opacity: .9; }}
    .pldc {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; }}
    .pldc .in {{ display: flex; align-items: center; gap: 22px; height: 128px; padding: 0 50px 0 24px; border-radius: 64px; opacity: 0;
      font-weight: 800; font-size: 60px; letter-spacing: -0.02em; box-shadow: 0 22px 50px rgba(2,18,66,.28); }}
    .pldc .ic {{ width: 84px; height: 84px; border-radius: 50%; display: flex; align-items: center; justify-content: center; }}
    .pldc .ic svg {{ width: 52px; height: 52px; overflow: visible; }}
    .pldc .ic svg * {{ fill: none; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .pldc.l .in {{ background: {LIME}; color: {NAVY}; }} .pldc.l .ic {{ background: {NAVY}; }} .pldc.l .ic svg * {{ stroke: {LIME}; }}
    .pldc.n .in {{ background: {NAVY}; color: #fff; }} .pldc.n .ic {{ background: {LIME}; }} .pldc.n .ic svg * {{ stroke: {NAVY}; }}
    /* burbuja de chat */
    .chat {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; }}
    .chat .in {{ position: relative; display: flex; align-items: center; gap: 24px; height: 150px; padding: 0 56px 0 26px; border-radius: 75px 75px 75px 18px; background: #fff;
      box-shadow: 0 26px 60px rgba(2,18,66,.4); opacity: 0; }}
    .chat .ic {{ width: 100px; height: 100px; border-radius: 50%; background: {LIME}; display: flex; align-items: center; justify-content: center; flex: none; }}
    .chat .ic svg {{ width: 62px; height: 62px; overflow: visible; }} .chat .ic svg * {{ fill: none; stroke: {NAVY}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    .chat .ic svg .lima {{ stroke: {BLUE}; }}
    .chat .num {{ color: {NAVY}; font-weight: 800; font-size: 76px; letter-spacing: -0.01em; white-space: nowrap; }}
    .chat .dots {{ position: absolute; left: 150px; top: 58px; display: flex; gap: 14px; }}
    .chat .dots i {{ display: block; width: 26px; height: 26px; border-radius: 50%; background: {BLUE}; }}"""

JS3 = """
      // barrido lateral con desenfoque de movimiento (transición de este vídeo)
      const WHIP = (tl, cams, flash, dir = 1) => {
        tl.fromTo(cams, { x: 180 * dir, filter: "blur(14px)", scale: 1.06 }, { x: 0, filter: "blur(0px)", scale: 1.0, duration: 0.42, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.3 }, { opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, 0); };
      const WHIPOUT = (tl, cams, t, dir = 1) => tl.to(cams, { x: -140 * dir, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }, t);
      const SM2 = (tl, sel, t) => tl.fromTo(sel + " .sm2", { opacity: 0, y: 12, filter: "blur(5px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, t);
      // golpe de cámara
      const SHAKE = (tl, sel, t) => tl.fromTo(sel, { x: 0, y: 0 }, { keyframes: [ { x: -14, y: 8, duration: 0.04 }, { x: 12, y: -6, duration: 0.04 }, { x: -8, y: 4, duration: 0.04 }, { x: 0, y: 0, duration: 0.06 } ], immediateRender: false }, t);"""

def objeto(id_, icon, x, y, size=190, cls=""):
    icon = _estilo(icon)
    return (f'<div class="tw" id="{id_}" style="left:{x}px;top:{y}px;width:{size}px;height:{size}px" data-layout-allow-overlap>'
            f'<div class="tile obj {cls}" style="width:{size}px;height:{size}px;border-radius:{size * .23:.0f}px">'
            f'<svg viewBox="0 0 100 100" style="left:{size * .13:.0f}px;top:{size * .13:.0f}px;width:{size * .74:.0f}px;height:{size * .74:.0f}px">{icon}</svg>'
            f'<div class="brillo"></div></div></div>')

def comp3(cid, dur, css, body, js):
    comp(cid, dur, REF3 + "\n" + V3 + "\n" + css, body, JS_REF3 + "\n" + JS3 + "\n" + js)

def ttx(id_, sm, bg, top, size=150, sm2=None, marca=False, cls="", z=8):
    """Titular con segunda frase pequeña debajo (sm2) y marcador lima opcional detrás de la palabra grande."""
    sm_h = f'<div class="sm">{sm}</div>' if sm else ""
    bgin = letras(bg) + ('<span class="marca-l"></span>' if marca else "")
    bg_h = f'<div class="bg" style="font-size:{size}px"><span class="bgw">{bgin}</span></div>' if bg else ""
    s2 = f'<div class="sm2">{sm2}</div>' if sm2 else ""
    return (f'<div class="tt ttx {cls}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>{sm_h}{bg_h}{s2}</div>')

I_RELOJ = '<circle cx="50" cy="50" r="38"/><path class="lima" d="M50 26 L50 50 L66 60"/>'
I_CHECK = '<path d="M20 52 L42 72 L80 30"/>'
I_LUPA = '<circle cx="42" cy="42" r="26"/><path class="lima" d="M62 62 L86 86"/>'
ESTRELLA = '<path d="M50 0 C54 34 66 46 100 50 C66 54 54 66 50 100 C46 66 34 54 0 50 C34 46 46 34 50 0 Z"/>'

V3 += f"""
    .tt.navy .sm2 {{ color: {NAVY}; text-shadow: none; }}
    .tt.navy.azulb .bg {{ color: {BLUE}; }}
"""


def odometro(id_, texto):
    """Cifra que rueda dígito a dígito (cada dígito da una vuelta completa y para en su valor)."""
    h = []
    for ch in texto:
        if ch.isdigit():
            h.append('<span class="col"><span class="tira">' + "".join(f"<span>{n % 10}</span>" for n in range(20)) + "</span></span>")
        else:
            h.append(f'<span class="fijo">{"&nbsp;" if ch == " " else ch}</span>')
    return f'<span class="odo" id="{id_}">{"".join(h)}</span>'


# ---------------------------------------------------------------- S1 · Cusco, si se acerca la fecha de pago de tu crédito y no tienes el dinero completo, esto te interesa (T1)
# Voz (local): Cusco[0.11] … la[1.02] fecha[1.14] de[1.45] tu[1.57] pago[1.69] de[2.05] tu[2.21] crédito[2.40] y[2.89] no[2.98] tienes[3.08] el[3.44]
#              dinero[3.49] completo[3.85] esto[4.54] te[4.75] interesa[4.87]
celdas = "".join(f'<i class="{"hoy" if k == 12 else ""}"></i>' for k in range(20))
comp3("s1", D[1], f"""
    #s1-cal {{ top: 1100px; }}
    #s1-bar {{ top: 1190px; }}""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
    <div class="sombra"></div>
    <div class="cinta" id="s1-loc" style="top:210px" data-layout-allow-overlap><div class="in"><svg viewBox="0 0 100 100">{I_PIN}</svg>Cusco</div></div>
    {ttx("s1-a", "la", "fecha de pago", 150, 128, sm2="de tu crédito")}
    {ttx("s1-b", "y no tienes el", "dinero completo", 160, 112)}
    {ttx("s1-c", "esto te", "interesa", 170, 160, marca=True)}
    <div class="sombrab" id="s1-sb" style="top:1000px"></div>
    <div class="cal" id="s1-cal" data-layout-allow-overlap><div class="cuerpo"><div class="cab"></div><div class="rej">{celdas}</div>
      <div class="hoja" id="s1-h1"></div><div class="hoja" id="s1-h2"></div></div>
      <div class="aro" style="left:100px"></div><div class="aro" style="left:274px"></div>
      <svg class="circ" viewBox="0 0 400 400"><path id="s1-circ" d="M200 214 C236 214 252 238 250 262 C248 290 222 306 196 304 C168 302 148 282 150 258 C152 232 176 216 206 218"
        fill="none" stroke="{LIME}" stroke-width="12" stroke-linecap="round" style="filter:drop-shadow(0 2px 3px rgba(2,18,66,.5))"/></svg></div>
    <div class="barra" id="s1-bar" data-layout-allow-overlap><div class="ic"><svg viewBox="0 0 100 100">{I_BILLETE}</svg></div>
      <div class="pista"><div class="lleno" id="s1-lleno"></div><div class="meta"></div></div></div>
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo("#s1-cam", {{ scale: 1.0, transformOrigin: "540px 640px" }}, {{ scale: 1.05, duration: 4.8, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s1-fl", {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, 0);
      // Cusco: la cinta lima se despliega y la chincheta cae encima
      tl.fromTo("#s1-loc .in", {{ clipPath: "inset(0% 100% 0% 0% round 18px)" }}, {{ clipPath: "inset(0% 0% 0% 0% round 18px)", duration: 0.38, ease: "expo.out", immediateRender: false }}, 0.1);
      tl.fromTo("#s1-loc svg", {{ y: -90, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.42, ease: "bounce.out", immediateRender: false }}, 0.16);
      tl.to("#s1-loc", {{ opacity: 0, y: -24, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 0.9);
      // la fecha de pago: calendario 3D que pasa hojas y marca el día
      SM(tl, "#s1-a", 0.98); BG(tl, "#s1-a", 1.14, 0.02); SM2(tl, "#s1-a", 2.05);
      SBIN(tl, "#s1-sb", 1.05);
      tl.fromTo("#s1-cal", {{ opacity: 0, y: 90, rotationX: 70, transformPerspective: 1200 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, 1.1);
      tl.fromTo("#s1-h1", {{ rotationX: 0, opacity: 1 }}, {{ rotationX: -115, opacity: 0, duration: 0.32, ease: "power2.in", immediateRender: false }}, 1.45);
      tl.fromTo("#s1-h2", {{ rotationX: 0, opacity: 1 }}, {{ rotationX: -115, opacity: 0, duration: 0.32, ease: "power2.in", immediateRender: false }}, 1.69);
      tl.fromTo("#s1-circ", {{ strokeDasharray: 340, strokeDashoffset: 340 }}, {{ strokeDashoffset: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 2.4);
      tl.to("#s1-cal", {{ y: -10, duration: 1.0, ease: "sine.inOut" }}, 1.6);
      OUT(tl, "#s1-a", 2.82);
      tl.to("#s1-cal", {{ opacity: 0, scale: 0.8, filter: "blur(8px)", duration: 0.24, ease: "power2.in", overwrite: "auto" }}, 2.82);
      // no tienes el dinero completo: la barra se llena… y se queda a medias
      SM(tl, "#s1-b", 2.89); BG(tl, "#s1-b", 3.44, 0.02);
      tl.fromTo("#s1-bar", {{ opacity: 0, x: -80 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, 3.0);
      tl.fromTo("#s1-lleno", {{ scaleX: 0 }}, {{ scaleX: 0.62, duration: 0.7, ease: "power2.out", immediateRender: false }}, 3.2);
      tl.to("#s1-lleno", {{ scaleX: 0.56, duration: 0.3, ease: "power2.inOut" }}, 3.95);
      SHAKE(tl, "#s1-bar .pista", 3.9);
      OUT(tl, "#s1-b", 4.45);
      tl.to("#s1-bar", {{ opacity: 0, x: 80, filter: "blur(8px)", duration: 0.22, ease: "power2.in", overwrite: "auto" }}, 4.45);
      SBOUT(tl, "#s1-sb", 4.5);
      // esto te interesa: golpe de zoom y marcador lima detrás de la palabra
      SM(tl, "#s1-c", 4.54); BG(tl, "#s1-c", 4.87, 0.025);
      tl.to("#s1-cam", {{ scale: 1.12, duration: 0.35, ease: "expo.out" }}, 4.87);
      tl.fromTo("#s1-c .marca-l", {{ scaleX: 0, opacity: 1 }}, {{ scaleX: 1, opacity: 1, duration: 0.3, ease: "power3.out", immediateRender: false }}, 5.08);
      WHIPOUT(tl, "#s1-cam", {r(D[1] - 0.2)});""")

# ---------------------------------------------------------------- S2 · En Prestaclick puedes acceder a préstamos rápidos hasta dos mil soles, dejando tu artículo electrónico como garantía (T2)
# Voz (local): En[0.15] Prestaclick[~0.35] puedes[0.88] acceder[1.29] a[1.63] préstamos[1.75] rápidos[2.44] hasta[3.15] dos mil[3.42] soles[4.27]
#              dejando[4.78] tu[5.17] artículo[5.32] electrónico[5.70] como[6.30] garantía[6.54]
lineas = "".join(f'<i style="left:{x}px;top:{y}px;width:{w}px"></i>' for x, y, w in
                 [(40, 30, 260), (120, 80, 380), (10, 128, 220), (760, 40, 280), (700, 100, 340), (820, 150, 200)])
monedas = "".join(f'<div class="moneda" id="s2-m{k}" style="left:517px;top:290px"></div>' for k in range(10))
arts = [(O_CELULAR, ""), (O_LAPTOP, "lima"), (O_CONSOLA, ""), (O_CAMARA, "lima")] * 3
riel = "".join(objeto(f"s2-o{k}", ic, k * 250, 0, 200, cls) for k, (ic, cls) in enumerate(arts))
comp3("s2", D[2], f"""
    #s2-rap .bg {{ font-style: italic; transform: skewX(-10deg); }}
    #s2-sello {{ top: 1060px; }}""", f"""
    <div class="cam" id="s2-cam">{vid("s2-v", V(2), D[2])}</div>
    <div class="sombra"></div>
    <div class="logo-c" id="s2-logo" style="top:210px" data-layout-allow-overlap><div class="in"><img src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"><div class="brillo"></div></div></div>
    {ttx("s2-a", "puedes acceder a", "préstamos", 140, 130)}
    <div class="vel" id="s2-vel" style="top:330px">{lineas}</div>
    {ttx("s2-rap", "", "rápidos", 330, 120)}
    <div class="tt" id="s2-b" style="top:170px;z-index:8" data-layout-allow-overlap><div class="sm">hasta</div><div style="margin-top:14px">{odometro("s2-odo", "S/ 2,000")}</div></div>
    {monedas}
    {ttx("s2-c", "dejando tu artículo", "electrónico", 170, 130)}
    <div class="sombrab" id="s2-sb" style="top:980px"></div>
    <div class="banda" id="s2-banda" style="top:1120px" data-layout-allow-overlap><div class="riel" id="s2-riel">{riel}</div></div>
    <div class="sello" id="s2-sello" data-layout-allow-overlap><div class="disco"></div><div class="aro2"></div><svg viewBox="0 0 100 100">{I_ESCUDO}</svg><div class="tx">GARANTÍA</div></div>
    <div class="flash" id="s2-fl"></div>""", f"""
      WHIP(tl, "#s2-cam", "#s2-fl", 1);
      tl.to("#s2-cam", {{ scale: 1.05, duration: {r(D[2] - 0.45)}, ease: "none" }}, 0.45);
      // En Prestaclick: el logo se revela con una máscara y le cruza un brillo
      tl.fromTo("#s2-logo .in", {{ opacity: 0, clipPath: "inset(0% 100% 0% 0% round 40px)" }}, {{ opacity: 1, clipPath: "inset(0% 0% 0% 0% round 40px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0.22);
      tl.fromTo("#s2-logo .brillo", {{ x: 0 }}, {{ x: 900, duration: 0.6, ease: "power2.inOut", immediateRender: false }}, 0.55);
      tl.to("#s2-logo", {{ opacity: 0, y: -20, scale: 0.92, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 0.8);
      // préstamos rápidos: «rápidos» entra en cursiva con líneas de velocidad
      SM(tl, "#s2-a", 0.88); BG(tl, "#s2-a", 1.75, 0.025);
      tl.fromTo("#s2-rap .c", {{ opacity: 0, x: 260, filter: "blur(10px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", stagger: 0.02, immediateRender: false }}, 2.42);
      tl.fromTo("#s2-vel i", {{ opacity: 0, x: 300 }}, {{ opacity: 1, x: -200, duration: 0.28, ease: "power2.out", stagger: 0.025, immediateRender: false }}, 2.4);
      tl.to("#s2-vel i", {{ opacity: 0, x: -420, duration: 0.25, ease: "power2.in", stagger: 0.02 }}, 2.72);
      OUT(tl, "#s2-a", 3.06); OUT(tl, "#s2-rap", 3.06);
      // hasta dos mil soles: cifra tipo odómetro y monedas que estallan en «soles»
      SM(tl, "#s2-b", 3.15);
      tl.fromTo("#s2-odo", {{ opacity: 0, scaleX: 0, transformOrigin: "0% 50%" }}, {{ opacity: 1, scaleX: 1, duration: 0.3, ease: "expo.out", immediateRender: false }}, 3.28);
      const DIG = [2, 0, 0, 0];
      document.querySelectorAll("#s2-odo .tira").forEach((el, k) => {{
        tl.fromTo(el, {{ yPercent: 0 }}, {{ yPercent: -(10 + DIG[k]) * 5, duration: 0.75 + k * 0.08, ease: "power3.out", immediateRender: false }}, 3.36); }});
      tl.fromTo("#s2-odo", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 4.27);
      for (let k = 0; k < 10; k++) {{
        const a = k * Math.PI / 5 + 0.3, d = 230 + (k % 3) * 50;
        tl.fromTo("#s2-m" + k, {{ opacity: 0, x: 0, y: 0, scale: 0.4 }}, {{ opacity: 1, x: Math.cos(a) * d, y: Math.sin(a) * d * 0.6, scale: 1, duration: 0.4, ease: "power3.out", immediateRender: false }}, 4.28);
        tl.to("#s2-m" + k, {{ opacity: 0, y: "+=80", duration: 0.25, ease: "power2.in" }}, 4.62); }}
      tl.to("#s2-b", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 4.7);
      // dejando tu artículo electrónico: cinta transportadora de artículos
      SM(tl, "#s2-c", 4.78); BG(tl, "#s2-c", 5.7, 0.025);
      SBIN(tl, "#s2-sb", 4.75);
      tl.fromTo("#s2-banda", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }}, 4.8);
      tl.fromTo("#s2-riel", {{ x: 0 }}, {{ x: -1000, duration: {r(D[2] - 4.8)}, ease: "none", immediateRender: false }}, 4.8);
      // v002: las consolas de la cinta están vivas: botones que se encienden en secuencia, sticks que se mueven y barra que late
      tl.fromTo("#s2-riel .cbt", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.16, ease: "sine.inOut", yoyo: true, repeat: Math.floor(({r(D[2] - 4.8)}) / 0.32), stagger: {{ each: 0.08, from: "start" }}, immediateRender: false }}, 4.8);
      tl.fromTo("#s2-riel .cstk", {{ x: -2, y: 0 }}, {{ x: 2, y: -1.5, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: Math.floor(({r(D[2] - 4.8)}) / 0.3), immediateRender: false }}, 4.8);
      tl.fromTo("#s2-riel .cbar", {{ opacity: 1 }}, {{ opacity: 0.4, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: Math.floor(({r(D[2] - 4.8)}) / 0.25), immediateRender: false }}, 4.8);
      OUT(tl, "#s2-c", 6.24);
      // como garantía: el sello cae encima con golpe de cámara
      tl.to("#s2-banda", {{ opacity: 0.35, duration: 0.2, ease: "power2.out" }}, 6.3);
      tl.fromTo("#s2-sello", {{ opacity: 0, scale: 2.3, rotate: -24 }}, {{ opacity: 1, scale: 1, rotate: -10, duration: 0.24, ease: "power3.in", immediateRender: false }}, 6.3);
      SHAKE(tl, "#s2-cam", 6.54);
      tl.fromTo("#s2-sello svg *", {{ strokeDasharray: 500, strokeDashoffset: 500 }}, {{ strokeDashoffset: 0, duration: 0.4, ease: "power2.out", stagger: 0.05, immediateRender: false }}, 6.5);
      tl.to("#s2-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[2] - 0.18)});""")

# ---------------------------------------------------------------- S3 · Y lo mejor, no tienes que vender tu artículo (T3, sentada)
# Voz (local): Y lo[0.11] mejor[0.29] no[0.97] tienes[1.04] que[1.34] vender[1.50] tu[1.87] artículo[1.89]
estrellas = "".join(f'<svg class="estrella" id="s3-e{k}" viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px">{ESTRELLA}</svg>'
                    for k, (x, y, s) in enumerate([(230, 230, 80), (790, 210, 100), (300, 400, 56), (760, 400, 64)]))
comp3("s3", D[3], f"""
    #s3-etq {{ top: 1090px; }}""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
    <div class="sombra"></div>
    {ttx("s3-a", "y lo", "mejor", 170, 170)}
    {estrellas}
    {ttx("s3-b", "no tienes que", "vender", 170, 160)}
    <div class="sombrab" id="s3-sb" style="top:980px"></div>
    <svg class="etq" id="s3-etq" viewBox="0 0 480 300" data-layout-allow-overlap>
      <path class="cuerda" d="M240 0 L240 40"/>
      <path class="tag" d="M180 40 L300 40 L440 120 L440 280 Q440 296 424 296 L56 296 Q40 296 40 280 L40 120 Z"/>
      <circle class="ojo" cx="240" cy="78" r="16"/>
      <text x="240" y="225" text-anchor="middle">SE VENDE</text>
      <path class="equis" id="s3-x1" d="M90 130 L390 270"/><path class="equis" id="s3-x2" d="M390 130 L90 270"/></svg>
    <div class="flash" id="s3-fl"></div>""", f"""
      WHIP(tl, "#s3-cam", "#s3-fl", -1);
      tl.to("#s3-cam", {{ scale: 1.05, duration: {r(D[3] - 0.45)}, ease: "none" }}, 0.45);
      // y lo mejor: destellos de estrella alrededor de la palabra
      SM(tl, "#s3-a", 0.06); BG(tl, "#s3-a", 0.29, 0.03);
      tl.fromTo("#s3-a .bg", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.15, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 0.5);
      tl.fromTo("#s3-a ~ .estrella", {{ opacity: 0, scale: 0, rotate: -60 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.3, ease: "back.out(2)", stagger: 0.05, immediateRender: false }}, 0.45);
      tl.to(".estrella", {{ opacity: 0, scale: 0.3, rotate: 60, duration: 0.2, ease: "power2.in", stagger: 0.03 }}, 0.82);
      OUT(tl, "#s3-a", 0.9);
      // no tienes que vender: la etiqueta «se vende» se balancea, se tacha y cae
      SM(tl, "#s3-b", 0.97); BG(tl, "#s3-b", 1.5, 0.03);
      SBIN(tl, "#s3-sb", 0.95);
      tl.fromTo("#s3-etq", {{ opacity: 0, rotate: -28, y: -120, transformOrigin: "50% 0%" }}, {{ opacity: 1, rotate: 0, y: 0, duration: 0.7, ease: "elastic.out(1, 0.5)", immediateRender: false }}, 1.0);
      tl.fromTo("#s3-x1", {{ strokeDasharray: 340, strokeDashoffset: 340 }}, {{ strokeDashoffset: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, 1.56);
      tl.fromTo("#s3-x2", {{ strokeDasharray: 340, strokeDashoffset: 340 }}, {{ strokeDashoffset: 0, duration: 0.16, ease: "power2.out", immediateRender: false }}, 1.72);
      tl.to("#s3-etq", {{ y: 700, rotate: 34, opacity: 0, duration: 0.42, ease: "power2.in" }}, 2.0);
      tl.to("#s3-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[3] - 0.18)});""")

# ---------------------------------------------------------------- S4 · Puedes recuperarlo cuando termines de pagar tu préstamo (T4, sentada, plano cercano)
# Voz (local): Puedes[0.10] recuperarlo[0.35] cuando[0.91] termines[1.20] de[1.60] pagar[1.77] tu[1.95] préstamo[2.05]
comp3("s4", D[4], f"""
    #s4-ani {{ top: 1110px; }}
    #s4-ani .tw {{ z-index: 2; }}""", f"""
    <div class="cam" id="s4-cam">{vid("s4-v", V(4), D[4])}</div>
    <div class="sombra"></div>
    {ttx("s4-a", "puedes", "recuperarlo", 140, 125, sm2="cuando termines de pagar")}
    <div class="sombrab" id="s4-sb" style="top:1000px;height:720px"></div>
    <div class="anillo" id="s4-ani" data-layout-allow-overlap>
      <svg class="r" viewBox="0 0 500 500"><circle class="pista" cx="250" cy="250" r="200"/><circle class="arco" id="s4-arco" cx="250" cy="250" r="200"/></svg>
      {objeto("s4-tel", O_CELULAR, 150, 150, 200)}
      <div class="ok" id="s4-ok"><svg viewBox="0 0 100 100">{I_CHECK}</svg></div></div>
    <div class="flash" id="s4-fl"></div>""", f"""
      WHIP(tl, "#s4-cam", "#s4-fl", 1);
      tl.to("#s4-cam", {{ scale: 1.05, duration: {r(D[4] - 0.45)}, ease: "none" }}, 0.45);
      SM(tl, "#s4-a", 0.08); BG(tl, "#s4-a", 0.35, 0.02); SM2(tl, "#s4-a", 0.91);
      // recuperarlo: el artículo vuelve al centro del anillo; el anillo se completa al «pagar tu préstamo»
      SBIN(tl, "#s4-sb", 0.25);
      tl.fromTo("#s4-ani", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.5)", immediateRender: false }}, 0.3);
      tl.fromTo("#s4-tel", {{ opacity: 0, x: -520, rotate: -30 }}, {{ opacity: 1, x: 0, rotate: 0, duration: 0.55, ease: "back.out(1.3)", immediateRender: false }}, 0.35);
      tl.fromTo("#s4-tel .brillo", {{ x: 0 }}, {{ x: 420, duration: 0.4, ease: "power2.inOut", immediateRender: false }}, 0.75);
      tl.fromTo("#s4-arco", {{ strokeDasharray: 1257, strokeDashoffset: 1257 }}, {{ strokeDashoffset: 0, duration: 1.14, ease: "power1.inOut", immediateRender: false }}, 0.91);
      tl.fromTo("#s4-ok", {{ opacity: 0, scale: 0, rotate: -90 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2)", immediateRender: false }}, 2.05);
      tl.fromTo("#s4-ok svg *", {{ strokeDasharray: 120, strokeDashoffset: 120 }}, {{ strokeDashoffset: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, 2.12);
      tl.fromTo("#s4-ani svg.r", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 2.05);
      tl.to("#s4-fl", {{ opacity: 0.4, duration: 0.15, ease: "power2.in" }}, {r(D[4] - 0.15)});""")

# ---------------------------------------------------------------- S5 · voz en off: Y si quieres saber cuánto dinero podemos prestarte por tu artículo, te ofrecemos una tasación rápida y sin compromiso
# Voz (local): Y si[0.10] quieres[0.21] saber[0.61] cuánto[0.89] dinero[1.22] podemos[1.56] prestarte[1.96] por[2.63] tu[2.69] artículo[2.81]
#              te[3.61] ofrecemos[3.73] una[4.28] tasación[4.46] rápida[4.95] y[5.30] sin[5.38] compromiso[5.59]
comp3("s5", D[5], f"""
    #s5-ped {{ top: 700px; }}
    #s5-ped .tw {{ z-index: 2; }}
    #s5-lupa {{ left: 560px; top: 760px; }}""", f"""
    <div class="claro" id="s5-bg" data-layout-allow-occlusion>
      <div class="puntos" id="s5-pt"></div>
      <div class="mancha" id="s5-m1" style="left:-160px;top:120px;width:620px;height:620px;background:rgba(0,43,232,.20)"></div>
      <div class="mancha" id="s5-m2" style="left:620px;top:1180px;width:600px;height:600px;background:rgba(222,249,137,.55)"></div>
      <img src="assets/img/isotipo-prestaclick_transparente.png" style="position:absolute;left:-120px;top:1340px;width:620px;opacity:.07" alt="">
    </div>
    {ttx("s5-a", "¿y si quieres saber", "cuánto dinero", 230, 140, sm2="podemos prestarte?", cls="navy azulb")}
    {ttx("s5-c", "te ofrecemos una", "tasación", 250, 160, cls="navy azulb")}
    <div class="pedestal" id="s5-ped" data-layout-allow-overlap><div class="base"></div>
      {objeto("s5-art", O_LAPTOP, 140, 80, 320, "lima")}<div class="escan" id="s5-esc" style="top:100px"></div></div>
    <svg class="lupa" id="s5-lupa" viewBox="0 0 300 300" data-layout-allow-overlap><path class="mango" d="M190 190 L270 270"/>
      <circle class="vidrio" cx="120" cy="120" r="96"/><path class="refl" d="M70 92 C78 70 96 56 118 52"/></svg>
    <div class="pldc l" style="top:1300px" data-layout-allow-overlap><div class="in" id="s5-p1"><div class="ic"><svg viewBox="0 0 100 100">{I_RAYO}</svg></div>Rápida</div></div>
    <div class="pldc n" style="top:1460px" data-layout-allow-overlap><div class="in" id="s5-p2"><div class="ic"><svg viewBox="0 0 100 100">{I_CHECK}</svg></div>Sin compromiso</div></div>
    <div class="flash" id="s5-fl"></div>""", f"""
      // apertura circular desde el centro (transición a la escena clara)
      tl.fromTo("#s5-bg", {{ clipPath: "circle(0% at 50% 50%)" }}, {{ clipPath: "circle(80% at 50% 50%)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s5-pt", {{ backgroundPosition: "0px 0px" }}, {{ backgroundPosition: "0px -160px", duration: {D[5]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s5-m1", {{ x: 0, y: 0 }}, {{ x: 140, y: 80, duration: {D[5]}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s5-m2", {{ x: 0, y: 0 }}, {{ x: -160, y: -90, duration: {D[5]}, ease: "sine.inOut", immediateRender: false }}, 0);
      SM(tl, "#s5-a", 0.12); BG(tl, "#s5-a", 0.89, 0.025); SM2(tl, "#s5-a", 1.56);
      // por tu artículo: el artículo sube a la peana
      tl.fromTo("#s5-ped .base", {{ opacity: 0, scaleX: 0.3 }}, {{ opacity: 1, scaleX: 1, duration: 0.4, ease: "expo.out", immediateRender: false }}, 2.5);
      tl.fromTo("#s5-art", {{ opacity: 0, y: 160, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.55, ease: "back.out(1.5)", immediateRender: false }}, 2.63);
      tl.fromTo("#s5-art .brillo", {{ x: 0 }}, {{ x: 640, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 3.0);
      tl.to("#s5-art", {{ y: -14, duration: 3.0, ease: "sine.inOut" }}, 3.2);
      OUT(tl, "#s5-a", 3.5);
      // tasación: la lupa recorre el artículo y una línea de escaneo lo cruza
      SM(tl, "#s5-c", 3.61); BG(tl, "#s5-c", 4.46, 0.03);
      tl.fromTo("#s5-lupa", {{ opacity: 0, x: 300, rotate: 20 }}, {{ opacity: 1, x: 0, rotate: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, 3.7);
      tl.to("#s5-lupa", {{ x: -330, y: 40, duration: 0.9, ease: "sine.inOut" }}, 4.15);
      tl.to("#s5-lupa", {{ x: -120, y: -20, duration: 0.7, ease: "sine.inOut" }}, 5.05);
      tl.fromTo("#s5-esc", {{ opacity: 0, y: 0 }}, {{ opacity: 1, y: 300, duration: 0.7, ease: "sine.inOut", immediateRender: false }}, 4.46);
      tl.to("#s5-esc", {{ y: 0, opacity: 0, duration: 0.6, ease: "sine.inOut" }}, 5.16);
      // rápida · sin compromiso
      tl.fromTo("#s5-p1", {{ opacity: 0, scale: 0.6, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, 4.95);
      tl.fromTo("#s5-p1 svg *", {{ strokeDasharray: 300, strokeDashoffset: 300 }}, {{ strokeDashoffset: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 5.02);
      tl.fromTo("#s5-p2", {{ opacity: 0, scale: 0.6, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, 5.38);
      tl.fromTo("#s5-p2 svg *", {{ strokeDasharray: 150, strokeDashoffset: 150 }}, {{ strokeDashoffset: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 5.46);
      tl.to("#s5-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[5] - 0.18)});""")

# ---------------------------------------------------------------- S6 · Escríbenos y descubre cuánto podemos prestarte, somos Prestaclick (T6)
# Voz (local): Escríbenos[0.13] y[0.64] descubre[0.71] cuánto[1.13] podemos[1.51] prestarte[1.85] somos[2.61] Prestaclick[3.09]
comp3("s6", D[6], "", f"""
    <div class="cam" id="s6-cam">{vid("s6-v", V(6), D[6])}</div>
    <div class="sombra"></div>
    {ttx("s6-a", "escríbenos y", "descubre", 170, 150)}
    {ttx("s6-b", "cuánto podemos", "prestarte", 170, 150)}
    {ttx("s6-c", "somos", "", 150)}
    <div class="logo-c" id="s6-logo" style="top:240px" data-layout-allow-overlap><div class="in"><img src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"><div class="brillo"></div></div></div>
    <div class="sombrab" id="s6-sb" style="top:1000px"></div>
    <div class="chat" style="top:1200px" data-layout-allow-overlap><div class="in" id="s6-chat">
      <div class="dots" id="s6-dots"><i></i><i></i><i></i></div>
      <div class="ic" id="s6-ic"><svg viewBox="0 0 100 100">{I_CHAT}</svg></div><div class="num" id="s6-num">917 661 758</div></div></div>
    <div class="flash" id="s6-fl"></div>""", f"""
      WHIP(tl, "#s6-cam", "#s6-fl", -1);
      tl.to("#s6-cam", {{ scale: 1.05, duration: {r(D[6] - 0.45)}, ease: "none" }}, 0.45);
      SM(tl, "#s6-a", 0.13); BG(tl, "#s6-a", 0.71, 0.025);
      // escríbenos: burbuja de chat con puntos de escritura y el contacto de la imagen de cierre
      SBIN(tl, "#s6-sb", 0.1);
      tl.fromTo("#s6-chat", {{ opacity: 0, scale: 0.4, transformOrigin: "0% 100%" }}, {{ opacity: 1, scale: 1, duration: 0.42, ease: "back.out(1.6)", immediateRender: false }}, 0.15);
      tl.fromTo(["#s6-ic", "#s6-num"], {{ opacity: 0 }}, {{ opacity: 0, duration: 0.01, immediateRender: true }}, 0);
      tl.fromTo("#s6-dots i", {{ y: 0 }}, {{ keyframes: [{{ y: -16, duration: 0.12 }}, {{ y: 0, duration: 0.12 }}], stagger: 0.08, repeat: 1, immediateRender: false }}, 0.2);
      tl.to("#s6-dots", {{ opacity: 0, duration: 0.12 }}, 0.86);
      tl.to("#s6-ic", {{ opacity: 1, duration: 0.01 }}, 0.9);
      tl.fromTo("#s6-ic", {{ scale: 0, rotate: -90 }}, {{ scale: 1, rotate: 0, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, 0.9);
      tl.to("#s6-num", {{ opacity: 1, duration: 0.01 }}, 0.95);
      tl.fromTo("#s6-num", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.45, ease: "power2.out", immediateRender: false }}, 0.95);
      OUT(tl, "#s6-a", 1.08);
      SM(tl, "#s6-b", 1.13); BG(tl, "#s6-b", 1.85, 0.025);
      OUT(tl, "#s6-b", 2.52);
      // somos Prestaclick: el logo se revela con máscara y brillo
      SM(tl, "#s6-c", 2.61);
      tl.fromTo("#s6-logo .in", {{ opacity: 0, clipPath: "inset(0% 100% 0% 0% round 40px)" }}, {{ opacity: 1, clipPath: "inset(0% 0% 0% 0% round 40px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 3.0);
      tl.fromTo("#s6-logo .brillo", {{ x: 0 }}, {{ x: 900, duration: 0.6, ease: "power2.inOut", immediateRender: false }}, 3.35);
      tl.to("#s6-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[6] - 0.18)});""")

# ---------------------------------------------------------------- S7 · cierre: imagen del cliente (al final de todos los vídeos)
comp("s7", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s7-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}""", """
    <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    <div class="flash" id="s7-fl"></div>""", f"""
      tl.fromTo("#s7-img", {{ scale: 1.06, filter: "blur(7px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s7-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s7-fl", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- index
AUDIO = "assets/audio/mezcla_v002.wav"
NS = len(E)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, NS + 1))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Prestaclick — Cusco, ¿se acerca tu fecha de pago? (vídeo 3, v002)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v002.py -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música (Mixkit 140, bajo la voz) + efectos -->
      <audio id="audio" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok", FIN_VOZ, TOTAL)
