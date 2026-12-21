"""Genera las composiciones HyperFrames del vídeo 2 de Prestaclick: «Cusco, ¿necesitas dinero rápido…?», v003.
v003 (pedido del cliente sobre la v002 aprobada): «en el segundo 3 se muestran unos audífonos; cámbialo por una consola con
el mismo formato de los iconos, pero más dinámica, y que estén segmentados los espacios adecuadamente para todo, según las
animaciones; la persona que habla debe tener un espacio adecuado. Cambia la música de fondo por la que te paso. Entrega en
alta resolución.»
- Audífonos → mando de consola ilustrado con volumen (mismo formato que el celular, la laptop y la cámara: baldosa 3D lima,
  degradados de marca). Es dinámico: al caer vibra (rumble), los botones se encienden uno tras otro, los sticks se mueven y
  la barra de luz late.
- Arco de los cuatro artículos con espacios iguales: baldosas de 180 px, separación de 67 px y márgenes de 80 px a los
  lados (en la v002 iban a 60 px del borde y con huecos distintos); arco simétrico (y 250 los centrales, 360 los de los
  extremos), todo por encima de la cabeza (y ≈ 680) y lejos de las manos.
- Música: «The Mountain – Beach Vibes» (archivo del usuario), en mezcla_v003.py.
v002: en «¿tienes alguno de estos artículos?» el texto pasa abajo (altura del ombligo) y los artículos arriba,
en arco sobre su cabeza, con ilustraciones más realistas (volumen, pantallas, lentes) que flotan y brillan.

Estilo: el del vídeo 1 de Prestaclick (aprobado por el usuario) — Rubik, titulares arriba (frase pequeña + palabra grande),
palabra clave en la caja lima del logo, cursor del isotipo que hace clic, baldosas «3D» azul/lima, lo secundario a la altura
del ombligo con velo azul noche, cortes con zoom que se asienta y destello, sin subtítulos básicos — mezclado con la
referencia 3 del usuario (REFERENCIAS/ref03, Pinterest 1128362881681499150): píldoras de cristal esmerilado, botones 3D
brillantes («Secure / Connected»), escena gráfica con degradado azul y cuadrícula en perspectiva, teléfono 3D, contador.
Voz en off (T4): solo su audio, con la escena gráfica de la ref 3 encima (como T2 en el vídeo 1).
Datos: solo lo que dice la voz (Cusco, hasta dos mil soles) y el contacto de la imagen de cierre del cliente.
Las caras (y≈440–760 en todas las tomas) quedan libres: titulares en y 150–440; lo demás a los lados o desde y≈1080.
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
# v003: mando de consola (sustituye a los audífonos), mismo formato de ilustración con volumen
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


# ---------------------------------------------------------------- S1 · Cusco, ¿necesitas dinero rápido y tienes alguno de estos artículos? (T1)
# Voz (local): Cusco[0.15] ¿necesitas[0.90] dinero[1.27] rápido[1.70] y[2.25] tienes[2.27] alguno[2.61] de[2.93] estos[3.04] artículos[3.37]
comp2("s1", D[1], f"""
    #s1-l2 {{ top: 1435px; }}
    .tw {{ position: absolute; opacity: 0; z-index: 7; }}
    .tile.obj {{ position: relative; left: 0; top: 0; opacity: 1; overflow: hidden; }}
    .tile.obj .brillo {{ position: absolute; top: -40px; left: -120px; width: 70px; height: 300px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); }}""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
    <div class="sombra"></div>
    {glass("s1-loc", I_PIN, "Cusco", 0, 250)}
    {tt("s1-a", "¿necesitas", "dinero", 175, 140, chip="rápido", chsize=112)}
    {tt("s1-b", "¿tienes alguno de", "estos", 1210, 150)}
    <div class="tt" id="s1-l2" data-layout-allow-overlap><div class="bg" style="font-size:118px">{letras("artículos?")}</div></div>
    <div class="sombrab" id="s1-sb" style="top:1080px"></div>
    {objeto("s1-t1", O_CELULAR, 80, 360, size=180)}
    {objeto("s1-t2", O_LAPTOP, 327, 250, size=180, cls="lima")}
    {objeto("s1-t3", O_CONSOLA, 573, 250, size=180, cls="lima")}
    {objeto("s1-t4", O_CAMARA, 820, 360, size=180)}
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo("#s1-cam", {{ scale: 1.0, transformOrigin: "540px 640px" }}, {{ scale: 1.07, duration: {D[1]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s1-fl", {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, 0);
      GLASS(tl, "#s1-loc", 0.12);
      tl.to("#s1-loc", {{ opacity: 0, y: -30, scale: 0.9, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 0.8);
      SM(tl, "#s1-a", 0.88); BG(tl, "#s1-a", 1.25); CHIP(tl, "#s1-a", 1.68, 0.03);
      OUT(tl, "#s1-a", 2.16);
      SBIN(tl, "#s1-sb", 2.2);
      SM(tl, "#s1-b", 2.25); BG(tl, "#s1-b", 3.02, 0.03);
      tl.fromTo("#s1-l2 .c", {{ opacity: 0, y: 40, scale: 1.1, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.34, ease: "back.out(1.3)", stagger: 0.02, immediateRender: false }}, 3.35);
      // v002: los artículos salen desde detrás de su cabeza en abanico y quedan en arco arriba, en espejo;
      // cada uno gira en 3D al caer, lo cruza un brillo y luego flota con su propio vaivén
      [["#s1-t1", 3.37, 420, 280, -10, -1], ["#s1-t2", 3.47, 190, 400, 8, 1], ["#s1-t3", 3.57, -120, 400, -8, -1], ["#s1-t4", 3.67, -350, 280, 10, 1]].forEach(([s, t, dx, dy, rt, k]) => {{
        tl.fromTo(s, {{ opacity: 0, x: dx, y: dy, scale: 0.25, rotate: rt * 3, rotationY: 70 * k }}, {{ opacity: 1, x: 0, y: 0, scale: 1, rotate: rt / 3, rotationY: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, t);
        tl.fromTo(s + " .brillo", {{ x: 0 }}, {{ x: 420, duration: 0.36, ease: "power2.inOut", immediateRender: false }}, t + 0.15);
        tl.fromTo(s + " .tile", {{ y: 0, rotate: 0 }}, {{ y: -14, rotate: 4 * k, duration: {r(D[1])} - t - 0.2, ease: "sine.inOut", immediateRender: false }}, t + 0.2); }});
      // v003: la consola cobra vida: vibra al aterrizar, los botones se encienden uno tras otro, los sticks se mueven y la barra late
      tl.fromTo("#s1-t3 .tile", {{ x: 0 }}, {{ keyframes: [{{ x: -5 }}, {{ x: 5 }}, {{ x: -4 }}, {{ x: 3 }}, {{ x: 0 }}], duration: 0.28, ease: "none", immediateRender: false }}, 4.0);
      tl.fromTo("#s1-t3 .cbt", {{ opacity: 0.35, scale: 0.7, svgOrigin: "73 49" }}, {{ opacity: 1, scale: 1, svgOrigin: "73 49", duration: 0.14, ease: "power2.out", stagger: 0.07, immediateRender: false }}, 3.82);
      tl.fromTo("#s1-t3 .cstk", {{ x: 0, y: 0 }}, {{ keyframes: [{{ x: -2.2, y: -1.5 }}, {{ x: 2, y: 1.2 }}, {{ x: 0, y: 0 }}], duration: 0.42, ease: "sine.inOut", immediateRender: false }}, 3.85);
      tl.fromTo("#s1-t3 .cbar", {{ opacity: 1 }}, {{ opacity: 0.35, duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 3, immediateRender: false }}, 3.9);
      tl.to("#s1-fl", {{ opacity: 0.5, duration: 0.2, ease: "power2.in" }}, {r(D[1] - 0.2)});""")

# ---------------------------------------------------------------- S2 · ahora puedes utilizarlo como garantía para conseguir un préstamo con Prestaclick (T2)
# Voz (local): Ahora[0.15] puedes[0.32] utilizarlo[0.69] como[1.31] garantía[1.52] para[2.02] conseguir[2.21] un[2.66] préstamo[2.78] con[3.26] Prestaclick[3.46]
comp2("s2", D[2], f"""
    #s2-tel {{ left: 340px; top: 1160px; }}""", f"""
    <div class="cam" id="s2-cam">{vid("s2-v", V(2), D[2])}</div>
    <div class="sombra"></div>
    {tt("s2-a", "ahora puedes", "utilizarlo", 210, 140)}
    {tt("s2-b", "como", "", 220, chip="garantía", chsize=140)}
    {tt("s2-c", "para conseguir un", "préstamo", 210, 150)}
    <div class="sombrab" id="s2-sb" style="top:980px"></div>
    {b3("s2-lock", I_CANDADO, "", 395, 1090)}
    {tile("s2-e1", I_ESCUDO, 120, 1140, 170, cls="lima")}
    {tile("s2-e2", I_CELULAR, 790, 1140, 170)}
    <div class="tel" id="s2-tel" data-layout-allow-overlap><div class="isla"></div><div class="pant">
      <img class="iso" src="assets/img/isotipo-prestaclick_transparente.png" alt=""><img class="logo" src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"></div></div>
    <div class="flash" id="s2-fl"></div>""", f"""
      ENTER(tl, "#s2-cam", "#s2-fl", "540px 620px", 1.0);
      tl.to("#s2-cam", {{ scale: 1.07, duration: {r(D[2] - 0.34)}, ease: "none" }}, 0.34);
      SM(tl, "#s2-a", 0.15); BG(tl, "#s2-a", 0.67, 0.03);
      OUT(tl, "#s2-a", 1.24);
      SM(tl, "#s2-b", 1.3); CHIP(tl, "#s2-b", 1.5, 0.03);
      // garantía: candado 3D en el centro y el artículo y el escudo a los lados (espejo)
      SBIN(tl, "#s2-sb", 1.45); B3(tl, "#s2-lock", 1.52);
      TILE(tl, "#s2-e1", 1.62, -12); TILE(tl, "#s2-e2", 1.62, 12);
      OUT(tl, "#s2-b", 1.98);
      tl.to(["#s2-lock", "#s2-e1", "#s2-e2"], {{ opacity: 0, scale: 0.7, filter: "blur(8px)", duration: 0.24, ease: "power2.in", stagger: 0.03, overwrite: "auto" }}, 2.0);
      SM(tl, "#s2-c", 2.02); BG(tl, "#s2-c", 2.76, 0.03);
      // «con Prestaclick»: sube el teléfono 3D con la marca en pantalla
      tl.fromTo("#s2-tel", {{ opacity: 0, y: 700, rotationY: -28, rotationX: 18, transformPerspective: 1400 }},
        {{ opacity: 1, y: 0, rotationY: -10, rotationX: 6, duration: 0.6, ease: "expo.out", immediateRender: false }}, 3.2);
      tl.fromTo("#s2-tel .logo", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)", immediateRender: false }}, 3.46);
      tl.to("#s2-tel", {{ rotationY: 0, y: -16, duration: 0.6, ease: "sine.inOut" }}, 3.8);
      tl.to("#s2-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[2] - 0.18)});""")

# ---------------------------------------------------------------- S3 · y te prestamos hasta dos mil soles sin necesidad de vender tus artículos (T3, plano cercano)
# Voz (local): y[0.13] te[0.16] prestamos[0.23] hasta[0.71] dos mil[1.00] soles[1.78] sin[2.15] necesidad[2.23] de[2.68] vender[2.79] tus[3.14] artículos[3.31]
comp2("s3", D[3], f"""
    #s3-raya {{ position: absolute; left: 300px; top: 305px; width: 480px; height: 18px; border-radius: 9px; background: {LIME}; z-index: 9;
      transform-origin: 0 50%; box-shadow: 0 4px 16px rgba(2,18,66,.45); }}
""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
    <div class="sombra"></div>
    <div class="tt" id="s3-a" style="top:170px;z-index:8" data-layout-allow-overlap><div class="sm">te prestamos hasta</div>
      <div class="chip" style="font-size:150px"><span class="c" id="s3-num">S/ 0</span></div></div>
    {tt("s3-b", "sin necesidad de", "vender", 170, 160)}
    <div id="s3-raya"></div>
    <div class="sombrab" id="s3-sb" style="top:1020px"></div>
    {glass("s3-art", I_CAJA, "tus artículos", 0, 1160)}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, "#s3-cam", "#s3-fl", "540px 560px", 1.0);
      tl.to("#s3-cam", {{ scale: 1.06, duration: {r(D[3] - 0.34)}, ease: "none" }}, 0.34);
      SM(tl, "#s3-a", 0.2);
      // la cifra la dice ella: «hasta dos mil soles» → contador S/ 0 → S/ 2,000
      tl.fromTo("#s3-a .chip", {{ opacity: 0, scaleX: 0, rotate: -5, transformOrigin: "0% 50%" }}, {{ opacity: 1, scaleX: 1, rotate: -2.5, duration: 0.32, ease: "expo.out", immediateRender: false }}, 0.95);
      tl.fromTo("#s3-num", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: false }}, 1.0);
      const NUM = {{ v: 0 }}; const SETN = () => {{ document.querySelector("#s3-num").textContent = "S/ " + Math.round(NUM.v).toLocaleString("en-US"); }};
      SETN();
      tl.fromTo(NUM, {{ v: 0 }}, {{ v: 2000, duration: 0.75, ease: "power3.out", immediateRender: false, onUpdate: SETN }}, 1.02);
      tl.fromTo("#s3-a .chip", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 1.78);
      OUT(tl, "#s3-a", 2.1);
      SM(tl, "#s3-b", 2.15); BG(tl, "#s3-b", 2.77, 0.035);
      tl.fromTo("#s3-raya", {{ scaleX: 0, rotate: -4 }}, {{ scaleX: 1, rotate: -4, duration: 0.28, ease: "power3.out", immediateRender: true }}, 3.05);
      SBIN(tl, "#s3-sb", 3.2); GLASS(tl, "#s3-art", 3.28);
      tl.to("#s3-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[3] - 0.18)});""")

# ---------------------------------------------------------------- S4 · voz en off: ya sea para pagar una cuota, resolver un imprevisto o … dinero extra (escena gráfica de la ref 03)
# Voz (local): Ya[0.13] sea[0.21] para[0.45] pagar[0.83] una[1.15] cuota[1.39] resolver[1.93] un[2.42] imprevisto[2.54] o[3.05] simplemente[3.10] porque[3.73] necesitas[4.07] dinero[4.59] extra[4.97]
comp2("s4", D[4], f"""
    #s4-h1 .sm, #s4-h2 .sm {{ text-shadow: 0 2px 14px rgba(2,8,40,.5); }}
    #s4-h1 .sm {{ font-size: 72px; font-weight: 600; }}""", f"""
    <div class="azul" id="s4-bg" data-layout-allow-occlusion>
      <div class="muro"></div><div class="piso" id="s4-piso"></div>
      <div class="orbe" id="s4-o1" style="left:-120px;top:180px;width:520px;height:520px;background:rgba(222,249,137,.30)"></div>
      <div class="orbe" id="s4-o2" style="left:660px;top:1250px;width:560px;height:560px;background:rgba(202,210,248,.35)"></div>
      <img src="assets/img/isotipo-prestaclick_transparente.png" style="position:absolute;left:560px;top:1380px;width:760px;opacity:.07;filter:brightness(4)" alt="">
    </div>
    {tt("s4-h1", "ya sea para", "", 560)}
    {tt("s4-h2", "o simplemente porque", "necesitas", 450, 130)}
    {pill("s4-p1", I_CALEND, "Pagar una cuota", 770)}
    {pill("s4-p2", I_ALERTA, "Resolver un imprevisto", 960)}
    {pill("s4-p3", I_BILLETE, "Dinero extra", 1190, "top")}
    {cursor("s4-cur", 800, 1260)}
    <div class="flash" id="s4-fl"></div>""", f"""
      tl.fromTo("#s4-bg", {{ scale: 1.08, filter: "blur(8px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s4-fl", {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s4-piso", {{ backgroundPosition: "0px 0px" }}, {{ backgroundPosition: "0px 600px", duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s4-o1", {{ x: 0, y: 0 }}, {{ x: 120, y: 60, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s4-o2", {{ x: 0, y: 0 }}, {{ x: -140, y: -80, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      SM(tl, "#s4-h1", 0.13);
      PILL(tl, "#s4-p1", 0.8); PILL(tl, "#s4-p2", 1.9);
      OUT(tl, "#s4-h1", 2.98);
      tl.to(["#s4-p1", "#s4-p2"], {{ opacity: 0.45, scale: 0.94, duration: 0.35, ease: "power2.out" }}, 3.05);
      SM(tl, "#s4-h2", 3.08); BG(tl, "#s4-h2", 4.05, 0.03);
      PILL(tl, "#s4-p3", 4.57);
      tl.fromTo("#s4-p3", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 5.0);
      CLICK(tl, "#s4-cur", 4.97, 160, 160);
      tl.to("#s4-fl", {{ opacity: 0.5, duration: 0.18, ease: "power2.in" }}, {r(D[4] - 0.18)});""")

# ---------------------------------------------------------------- S5 · rápido, seguro y profesional. ¿Necesitas dinero? Te damos en un click (T5, camina hacia cámara)
# Voz (local): Rápido[0.12] seguro[0.72] y[1.12] profesional[1.20] Necesitas[2.12] dinero[2.75] te[3.38] damos[3.43] en[3.70] un[3.74] click[3.83]
comp2("s5", D[5], "", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", V(5), D[5])}</div>
    <div class="sombra"></div>
    <div class="sombrab" id="s5-sb" style="top:1000px;height:640px"></div>
    {b3("s5-b1", I_RAYO, "Rápido", 55, 1170)}
    {b3("s5-b2", I_ESCUDO, "Seguro", 395, 1170, "lima")}
    {b3("s5-b3", I_MEDALLA, "Profesional", 735, 1170)}
    {tt("s5-a", "¿necesitas", "dinero?", 190, 150)}
    {tt("s5-b", "", "te damos", 230, 150)}
    {tt("s5-c", "", "", 1150, chip="en un click", chsize=118)}
    {cursor("s5-cur", 800, 1250)}
    <div class="flash" id="s5-fl"></div>""", f"""
      ENTER(tl, "#s5-cam", "#s5-fl", "540px 620px", 1.0);
      tl.to("#s5-cam", {{ scale: 1.06, duration: {r(D[5] - 0.34)}, ease: "none" }}, 0.34);
      // rápido · seguro · profesional: tres botones 3D (ref 03), uno por palabra
      SBIN(tl, "#s5-sb", 0.05);
      B3(tl, "#s5-b1", 0.1); B3(tl, "#s5-b2", 0.7); B3(tl, "#s5-b3", 1.18);
      tl.to(["#s5-b1", "#s5-b2", "#s5-b3"], {{ opacity: 0, y: 60, scale: 0.8, filter: "blur(8px)", duration: 0.26, ease: "power2.in", stagger: 0.05, overwrite: "auto" }}, 1.95);
      SBOUT(tl, "#s5-sb", 2.1);
      SM(tl, "#s5-a", 2.1); BG(tl, "#s5-a", 2.73, 0.03);
      OUT(tl, "#s5-a", 3.3);
      BG(tl, "#s5-b", 3.38, 0.03);
      SBIN(tl, "#s5-sb", 3.55); CHIP(tl, "#s5-c", 3.68, 0.03);
      CLICK(tl, "#s5-cur", 3.83);
      tl.to("#s5-fl", {{ opacity: 0.5, duration: 0.2, ease: "power2.in" }}, {r(D[5] - 0.2)});""")

# ---------------------------------------------------------------- S6 · cierre: imagen del cliente (al final de todos los vídeos)
comp("s6", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s6-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}""", """
    <img id="s6-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    <div class="flash" id="s6-fl"></div>""", f"""
      tl.fromTo("#s6-img", {{ scale: 1.06, filter: "blur(7px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s6-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s6-fl", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- index
AUDIO = "assets/audio/mezcla_v003.wav"  # v002 solo cambia la imagen de S1; los efectos siguen en los mismos tiempos
NS = len(E)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, NS + 1))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Prestaclick — Cusco, ¿necesitas dinero rápido? (vídeo 2, v003)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v003.py -->
{scenes}
      <div id="s6" data-composition-id="s6" data-composition-src="compositions/s6.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música (Mixkit 130, bajo la voz) + efectos -->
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
