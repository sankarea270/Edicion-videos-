"""Genera las composiciones HyperFrames del vídeo 5 de Prestaclick: «¿Necesitas un poco de dinero extra?», v001.

Estilo de marca igual que los vídeos 1–4 (Rubik, paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4, titulares arriba con frase
pequeña + palabra grande, caja lima del logo, baldosas 3D, lo secundario a la altura del ombligo con velo azul noche, imagen de
cierre del cliente). La base (estilos, ayudas JS, iconos y artículos 3D) es la misma de los vídeos 3 y 4.
Pedido del usuario: «el trabajo como siempre» → mismo estilo, animaciones, transiciones y efectos de sonido NUEVOS en este vídeo:
retícula de enfoque con acercamiento digital en «tú», billetera que suelta el billete y el «+» con monedas («dinero extra»), nota
adhesiva «PENDIENTE», carrito que entra rodando y recibe las compras, esfera que se llena de líquido lima («liquidez»), escena
clara corporativa con cronómetro que se pulsa en «vale», timbre de recepción que suena en «atención», pegatinas «Rápida» y
«Personalizada», pila de trámites que se lleva el viento («innecesarias») con check, confeti de marca («lo mejor»), balanza que
equilibra el artículo con monedas («cotizar»), celular 3D con señal, cadena que se rompe («sin compromiso»), botón del isotipo que
se expande en el logo, avión de papel con estela y el número de contacto de la imagen de cierre, deslizador sin cifras («cuánto
podemos prestarte»).
Transiciones nuevas: persiana horizontal y vertical, barrido rápido (whip pan) con estelas, cuadrícula de baldosas, giro 3D de
tarjeta y zoom a través del isotipo con iris azul hacia el cierre.
Voz en off (T4: árboles y plaza con el móvil): solo su audio, con la escena gráfica clara encima.
Datos: solo lo que dice la voz y el contacto de la imagen de cierre; sin cifras inventadas. Caras: titulares encima, lo demás desde y≈1000.
Uso (desde 03_escenas/reel): python3 construir_v001.py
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


# ================================================================= vídeo 5: efectos nuevos (ninguno repetido de los vídeos 1–4)
import math
V5 = f"""
    .ttx .sm2 {{ display: block; font-weight: 500; font-size: 54px; line-height: 1.1; opacity: 0; margin-top: 6px;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}
    .tt.navy .sm2 {{ text-shadow: none; }}
    .bgw {{ position: relative; display: inline-block; z-index: 0; }}
    .tw {{ position: absolute; opacity: 0; z-index: 7; }}
    .tile.obj {{ position: relative; left: 0; top: 0; opacity: 1; overflow: hidden; }}
    .tile.obj .brillo {{ position: absolute; top: -40px; left: -120px; width: 70px; height: 300px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); }}
    .mov {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    /* transición 1 · persiana: barras azul y azul noche con filo lima */
    .pers {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }}
    .pers i {{ position: absolute; display: block; }}
    .pers i:nth-child(odd) {{ background: {BLUE}; }} .pers i:nth-child(even) {{ background: {NAVY}; }}
    .pers.h i {{ left: 0; width: 1080px; height: 241px; }} .pers.h.fuera i {{ left: 1100px; }}
    .pers.h i::before {{ content: ""; position: absolute; left: 0; top: 0; width: 16px; height: 100%; background: {LIME}; }}
    .pers.v i {{ top: 0; width: 136px; height: 1920px; }} .pers.v.fuera i {{ top: -1940px; }}
    .pers.v i::before {{ content: ""; position: absolute; left: 0; bottom: 0; width: 100%; height: 16px; background: {LIME}; }}
    /* transición 2 · barrido rápido (whip pan) con estelas */
    .vel {{ position: absolute; inset: 0; z-index: 41; pointer-events: none; opacity: 0; }}
    .vel i {{ position: absolute; display: block; border-radius: 4px; background: linear-gradient(90deg, rgba(202,210,248,0), rgba(255,255,255,.85), rgba(202,210,248,0)); }}
    /* transición 3 · cuadrícula de baldosas crema */
    .cuad {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }}
    .cuad b {{ position: absolute; display: block; width: 182px; height: 182px; }}
    .cuad.fuera b {{ transform: scale(0); }}
    /* transición 5 · zoom a través del isotipo */
    .isoz {{ position: absolute; left: 390px; top: 827px; width: 300px; z-index: 42; opacity: 0; pointer-events: none; }}
    .azulz {{ position: absolute; inset: 0; z-index: 41; background: {BLUE}; opacity: 0; pointer-events: none; }}
    /* S1 · retícula de enfoque */
    .enfoque {{ position: absolute; z-index: 9; opacity: 0; }}
    .enfoque i {{ position: absolute; width: 84px; height: 84px; border: 0 solid {LIME}; filter: drop-shadow(0 3px 8px rgba(2,18,66,.55)); }}
    .enfoque i.a {{ left: 0; top: 0; border-left-width: 12px; border-top-width: 12px; border-top-left-radius: 28px; }}
    .enfoque i.b {{ right: 0; top: 0; border-right-width: 12px; border-top-width: 12px; border-top-right-radius: 28px; }}
    .enfoque i.c {{ left: 0; bottom: 0; border-left-width: 12px; border-bottom-width: 12px; border-bottom-left-radius: 28px; }}
    .enfoque i.d {{ right: 0; bottom: 0; border-right-width: 12px; border-bottom-width: 12px; border-bottom-right-radius: 28px; }}
    /* S1 · billetera */
    .billetera {{ position: absolute; width: 440px; height: 300px; z-index: 9; opacity: 0; }}
    .billetera .tras {{ position: absolute; left: 0; top: 40px; width: 440px; height: 260px; border-radius: 38px; z-index: 1;
      background: linear-gradient(160deg, #22357a, {NAVY}); box-shadow: 0 30px 60px rgba(2,18,66,.45); }}
    .billetera .bil {{ position: absolute; left: 50px; top: 66px; width: 340px; height: 170px; border-radius: 16px; overflow: hidden; z-index: 3;
      box-shadow: 0 -6px 18px rgba(2,18,66,.25); }}
    .billetera .bil svg {{ width: 340px; height: 170px; display: block; }}
    .billetera .frente {{ position: absolute; left: 0; top: 150px; width: 440px; height: 150px; border-radius: 10px 10px 38px 38px; z-index: 4;
      background: linear-gradient(160deg, #3a63ff, {BLUE} 60%, #0020b0); box-shadow: inset 0 6px 0 rgba(255,255,255,.22), 0 -8px 20px rgba(2,18,66,.25); }}
    .billetera .frente::after {{ content: ""; position: absolute; inset: 16px; border: 4px dashed rgba(202,210,248,.55); border-radius: 6px 6px 26px 26px; }}
    .billetera .broche {{ position: absolute; right: 44px; top: 190px; width: 70px; height: 70px; border-radius: 50%; z-index: 5;
      background: radial-gradient(circle at 35% 30%, #f6ffd6, {LIME} 60%, #b9d968); box-shadow: 0 6px 12px rgba(2,18,66,.4); }}
    .billetera .moneda {{ position: absolute; left: 186px; top: 150px; width: 68px; height: 68px; border-radius: 50%; z-index: 2; opacity: 0;
      background: radial-gradient(circle at 35% 30%, #fbffe6, {LIME} 55%, #a9cc4c); box-shadow: inset 0 0 0 7px rgba(2,18,66,.18), 0 8px 14px rgba(2,18,66,.35); }}
    .billetera .mas {{ position: absolute; right: -34px; top: -10px; width: 124px; height: 124px; border-radius: 50%; z-index: 6; opacity: 0;
      background: {LIME}; color: {NAVY}; font-weight: 900; font-size: 104px; line-height: 116px; text-align: center;
      box-shadow: 0 0 0 9px {NAVY}, 0 18px 34px rgba(2,18,66,.45); }}
    /* S2 · nota adhesiva «pendiente» */
    .postit {{ position: absolute; width: 380px; height: 380px; z-index: 9; opacity: 0; }}
    .postit .hoja {{ position: absolute; inset: 0; padding: 78px 44px 0; border-radius: 6px 6px 44px 6px;
      background: linear-gradient(170deg, #f1ffc0 0%, {LIME} 70%, #cbe878 100%); box-shadow: 0 26px 46px rgba(2,18,66,.42); }}
    .postit .hoja .ln {{ display: block; height: 18px; border-radius: 9px; background: rgba(2,18,66,.24); margin-bottom: 28px; }}
    .postit .pin {{ position: absolute; left: 160px; top: -26px; width: 60px; height: 60px; border-radius: 50%; z-index: 2;
      background: radial-gradient(circle at 35% 30%, #5b7bff, {BLUE} 60%, #0a1f8f); box-shadow: 0 8px 14px rgba(2,18,66,.45); }}
    .postit .tag {{ position: absolute; left: 26px; bottom: 44px; height: 84px; padding: 0 26px 0 22px; border-radius: 42px; z-index: 2; opacity: 0;
      background: {NAVY}; color: #fff; font-weight: 800; font-size: 34px; letter-spacing: .05em; display: flex; align-items: center; gap: 14px; white-space: nowrap; }}
    .postit .tag .pts {{ display: flex; gap: 7px; }}
    .postit .tag .pts i {{ display: block; width: 12px; height: 12px; border-radius: 50%; background: {LIME}; }}
    /* S2 · carrito de compras */
    .carro {{ position: absolute; width: 480px; height: 360px; z-index: 9; opacity: 0; }}
    .carro svg.c {{ position: absolute; left: 0; top: 0; width: 480px; height: 360px; z-index: 2; overflow: visible; }}
    .carro .tile {{ z-index: 1; }}
    /* S3 · esfera de liquidez */
    .esfera {{ position: absolute; width: 420px; height: 420px; border-radius: 50%; overflow: hidden; z-index: 9; opacity: 0;
      background: radial-gradient(circle at 35% 30%, rgba(255,255,255,.5), rgba(202,210,248,.28) 45%, rgba(2,18,66,.42) 100%);
      box-shadow: inset 0 0 0 10px rgba(255,255,255,.8), inset 0 -30px 60px rgba(2,18,66,.25), 0 30px 70px rgba(2,18,66,.45); }}
    .esfera .liq {{ position: absolute; left: -420px; top: 0; width: 1260px; height: 620px; transform: translateY(430px); }}
    .esfera .liq svg {{ position: absolute; left: 0; top: 0; width: 1260px; height: 620px; }}
    .esfera .bur {{ position: absolute; border-radius: 50%; border: 4px solid rgba(255,255,255,.85); opacity: 0; z-index: 2; }}
    .esfera .gloss {{ position: absolute; left: 70px; top: 46px; width: 150px; height: 84px; border-radius: 50%; transform: rotate(-28deg); z-index: 3;
      background: radial-gradient(closest-side, rgba(255,255,255,.85), rgba(255,255,255,0)); }}
    .gota {{ position: absolute; width: 34px; height: 46px; border-radius: 50% 50% 50% 50% / 62% 62% 38% 38%; background: {LIME}; opacity: 0; z-index: 10;
      box-shadow: 0 0 12px rgba(222,249,137,.7); }}
    .anillo {{ position: absolute; width: 420px; height: 420px; border-radius: 50%; border: 8px solid {LIME}; opacity: 0; z-index: 8; }}
    /* S4 · fondo claro corporativo */
    .claro {{ position: absolute; inset: 0; overflow: hidden; background: {CREMA}; }}
    .claro .puntos {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(2,18,66,.13) 2px, transparent 2.6px); background-size: 44px 44px; }}
    .claro .orbe {{ position: absolute; border-radius: 50%; filter: blur(90px); }}
    .claro .isoG {{ position: absolute; opacity: .06; }}
    .claro .franja {{ position: absolute; left: -200px; width: 1480px; height: 2px; background: rgba(0,43,232,.12); transform: rotate(-14deg); }}
    /* S4 · cronómetro */
    .crono {{ position: absolute; width: 480px; height: 560px; z-index: 9; opacity: 0; }}
    .crono .boton {{ position: absolute; left: 196px; top: 0; width: 88px; height: 58px; border-radius: 18px; z-index: 1;
      background: linear-gradient(180deg, {LIME}, #b9d968); box-shadow: inset 0 -6px 0 rgba(2,18,66,.25), 0 6px 12px rgba(2,18,66,.3); }}
    .crono .cuello {{ position: absolute; left: 218px; top: 44px; width: 44px; height: 54px; border-radius: 10px; background: {NAVY}; }}
    .crono .caja {{ position: absolute; left: 0; top: 80px; width: 480px; height: 480px; border-radius: 50%;
      background: radial-gradient(circle at 38% 32%, #fff, #eef1ff 60%, #c9d1f6);
      box-shadow: inset 0 0 0 20px {NAVY}, inset 0 0 0 28px #22357a, 0 36px 70px rgba(2,18,66,.32); }}
    .crono .caja svg {{ position: absolute; inset: 0; width: 480px; height: 480px; overflow: visible; }}
    .crono svg.rafaga {{ position: absolute; left: -110px; top: -30px; width: 700px; height: 700px; overflow: visible; z-index: 0; }}
    .crono svg.rafaga line {{ stroke-width: 14; stroke-linecap: round; }}
    /* S4 · timbre de recepción */
    .timbre {{ position: absolute; width: 460px; height: 420px; z-index: 9; opacity: 0; }}
    .timbre svg {{ position: absolute; inset: 0; width: 460px; height: 420px; overflow: visible; }}
    .timbre .ding path {{ fill: none; stroke: {BLUE}; stroke-width: 12; stroke-linecap: round; }}
    .pega {{ position: absolute; height: 120px; padding: 0 44px 0 16px; border-radius: 60px; z-index: 10; opacity: 0;
      background: {NAVY}; color: #fff; font-weight: 800; font-size: 54px; letter-spacing: -0.02em; display: flex; align-items: center; gap: 22px; white-space: nowrap;
      box-shadow: 0 22px 40px rgba(2,18,66,.32), inset 0 3px 0 rgba(255,255,255,.14); }}
    .pega .ic {{ width: 88px; height: 88px; border-radius: 50%; background: {LIME}; flex: none; display: flex; align-items: center; justify-content: center; }}
    .pega .ic svg {{ width: 52px; height: 52px; overflow: visible; }}
    .pega .ic svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    /* S4 · pila de trámites que sale volando */
    .papeles {{ position: absolute; width: 420px; height: 540px; z-index: 9; }}
    .papeles .hj {{ position: absolute; left: 20px; top: 30px; width: 380px; height: 480px; border-radius: 18px; opacity: 0; overflow: hidden;
      background: #fff; box-shadow: 0 18px 36px rgba(2,18,66,.22), inset 0 0 0 2px rgba(202,210,248,.8); padding: 70px 40px 0; }}
    .papeles .hj::before {{ content: ""; position: absolute; left: 0; top: 0; width: 100%; height: 36px; background: {BLUE}; opacity: .9; }}
    .papeles .hj i {{ display: block; height: 16px; border-radius: 8px; background: {LAV}; margin-bottom: 24px; }}
    .papeles .hj .firma {{ position: absolute; right: 40px; bottom: 44px; width: 150px; height: 70px; border-radius: 12px; border: 4px dashed {LAV}; }}
    .papeles .clip {{ position: absolute; left: 270px; top: 14px; width: 40px; height: 90px; border-radius: 20px; border: 8px solid {LIME};
      box-shadow: 0 4px 8px rgba(2,18,66,.25); }}
    svg.viento {{ position: absolute; left: 0; top: 920px; width: 1080px; height: 640px; z-index: 11; overflow: visible; }}
    svg.viento path {{ fill: none; stroke: {BLUE}; stroke-width: 10; stroke-linecap: round; opacity: .55; }}
    .okc {{ position: absolute; width: 300px; height: 300px; border-radius: 50%; z-index: 10; opacity: 0;
      background: radial-gradient(circle at 36% 30%, #f6ffd6, {LIME} 60%, #b9d968); box-shadow: 0 0 0 12px {NAVY}, 0 30px 60px rgba(2,18,66,.3); }}
    .okc svg {{ position: absolute; left: 60px; top: 60px; width: 180px; height: 180px; overflow: visible; }}
    .okc svg path {{ fill: none; stroke: {NAVY}; stroke-width: 24; stroke-linecap: round; stroke-linejoin: round; }}
    .oka {{ position: absolute; width: 300px; height: 300px; border-radius: 50%; border: 8px solid {BLUE}; opacity: 0; z-index: 9; }}
    /* S5 · confeti */
    .conf {{ position: absolute; width: 18px; height: 32px; border-radius: 4px; opacity: 0; z-index: 9; }}
    /* S5 · balanza */
    .balanza {{ position: absolute; width: 560px; height: 460px; z-index: 9; opacity: 0; }}
    .balanza svg {{ position: absolute; inset: 0; width: 560px; height: 460px; overflow: visible; }}
    .okb {{ position: absolute; width: 96px; height: 96px; border-radius: 50%; background: {LIME}; z-index: 10; opacity: 0;
      box-shadow: 0 0 0 7px {NAVY}, 0 12px 24px rgba(2,18,66,.4); }}
    .okb svg {{ position: absolute; left: 20px; top: 20px; width: 56px; height: 56px; overflow: visible; }}
    .okb svg path {{ fill: none; stroke: {NAVY}; stroke-width: 14; stroke-linecap: round; stroke-linejoin: round; }}
    /* S5 · señal del celular */
    svg.senal {{ position: absolute; width: 400px; height: 200px; z-index: 9; overflow: visible; }}
    svg.senal path {{ fill: none; stroke: {LIME}; stroke-width: 16; stroke-linecap: round; filter: drop-shadow(0 3px 8px rgba(2,18,66,.55)); }}
    /* S5 · cadena que se rompe */
    svg.cadena {{ position: absolute; width: 560px; height: 220px; z-index: 9; opacity: 0; overflow: visible; filter: drop-shadow(0 18px 26px rgba(2,18,66,.45)); }}
    .chispa {{ position: absolute; width: 18px; height: 18px; border-radius: 50%; background: {LIME}; opacity: 0; z-index: 10; box-shadow: 0 0 12px rgba(222,249,137,.9); }}
    /* S6 · botón del logo que se expande */
    .blw {{ position: absolute; left: 160px; width: 760px; height: 200px; z-index: 9; opacity: 0; filter: drop-shadow(0 26px 34px rgba(2,18,66,.42)); }}
    .bl {{ position: absolute; inset: 0; border-radius: 100px; overflow: hidden; background: #fff; clip-path: inset(0 280px 0 280px round 100px); }}
    .bl .iso {{ position: absolute; left: 320px; top: 47px; width: 120px; height: 106px; background: url("assets/img/isotipo-prestaclick_transparente.png") center / contain no-repeat; }}
    .bl .logo {{ position: absolute; left: 70px; top: 33px; width: 620px; opacity: 0; }}
    .bl .brillo {{ position: absolute; top: -60px; left: -160px; width: 90px; height: 360px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.95), rgba(255,255,255,0)); }}
    /* S6 · avión de papel con estela y número de contacto (el de la imagen de cierre) */
    svg.estela {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 9; overflow: visible; pointer-events: none; }}
    .avion {{ position: absolute; left: 0; top: 0; width: 150px; height: 96px; margin: -48px 0 0 -75px; z-index: 11; opacity: 0; overflow: visible;
      filter: drop-shadow(0 10px 14px rgba(2,18,66,.45)); }}
    .num {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 10; }}
    .num .in {{ display: flex; align-items: center; gap: 24px; height: 132px; padding: 0 48px 0 20px; border-radius: 66px; opacity: 0;
      background: {LIME}; color: {NAVY}; font-weight: 800; font-size: 68px; letter-spacing: .01em; white-space: nowrap;
      box-shadow: 0 0 0 6px {NAVY}, 0 26px 50px rgba(2,18,66,.45); }}
    .num .ic {{ width: 96px; height: 96px; border-radius: 50%; background: {NAVY}; flex: none; display: flex; align-items: center; justify-content: center; }}
    .num .ic svg {{ width: 60px; height: 60px; overflow: visible; }}
    .num .ic svg * {{ fill: none; stroke: #fff; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    .num .ic svg .lima {{ stroke: {LIME}; }}
    /* S6 · deslizador («cuánto podemos prestarte»), sin cifras */
    .desliz {{ position: absolute; width: 760px; height: 150px; z-index: 9; opacity: 0; }}
    .desliz .pista {{ position: absolute; left: 30px; top: 56px; width: 700px; height: 38px; border-radius: 19px; overflow: hidden;
      background: rgba(202,210,248,.75); box-shadow: inset 0 3px 6px rgba(2,18,66,.25), 0 14px 30px rgba(2,18,66,.35); }}
    .desliz .lleno {{ position: absolute; inset: 0; border-radius: 19px; background: linear-gradient(90deg, #b9dd5a, {LIME}); transform-origin: 0 50%; transform: scaleX(0); }}
    .desliz .mk {{ position: absolute; top: 112px; width: 6px; height: 26px; border-radius: 3px; background: rgba(255,255,255,.85); box-shadow: 0 2px 4px rgba(2,18,66,.4); }}
    .desliz .perilla {{ position: absolute; left: -36px; top: 0; width: 150px; height: 150px; border-radius: 50%; z-index: 2;
      background: radial-gradient(circle at 38% 32%, #fff, #eef1ff 70%, {LAV}); box-shadow: 0 0 0 8px {NAVY}, 0 18px 34px rgba(2,18,66,.45); }}
    .desliz .perilla i {{ position: absolute; left: 33px; top: 38px; width: 84px; height: 75px; background: url("assets/img/isotipo-prestaclick_transparente.png") center / contain no-repeat; }}
    .rip {{ position: absolute; width: 150px; height: 150px; border-radius: 50%; border: 8px solid {LIME}; opacity: 0; z-index: 12; }}"""

JS5 = """
      const SM2 = (tl, sel, t) => tl.fromTo(sel + " .sm2", { opacity: 0, y: 12, filter: "blur(5px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, t);
      const SHAKE = (tl, sel, t) => tl.fromTo(sel, { x: 0 }, { keyframes: [ { x: -12, duration: 0.04 }, { x: 10, duration: 0.04 }, { x: -6, duration: 0.04 }, { x: 0, duration: 0.05 } ], immediateRender: false }, t);
      const HIDE = (tl, sel, len) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: len, duration: 0.01, immediateRender: true }, 0);
      const DRAW = (tl, sel, len, t, d = 0.4, st = 0) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: d, ease: "power2.out", stagger: st, immediateRender: false }, t);
      // persiana horizontal (entran desde la derecha, de abajo arriba; salen por la izquierda)
      const PH_OUT = (tl, sel, t) => tl.fromTo(sel + " i", { x: 0 }, { x: -1100, duration: 0.22, ease: "power3.in", stagger: { each: 0.016, from: "end" }, immediateRender: false }, t);
      const PH_IN = (tl, sel) => tl.fromTo(sel + " i", { x: 0 }, { x: -1100, duration: 0.34, ease: "power3.out", stagger: { each: 0.016, from: "end" }, immediateRender: false }, 0);
      // persiana vertical (columnas que bajan, del borde al centro)
      const PV_OUT = (tl, sel, t) => tl.fromTo(sel + " i", { y: 0 }, { y: 1940, duration: 0.22, ease: "power3.in", stagger: { each: 0.018, from: "edges" }, immediateRender: false }, t);
      const PV_IN = (tl, sel) => tl.fromTo(sel + " i", { y: 0 }, { y: 1940, duration: 0.36, ease: "power3.out", stagger: { each: 0.018, from: "edges" }, immediateRender: false }, 0);
      // barrido rápido (whip pan)
      const WH_OUT = (tl, mov, vel, t) => {
        tl.to(mov, { x: -760, filter: "blur(22px)", duration: 0.22, ease: "power2.in" }, t);
        tl.fromTo(vel, { opacity: 0, x: 200 }, { opacity: 1, x: -260, duration: 0.22, ease: "power2.in", immediateRender: false }, t); };
      const WH_IN = (tl, mov, vel) => {
        tl.fromTo(mov, { x: 760, filter: "blur(22px)" }, { x: 0, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(vel, { opacity: 1, x: 260 }, { opacity: 0, x: -120, duration: 0.3, ease: "power2.out", immediateRender: false }, 0); };
      // cuadrícula: cubre de abajo arriba, descubre de arriba abajo
      const CU_OUT = (tl, sel, t) => tl.fromTo(sel + " b", { scale: 0, rotate: 45 }, { scale: 1, rotate: 0, duration: 0.2, ease: "power2.out", stagger: { grid: [11, 6], from: "end", axis: "y", amount: 0.2 }, immediateRender: false }, t);
      const CU_IN = (tl, sel) => tl.fromTo(sel + " b", { scale: 1, rotate: 0 }, { scale: 0, rotate: -45, duration: 0.24, ease: "power2.in", stagger: { grid: [11, 6], from: "start", axis: "y", amount: 0.24 }, immediateRender: false }, 0);
      // giro 3D de tarjeta
      const FL_OUT = (tl, mov, t) => tl.to(mov, { rotationY: 88, scale: 0.86, transformPerspective: 1600, transformOrigin: "50% 50%", duration: 0.3, ease: "power2.in" }, t);
      const FL_IN = (tl, mov) => tl.fromTo(mov, { rotationY: -88, scale: 0.86, transformPerspective: 1600, transformOrigin: "50% 50%" }, { rotationY: 0, scale: 1, duration: 0.5, ease: "expo.out", immediateRender: false }, 0);
      const FLASH = (tl, sel, o = 0.35) => tl.fromTo(sel, { opacity: o }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0);
      // pegatina que se estampa
      const PEGA = (tl, sel, t, r) => tl.fromTo(sel, { opacity: 0, scale: 1.8, rotate: r * 4 }, { opacity: 1, scale: 1, rotate: r, duration: 0.2, ease: "power3.in", immediateRender: false }, t);"""


def comp5(cid, dur, css, body, js):
    comp(cid, dur, REF3 + "\n" + V5 + "\n" + css, body, JS_REF3 + "\n" + JS5 + "\n" + js)


def ttx(id_, sm, bg, top, size=150, sm2=None, cls="", z=8):
    """Titular de la ref 01 con segunda frase pequeña debajo (sm2)."""
    sm_h = f'<div class="sm">{sm}</div>' if sm else ""
    bg_h = f'<div class="bg" style="font-size:{size}px"><span class="bgw">{letras(bg)}</span></div>' if bg else ""
    s2 = f'<div class="sm2">{sm2}</div>' if sm2 else ""
    return (f'<div class="tt ttx {cls}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>{sm_h}{bg_h}{s2}</div>')


def pers(id_, cls, vertical=False):
    if vertical:
        barras = "".join(f'<i style="left:{k * 135}px" data-layout-allow-overflow></i>' for k in range(8))
        return f'<div class="pers v {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>{barras}</div>'
    barras = "".join(f'<i style="top:{k * 240}px" data-layout-allow-overflow></i>' for k in range(8))
    return f'<div class="pers h {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>{barras}</div>'


# estelas del barrido (posiciones fijas, deterministas)
ESTELAS = [(40, 180, 620, 6), (300, 420, 480, 4), (-80, 660, 760, 8), (420, 860, 560, 5), (120, 1080, 700, 7), (520, 1290, 440, 4),
           (-40, 1460, 640, 6), (360, 1660, 520, 5), (60, 1830, 600, 4), (600, 560, 380, 3), (640, 1520, 360, 3)]
def vel(id_):
    return (f'<div class="vel" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>'
            + "".join(f'<i style="left:{x}px;top:{y}px;width:{w}px;height:{h}px"></i>' for x, y, w, h in ESTELAS) + "</div>")


def cuad(id_, cls):
    b = ""
    for fi in range(11):
        for co in range(6):
            col = LIME if (fi * 5 + co * 3) % 13 == 0 else (LAV if (fi * 7 + co * 2) % 5 == 0 else CREMA)
            b += f'<b style="left:{co * 180}px;top:{fi * 180}px;background:{col}"></b>'
    return f'<div class="cuad {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>{b}</div>'


ISO = "assets/img/isotipo-prestaclick_transparente.png"
I_PERSONA = '<circle cx="50" cy="30" r="17"/><path d="M16 90 C16 64 32 54 50 54 C68 54 84 64 84 90"/>'
I_CHECK = '<path d="M20 52 L42 72 L80 30"/>'
BILL_DEFS = ('<defs><linearGradient id="gBill" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4ffd0"/>'
             '<stop offset=".55" stop-color="#DEF989"/><stop offset="1" stop-color="#b8d95f"/></linearGradient></defs>')
BILL = (BILL_DEFS + '<rect x="0" y="0" width="600" height="300" fill="url(#gBill)"/>'
        '<rect x="22" y="22" width="556" height="256" rx="18" fill="none" stroke="#021242" stroke-opacity=".28" stroke-width="5"/>'
        '<circle cx="300" cy="150" r="80" fill="#021242" fill-opacity=".08" stroke="#021242" stroke-opacity=".4" stroke-width="7"/>'
        '<circle cx="300" cy="150" r="46" fill="none" stroke="#002BE8" stroke-width="8"/>'
        '<circle cx="82" cy="82" r="20" fill="#002BE8" fill-opacity=".85"/><circle cx="518" cy="218" r="20" fill="#002BE8" fill-opacity=".85"/>'
        '<rect x="60" y="208" width="140" height="16" rx="8" fill="#021242" fill-opacity=".3"/>'
        '<rect x="400" y="76" width="140" height="16" rx="8" fill="#021242" fill-opacity=".3"/>'
        '<path d="M40 40 L130 40 L40 130 Z" fill="#ffffff" fill-opacity=".25"/>')

# ---------------------------------------------------------------- S1 · ¡Oye, tú! ¿Necesitas un poco de dinero extra? (T1, plano completo)
# Voz (local, comprobada con la energía): Oye[0.08] tú[0.42] ¿necesitas[0.82] un[1.16] poco[1.28] de[1.54] dinero[1.60] extra[2.02]
#   (fin de «extra?» 2,54 s). En «tú» el plano completo pasa a acercamiento digital (cara en x≈540, y≈700).
monedas = "".join(f'<div class="moneda" id="s1-m{k}"></div>' for k in range(3))
comp5("s1", D[1], f"""
    #s1-enf {{ left: 368px; top: 540px; width: 344px; height: 380px; }}
    #s1-bil {{ left: 320px; top: 1150px; }}""", f"""
    <div class="mov" id="s1-mov">
      <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
      <div class="sombra"></div>
      {tt("s1-a", "¡oye,", "tú!", 160, 210)}
      {tt("s1-b", "¿necesitas un poco de", "dinero", 130, 150, chip="extra?", chsize=112)}
      <div class="enfoque" id="s1-enf" data-layout-allow-overlap><i class="a"></i><i class="b"></i><i class="c"></i><i class="d"></i></div>
      <div class="sombrab" id="s1-sb" style="top:1000px"></div>
      <div class="billetera" id="s1-bil" data-layout-allow-overlap><div class="tras"></div>{monedas}
        <div class="bil" id="s1-bill"><svg viewBox="0 0 600 300">{BILL}</svg></div><div class="frente"></div><div class="broche"></div>
        <div class="mas" id="s1-mas">+</div></div>
    </div>
    {pers("s1-p", "fuera")}
    <div class="flash" id="s1-fl"></div>""", f"""
      // apertura: el plano se asienta con un destello
      tl.fromTo("#s1-cam", {{ scale: 1.08, filter: "blur(8px)", transformOrigin: "540px 700px" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }}, 0);
      FLASH(tl, "#s1-fl", 0.5);
      // «tú»: acercamiento digital y la retícula de enfoque se cierra sobre ella (sin tapar la cara)
      SM(tl, "#s1-a", 0.06); BG(tl, "#s1-a", 0.42, 0.04);
      tl.to("#s1-cam", {{ scale: 1.3, duration: 0.32, ease: "expo.out" }}, 0.42);
      tl.to("#s1-cam", {{ scale: 1.36, duration: {r(D[1] - 0.74)}, ease: "none" }}, 0.74);
      tl.fromTo("#s1-enf", {{ opacity: 0, scale: 1.9 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "expo.out", immediateRender: false }}, 0.40);
      tl.fromTo("#s1-enf", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.08, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 0.68);
      tl.to("#s1-enf", {{ opacity: 0, scale: 0.92, duration: 0.2, ease: "power2.in" }}, 0.86);
      OUT(tl, "#s1-a", 0.74);
      // ¿necesitas un poco de dinero extra?: la billetera llega, sale el billete («dinero») y aparece el «+» con monedas («extra»)
      SM(tl, "#s1-b", 0.88); BG(tl, "#s1-b", 1.60, 0.03); CHIP(tl, "#s1-b", 2.02);
      SBIN(tl, "#s1-sb", 1.0);
      tl.fromTo("#s1-bil", {{ opacity: 0, y: 90, scale: 0.8, rotate: -8 }}, {{ opacity: 1, y: 0, scale: 1, rotate: -3, duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, 1.08);
      tl.fromTo("#s1-bill", {{ y: 70, rotate: 0 }}, {{ y: -150, rotate: -5, duration: 0.42, ease: "back.out(1.4)", immediateRender: false }}, 1.60);
      tl.fromTo("#s1-bil", {{ scaleY: 1 }}, {{ scaleY: 0.95, duration: 0.07, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 1.60);
      tl.fromTo("#s1-mas", {{ opacity: 0, scale: 0, rotate: -40 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.34, ease: "back.out(2.2)", immediateRender: false }}, 2.02);
      [[-190, -250, -30], [10, -320, 20], [190, -230, 40]].forEach((m, k) => {{
        tl.fromTo("#s1-m" + k, {{ opacity: 0, x: 0, y: 0, rotate: 0 }}, {{ opacity: 1, x: m[0], y: m[1], rotate: m[2], duration: 0.4, ease: "power3.out", immediateRender: false }}, 2.06 + k * 0.05);
        tl.to("#s1-m" + k, {{ y: m[1] + 70, opacity: 0, duration: 0.28, ease: "power2.in" }}, 2.48 + k * 0.05); }});
      PH_OUT(tl, "#s1-p", {r(D[1] - 0.34)});""")

# ---------------------------------------------------------------- S2 · Tal vez tienes un gasto pendiente, ¿necesitas hacer una compra? (T2, plano medio)
# Voz (local): Tal[0.08] vez[0.13] tienes[0.34] un[0.59] gasto[0.62] pendiente[0.96] ¿necesitas[1.38] hacer[2.04] una[2.30]
#   compra[2.44] (fin 2,86). Cara en y≈450: titulares por encima de y≈330.
carro = ('<svg class="c" viewBox="0 0 480 360">'
         '<path d="M8 40 L76 40 L118 250 L410 250" fill="none" stroke="#021242" stroke-width="18" stroke-linecap="round" stroke-linejoin="round"/>'
         '<rect x="0" y="24" width="64" height="32" rx="16" fill="#DEF989" stroke="#021242" stroke-width="5"/>'
         '<path d="M92 92 L456 92 L420 222 L120 222 Z" fill="#ffffff" fill-opacity=".92" stroke="#021242" stroke-width="12" stroke-linejoin="round"/>'
         '<path d="M180 92 L190 222 M270 92 L272 222 M360 92 L352 222 M104 150 L440 150" stroke="#CAD2F8" stroke-width="8"/>'
         '<path d="M100 104 L200 104 L120 200 Z" fill="#ffffff" fill-opacity=".6"/>'
         '<g id="s2-r1"><circle cx="150" cy="300" r="34" fill="#021242"/><circle cx="150" cy="300" r="13" fill="#DEF989"/>'
         '<path d="M150 272 L150 286 M150 314 L150 328" stroke="#CAD2F8" stroke-width="6" stroke-linecap="round"/></g>'
         '<g id="s2-r2"><circle cx="380" cy="300" r="34" fill="#021242"/><circle cx="380" cy="300" r="13" fill="#DEF989"/>'
         '<path d="M380 272 L380 286 M380 314 L380 328" stroke="#CAD2F8" stroke-width="6" stroke-linecap="round"/></g></svg>')
comp5("s2", D[2], f"""
    #s2-post {{ left: 350px; top: 1090px; }}
    #s2-car {{ left: 300px; top: 1110px; }}""", f"""
    <div class="mov" id="s2-mov">
      <div class="cam" id="s2-cam">{vid("s2-v", V(2), D[2])}</div>
      <div class="sombra"></div>
      {tt("s2-a", "tal vez tienes un", "gasto", 96, 160)}
      {tt("s2-b", "¿necesitas hacer una", "compra?", 96, 150)}
      <div class="sombrab" id="s2-sb" style="top:980px"></div>
      <div class="postit" id="s2-post" data-layout-allow-overlap><div class="pin"></div><div class="hoja">
        <i class="ln" style="width:86%"></i><i class="ln" style="width:62%"></i><i class="ln" style="width:74%"></i></div>
        <div class="tag" id="s2-tag"><span class="pts"><i></i><i></i><i></i></span>PENDIENTE</div></div>
      <div class="carro" id="s2-car" data-layout-allow-overlap>{carro}
        {tile("s2-t1", I_BOLSA, 130, -20, 150)}{tile("s2-t2", I_CAJA, 262, -8, 136, "lima")}</div>
    </div>
    {vel("s2-vel")}
    {pers("s2-p", "cubre")}
    <div class="flash" id="s2-fl"></div>""", f"""
      PH_IN(tl, "#s2-p"); FLASH(tl, "#s2-fl", 0.3);
      tl.fromTo("#s2-cam", {{ scale: 1.06, transformOrigin: "540px 520px" }}, {{ scale: 1.12, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      // tal vez tienes un gasto pendiente: la nota adhesiva se pega («gasto») y se marca «PENDIENTE»
      SM(tl, "#s2-a", 0.08); BG(tl, "#s2-a", 0.62, 0.035);
      SBIN(tl, "#s2-sb", 0.5);
      tl.fromTo("#s2-post", {{ opacity: 0, scale: 1.6, rotate: 10, y: -80 }}, {{ opacity: 1, scale: 1, rotate: -5, y: 0, duration: 0.18, ease: "power3.in", immediateRender: false }}, 0.56);
      SHAKE(tl, "#s2-post", 0.74);
      tl.fromTo("#s2-post .ln", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.3, ease: "power2.out", stagger: 0.06, immediateRender: true }}, 0.76);
      tl.fromTo("#s2-tag", {{ opacity: 0, scale: 0.5, x: -20 }}, {{ opacity: 1, scale: 1, x: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, 0.96);
      tl.fromTo("#s2-tag .pts i", {{ y: 0 }}, {{ y: -10, duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 3, stagger: 0.06, immediateRender: false }}, 1.0);
      OUT(tl, "#s2-a", 1.22);
      tl.to("#s2-post", {{ opacity: 0, y: 240, rotate: -28, duration: 0.3, ease: "power2.in" }}, 1.24);
      // ¿necesitas hacer una compra?: el carrito entra rodando y caen las compras
      SM(tl, "#s2-b", 1.38); BG(tl, "#s2-b", 2.44, 0.035);
      tl.fromTo("#s2-car", {{ opacity: 0, x: -860 }}, {{ opacity: 1, x: 0, duration: 0.6, ease: "expo.out", immediateRender: false }}, 1.9);
      tl.fromTo(["#s2-r1", "#s2-r2"], {{ rotation: -1080 }}, {{ rotation: 0, transformOrigin: "50% 50%", duration: 0.6, ease: "expo.out", immediateRender: false }}, 1.9);
      tl.fromTo("#s2-car", {{ rotate: 0 }}, {{ keyframes: [ {{ rotate: 4, duration: 0.08 }}, {{ rotate: -2, duration: 0.08 }}, {{ rotate: 0, duration: 0.1 }} ], immediateRender: false }}, 2.16);
      tl.fromTo("#s2-t1", {{ opacity: 0, y: -640, rotate: -30 }}, {{ opacity: 1, y: 0, rotate: -8, duration: 0.24, ease: "power2.in", immediateRender: false }}, 2.36);
      tl.fromTo("#s2-t2", {{ opacity: 0, y: -640, rotate: 30 }}, {{ opacity: 1, y: 0, rotate: 10, duration: 0.24, ease: "power2.in", immediateRender: false }}, 2.48);
      tl.fromTo("#s2-car svg.c", {{ y: 0 }}, {{ y: 10, duration: 0.07, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 2.6);
      tl.fromTo("#s2-car svg.c", {{ y: 0 }}, {{ y: 8, duration: 0.07, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 2.76);
      WH_OUT(tl, "#s2-mov", "#s2-vel", {r(D[2] - 0.22)});""")

# ---------------------------------------------------------------- S3 · ¿O simplemente necesitas liquidez? (T3, plano medio)
# Voz (local): ¿o[0.04] simplemente[0.08] necesitas[0.79] liquidez[1.40] (fin 1,80). Cara en y≈500.
ola = "M0 40 Q105 0 210 40 T420 40 T630 40 T840 40 T1050 40 T1260 40 L1260 620 L0 620 Z"
BUR = [(110, 360, 26), (200, 380, 18), (280, 350, 30), (160, 390, 16), (320, 385, 20), (240, 400, 24)]
burbujas = "".join(f'<div class="bur" id="s3-b{k}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px"></div>' for k, (x, y, s) in enumerate(BUR))
GOTAS = [(-210, -250, -40), (-120, -330, -20), (-30, -380, -5), (60, -360, 10), (150, -310, 25), (230, -230, 45), (0, -300, 0)]
gotas = "".join(f'<div class="gota" id="s3-g{k}" style="left:523px;top:1100px"></div>' for k in range(len(GOTAS)))
comp5("s3", D[3], f"""
    #s3-esf {{ left: 330px; top: 1080px; }}
    #s3-ani {{ left: 330px; top: 1080px; }}""", f"""
    <div class="mov" id="s3-mov">
      <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
      <div class="sombra"></div>
      {tt("s3-a", "¿o simplemente necesitas", "liquidez?", 100, 150)}
      <div class="sombrab" id="s3-sb" style="top:990px"></div>
      <div class="anillo" id="s3-ani" data-layout-allow-overlap></div>
      <div class="esfera" id="s3-esf" data-layout-allow-overlap>
        <div class="liq" id="s3-liq" data-layout-allow-overflow><svg viewBox="0 0 1260 620" id="s3-w2" style="top:-14px" data-layout-allow-overflow><path d="{ola}" fill="#DEF989" fill-opacity=".45"/></svg>
          <svg viewBox="0 0 1260 620" id="s3-w1" data-layout-allow-overflow><defs><linearGradient id="gLiq" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaffb0"/>
          <stop offset=".35" stop-color="#DEF989"/><stop offset="1" stop-color="#9fc94a"/></linearGradient></defs><path d="{ola}" fill="url(#gLiq)"/></svg></div>
        {burbujas}<div class="gloss"></div></div>
      {gotas}
    </div>
    {vel("s3-vel")}
    {cuad("s3-q", "fuera")}
    <div class="flash" id="s3-fl"></div>""", f"""
      WH_IN(tl, "#s3-mov", "#s3-vel"); FLASH(tl, "#s3-fl", 0.25);
      tl.fromTo("#s3-cam", {{ scale: 1.02, transformOrigin: "540px 560px" }}, {{ scale: 1.08, duration: {D[3]}, ease: "none", immediateRender: false }}, 0);
      // ¿o simplemente necesitas liquidez?: la esfera se llena de líquido lima y en «liquidez» rebosa
      SM(tl, "#s3-a", 0.06); BG(tl, "#s3-a", 1.40, 0.03);
      SBIN(tl, "#s3-sb", 0.2);
      tl.fromTo("#s3-esf", {{ opacity: 0, scale: 0.6, y: 60 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 0.22);
      tl.fromTo("#s3-w1", {{ x: 0 }}, {{ x: -420, duration: 0.8, ease: "none", repeat: 2, immediateRender: false }}, 0);
      tl.fromTo("#s3-w2", {{ x: -420 }}, {{ x: 0, duration: 1.1, ease: "none", repeat: 1, immediateRender: false }}, 0);
      tl.fromTo("#s3-liq", {{ y: 430 }}, {{ y: 250, duration: 1.0, ease: "power1.inOut", immediateRender: false }}, 0.4);
      tl.to("#s3-liq", {{ y: 96, duration: 0.42, ease: "back.out(1.8)" }}, 1.40);
      for (let k = 0; k < {len(BUR)}; k++) {{
        tl.fromTo("#s3-b" + k, {{ opacity: 0, y: 0 }}, {{ keyframes: [ {{ opacity: 0.9, y: -110, duration: 0.3, ease: "none" }}, {{ opacity: 0, y: -200, duration: 0.3, ease: "none" }} ], immediateRender: false }}, 0.6 + k * 0.12); }}
      const GOTAS = {json.dumps(GOTAS)};
      GOTAS.forEach((g, k) => {{
        tl.fromTo("#s3-g" + k, {{ opacity: 0, x: 0, y: 0, rotate: g[2], scale: 0.6 }}, {{ opacity: 1, x: g[0], y: g[1], scale: 1, duration: 0.3, ease: "power3.out", immediateRender: false }}, 1.42 + (k % 3) * 0.02);
        tl.to("#s3-g" + k, {{ y: g[1] + 160, opacity: 0, duration: 0.28, ease: "power2.in" }}, 1.74 + (k % 3) * 0.02); }});
      tl.fromTo("#s3-ani", {{ opacity: 1, scale: 1 }}, {{ opacity: 0, scale: 1.32, duration: 0.5, ease: "power2.out", immediateRender: false }}, 1.42);
      CU_OUT(tl, "#s3-q", {r(D[3] - 0.42)});""")

# ---------------------------------------------------------------- S4 · Porque sabemos que tu tiempo vale, te ofrecemos una atención rápida,
#   personalizada y sin complicaciones innecesarias. (T4 en off: solo su audio, con escena gráfica clara)
# Voz (local, energía): Porque[0.06] sabemos[0.44] que[0.93] tu[1.14] tiempo[1.24] vale[1.70] te[2.13] ofrecemos[2.24] una[2.74]
#   atención[2.91] rápida[3.46] personalizada[3.92] y sin[4.62] complicaciones[4.90] innecesarias[5.66] (fin 6,38)
ticks = "".join(
    f'<line x1="{240 + 150 * math.cos(math.radians(k * 30)):.1f}" y1="{240 + 150 * math.sin(math.radians(k * 30)):.1f}" '
    f'x2="{240 + 170 * math.cos(math.radians(k * 30)):.1f}" y2="{240 + 170 * math.sin(math.radians(k * 30)):.1f}" '
    f'stroke="#021242" stroke-opacity=".4" stroke-width="7" stroke-linecap="round"/>' for k in range(12))
rafaga = "".join(
    f'<line x1="{350 + 285 * math.cos(math.radians(k * 36 - 72)):.1f}" y1="{350 + 285 * math.sin(math.radians(k * 36 - 72)):.1f}" '
    f'x2="{350 + 335 * math.cos(math.radians(k * 36 - 72)):.1f}" y2="{350 + 335 * math.sin(math.radians(k * 36 - 72)):.1f}" '
    f'stroke="{LIME if k % 2 else BLUE}"/>' for k in range(10))
ding = "".join(
    f'<path d="M{230 + 62 * math.cos(math.radians(a)):.1f} {96 + 62 * math.sin(math.radians(a)):.1f} '
    f'L{230 + 104 * math.cos(math.radians(a)):.1f} {96 + 104 * math.sin(math.radians(a)):.1f}"/>' for a in (-160, -125, -90, -55, -20))
timbre = ('<svg viewBox="0 0 460 420"><defs><linearGradient id="gDome" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/>'
          '<stop offset=".6" stop-color="#e6eaff"/><stop offset="1" stop-color="#aab6ee"/></linearGradient></defs>'
          f'<g class="ding" id="s4-ding">{ding}</g>'
          '<g id="s4-perno"><rect x="221" y="104" width="18" height="46" rx="6" fill="#021242"/>'
          '<ellipse cx="230" cy="102" rx="46" ry="17" fill="#DEF989" stroke="#021242" stroke-width="6"/></g>'
          '<path d="M50 330 A180 180 0 0 1 410 330 Z" fill="url(#gDome)" stroke="#021242" stroke-width="8"/>'
          '<path d="M112 262 A126 126 0 0 1 196 186" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round" stroke-opacity=".85"/>'
          '<rect x="36" y="320" width="388" height="26" rx="13" fill="#22357a"/>'
          '<rect x="16" y="340" width="428" height="66" rx="24" fill="#021242"/>'
          '<rect x="40" y="356" width="160" height="12" rx="6" fill="#CAD2F8" fill-opacity=".35"/></svg>')
def pega(id_, icon, txt, x, y):
    return (f'<div class="pega" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap>'
            f'<div class="ic"><svg viewBox="0 0 100 100">{icon}</svg></div>{txt}</div>')
H = [[-26, 26, -9], [22, 14, 6], [-14, 2, -4], [26, -10, 8], [0, -22, -2]]
hojas = "".join(f'<div class="hj" id="s4-h{k}"><i style="width:72%"></i><i style="width:90%"></i><i style="width:58%"></i><i style="width:80%"></i>'
                f'<i style="width:46%"></i><div class="firma"></div>{"<div class=clip></div>" if k == 4 else ""}</div>' for k in range(5))
viento = ('<svg class="viento" id="s4-vie" viewBox="0 0 1080 640" data-layout-allow-overlap data-layout-allow-overflow>'
          '<path d="M-40 200 C200 120 380 300 620 200 S960 120 1120 180"/>'
          '<path d="M-60 330 C240 260 420 420 700 330 S980 260 1140 320"/>'
          '<path d="M-40 460 C180 400 360 540 600 460 S900 400 1120 450"/></svg>')
comp5("s4", D[4], f"""
    #s4-cro {{ left: 300px; top: 820px; }}
    #s4-tim {{ left: 310px; top: 840px; }}
    #s4-pap {{ left: 330px; top: 940px; }}
    #s4-ok {{ left: 390px; top: 1060px; }}
    #s4-oka {{ left: 390px; top: 1060px; }}""", f"""
    <div class="mov" id="s4-mov">
      <div class="claro" id="s4-bg" data-layout-allow-occlusion>
        <div class="puntos"></div>
        <div class="orbe" id="s4-o1" data-layout-allow-overflow style="left:-260px;top:-160px;width:820px;height:820px;background:rgba(202,210,248,.9)"></div>
        <div class="orbe" id="s4-o2" data-layout-allow-overflow style="left:520px;top:1240px;width:760px;height:760px;background:rgba(222,249,137,.75)"></div>
        <div class="franja" style="top:620px" data-layout-allow-overflow></div><div class="franja" style="top:1580px" data-layout-allow-overflow></div>
        <img class="isoG" id="s4-isoG" src="{ISO}" alt="" style="left:560px;top:1380px;width:640px">
      </div>
      {tt("s4-a", "porque sabemos que tu", "tiempo", 150, 170, chip="vale", chsize=130, cls="navy blue")}
      {tt("s4-b", "te ofrecemos una", "atención", 150, 160, cls="navy blue")}
      {ttx("s4-c", "y sin", "complicaciones", 150, 96, sm2="innecesarias", cls="navy blue")}
      <div class="crono" id="s4-cro" data-layout-allow-overlap><svg class="rafaga" id="s4-raf" viewBox="0 0 700 700">{rafaga}</svg>
        <div class="boton" id="s4-bot"></div><div class="cuello"></div>
        <div class="caja"><svg viewBox="0 0 480 480">{ticks}
          <circle cx="240" cy="240" r="118" fill="none" stroke="#CAD2F8" stroke-width="22"/>
          <circle id="s4-arc" cx="240" cy="240" r="118" fill="none" stroke="#DEF989" stroke-width="22" stroke-linecap="round" transform="rotate(-90 240 240)" style="stroke-dasharray:742;stroke-dashoffset:742"/>
          <g id="s4-agu"><path d="M233 256 L240 96 L247 256 Z" fill="#021242"/></g>
          <circle cx="240" cy="240" r="24" fill="#021242"/><circle cx="240" cy="240" r="10" fill="#DEF989"/></svg></div></div>
      <div class="timbre" id="s4-tim" data-layout-allow-overlap>{timbre}</div>
      {pega("s4-r", I_RAYO, "Rápida", 110, 1320)}
      {pega("s4-pe", I_PERSONA, "Personalizada", 370, 1480)}
      <div class="papeles" id="s4-pap" data-layout-allow-overlap>{hojas}</div>
      {viento}
      <div class="oka" id="s4-oka" data-layout-allow-overlap></div>
      <div class="okc" id="s4-ok" data-layout-allow-overlap><svg viewBox="0 0 100 100"><path d="M18 52 L42 74 L84 28"/></svg></div>
    </div>
    {cuad("s4-q", "cubre")}""", f"""
      CU_IN(tl, "#s4-q");
      // fondo claro que respira
      tl.fromTo("#s4-o1", {{ x: 0, y: 0 }}, {{ x: 120, y: 80, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s4-o2", {{ x: 0, y: 0 }}, {{ x: -100, y: -120, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s4-isoG", {{ rotate: -12, scale: 1 }}, {{ rotate: -6, scale: 1.08, duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      // porque sabemos que tu tiempo vale: el cronómetro corre en «tiempo» y se pulsa en «vale»
      SM(tl, "#s4-a", 0.14); BG(tl, "#s4-a", 1.24, 0.035); CHIP(tl, "#s4-a", 1.70);
      tl.fromTo("#s4-cro", {{ opacity: 0, y: 140, scale: 0.7, rotate: -16 }}, {{ opacity: 1, y: 0, scale: 1, rotate: 0, duration: 0.55, ease: "back.out(1.5)", immediateRender: false }}, 0.44);
      tl.fromTo("#s4-arc", {{ strokeDashoffset: 742 }}, {{ strokeDashoffset: 124, duration: 0.44, ease: "power2.inOut", immediateRender: false }}, 1.24);
      tl.fromTo("#s4-agu", {{ rotation: 0 }}, {{ rotation: 300, svgOrigin: "240 240", duration: 0.44, ease: "power2.inOut", immediateRender: false }}, 1.24);
      tl.fromTo("#s4-bot", {{ y: 0 }}, {{ y: 16, duration: 0.06, yoyo: true, repeat: 1, ease: "power2.in", immediateRender: false }}, 1.66);
      tl.fromTo("#s4-cro .caja", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 1.70);
      HIDE(tl, "#s4-raf line", 60); DRAW(tl, "#s4-raf line", 60, 1.70, 0.18);
      tl.fromTo("#s4-raf", {{ opacity: 1, scale: 0.92 }}, {{ opacity: 0, scale: 1.14, duration: 0.32, ease: "power2.out", immediateRender: false }}, 1.86);
      OUT(tl, "#s4-a", 2.12);
      tl.to("#s4-cro", {{ opacity: 0, scale: 0.6, y: -60, filter: "blur(6px)", duration: 0.24, ease: "power2.in" }}, 2.10);
      // te ofrecemos una atención: el timbre de recepción cae y suena en «atención»
      SM(tl, "#s4-b", 2.26); BG(tl, "#s4-b", 2.91, 0.03);
      tl.fromTo("#s4-tim", {{ opacity: 0, y: -420 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "bounce.out", immediateRender: false }}, 2.34);
      tl.fromTo("#s4-perno", {{ y: 0 }}, {{ y: 16, duration: 0.05, yoyo: true, repeat: 1, ease: "power2.in", immediateRender: false }}, 2.86);
      HIDE(tl, "#s4-ding path", 50); DRAW(tl, "#s4-ding path", 50, 2.92, 0.18, 0.02);
      tl.fromTo("#s4-ding", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 3.2);
      tl.fromTo("#s4-tim svg", {{ rotate: 0, transformOrigin: "50% 100%" }}, {{ keyframes: [ {{ rotate: -4, duration: 0.05 }}, {{ rotate: 3, duration: 0.05 }}, {{ rotate: -2, duration: 0.05 }}, {{ rotate: 0, duration: 0.06 }} ], immediateRender: false }}, 2.94);
      // rápida · personalizada: pegatinas que se estampan
      PEGA(tl, "#s4-r", 3.46, -4); PEGA(tl, "#s4-pe", 3.92, 3);
      OUT(tl, "#s4-b", 4.42);
      tl.to(["#s4-tim", "#s4-r", "#s4-pe"], {{ opacity: 0, y: 60, scale: 0.85, filter: "blur(6px)", duration: 0.24, ease: "power2.in", stagger: 0.03 }}, 4.42);
      // y sin complicaciones innecesarias: cae la pila de trámites… y el viento se la lleva; queda el check
      SM(tl, "#s4-c", 4.62); BG(tl, "#s4-c", 4.90, 0.022); SM2(tl, "#s4-c", 5.66);
      const H = {H};
      H.forEach((h, k) => {{
        tl.fromTo("#s4-h" + k, {{ opacity: 0, x: h[0], y: h[1] - 640, rotate: h[2] - 24 }}, {{ opacity: 1, x: h[0], y: h[1], rotate: h[2], duration: 0.26, ease: "power2.in", immediateRender: false }}, 4.72 + k * 0.09); }});
      HIDE(tl, "#s4-vie path", 1600); DRAW(tl, "#s4-vie path", 1600, 5.54, 0.34, 0.05);
      tl.fromTo("#s4-vie", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 5.96);
      const F = [[-1100, -300, -80], [1100, -420, 70], [-1000, 380, -110], [1150, 260, 95], [-200, -1300, 40]];
      F.forEach((f, k) => {{
        tl.to("#s4-h" + k, {{ x: f[0], y: f[1], rotate: f[2], opacity: 0, filter: "blur(4px)", duration: 0.42, ease: "power2.in" }}, 5.62 + k * 0.035); }});
      tl.fromTo("#s4-ok", {{ opacity: 0, scale: 0.3, rotate: -40 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.42, ease: "back.out(1.9)", immediateRender: false }}, 5.92);
      HIDE(tl, "#s4-ok path", 110); DRAW(tl, "#s4-ok path", 110, 6.04, 0.26);
      tl.fromTo("#s4-oka", {{ opacity: 0.9, scale: 1 }}, {{ opacity: 0, scale: 1.5, duration: 0.5, ease: "power2.out", immediateRender: false }}, 6.0);
      FL_OUT(tl, "#s4-mov", {r(D[4] - 0.30)});""")

# ---------------------------------------------------------------- S5 · Y lo mejor es que puedes cotizar tu artículo desde tu celular sin compromiso. (T5)
# Voz (local, energía): Y lo[0.08] mejor[0.19] es[0.53] que[0.66] puedes[0.86] cotizar[1.30] tu[1.80] artículo[1.87] desde[2.60] tu[3.04]
#   celular[3.16] sin[3.86] compromiso[4.08] (fin 4,70). Cara en y≈600; el celular en su mano a la altura del pecho.
CONF = [(-430, -150, LIME), (-360, -230, LAV), (-280, -200, BLUE), (-200, -250, "#ffffff"), (-120, -220, LIME), (-40, -260, LAV),
        (40, -250, BLUE), (120, -230, "#ffffff"), (200, -240, LIME), (280, -210, LAV), (360, -220, BLUE), (430, -150, LIME),
        (-470, -60, "#ffffff"), (470, -70, LAV), (-320, -100, LIME), (320, -110, "#ffffff")]
confeti = "".join(f'<div class="conf" id="s5-k{k}" style="left:531px;top:290px;background:{c}"></div>' for k, (_, _, c) in enumerate(CONF))
O_CAM = O_CAMARA.replace(OBJ_DEFS, "")
balanza = ('<svg viewBox="0 0 560 460">' + OBJ_DEFS +
           '<path d="M196 444 L364 444 L334 402 L226 402 Z" fill="#021242"/>'
           '<rect x="268" y="110" width="24" height="300" rx="12" fill="#021242"/>'
           '<g id="s5-viga"><rect x="60" y="91" width="440" height="20" rx="10" fill="#22357a"/>'
           '<g id="s5-pi"><path d="M80 100 L30 250 M80 100 L130 250" stroke="#021242" stroke-width="5"/>'
           '<path d="M18 250 L142 250 Q142 292 80 292 Q18 292 18 250 Z" fill="#ffffff" stroke="#021242" stroke-width="7"/>'
           f'<g transform="translate(40,168) scale(0.8)"><g id="s5-art">{O_CAM}</g></g></g>'
           '<g id="s5-pd"><path d="M480 100 L430 250 M480 100 L530 250" stroke="#021242" stroke-width="5"/>'
           '<path d="M418 250 L542 250 Q542 292 480 292 Q418 292 418 250 Z" fill="#ffffff" stroke="#021242" stroke-width="7"/>'
           '<g id="s5-mon">' + "".join(f'<ellipse cx="{480 + dx}" cy="{y}" rx="40" ry="14" fill="#DEF989" stroke="#021242" stroke-width="5"/>'
                                        for dx, y in [(0, 236), (-6, 222), (4, 208)]) + '</g></g></g>'
           '<circle cx="280" cy="100" r="24" fill="#DEF989" stroke="#021242" stroke-width="7"/></svg>')
senal = ('<svg class="senal" id="s5-sen" viewBox="0 0 400 200" style="left:340px;top:1010px" data-layout-allow-overlap>'
         '<path d="M150 150 A70 70 0 0 1 250 150"/><path d="M110 120 A125 125 0 0 1 290 120"/><path d="M70 90 A180 180 0 0 1 330 90"/></svg>')
cadena = ('<svg class="cadena" id="s5-cad" viewBox="0 0 560 220" style="left:260px;top:1200px" data-layout-allow-overlap>'
          '<g id="s5-cl"><rect x="40" y="50" width="280" height="120" rx="60" fill="none" stroke="#021242" stroke-width="34"/>'
          '<rect x="40" y="50" width="280" height="120" rx="60" fill="none" stroke="#CAD2F8" stroke-width="8" stroke-opacity=".55"/></g>'
          '<g id="s5-cr"><rect x="240" y="50" width="280" height="120" rx="60" fill="none" stroke="#002BE8" stroke-width="34"/>'
          '<rect x="240" y="50" width="280" height="120" rx="60" fill="none" stroke="#ffffff" stroke-width="8" stroke-opacity=".4"/></g>'
          '<path id="s5-cl2" d="M320 110 A60 60 0 0 1 260 170" fill="none" stroke="#021242" stroke-width="34"/></svg>')
chispas = "".join(f'<div class="chispa" id="s5-c{k}" style="left:531px;top:1301px" data-layout-allow-overlap></div>' for k in range(10))
comp5("s5", D[5], f"""
    #s5-bal {{ left: 260px; top: 1040px; }}
    #s5-okb {{ left: 492px; top: 1000px; }}""", f"""
    <div class="mov" id="s5-mov">
      <div class="cam" id="s5-cam">{vid("s5-v", V(5), D[5])}</div>
      <div class="sombra"></div>
      {confeti}
      {tt("s5-a", "y lo", "mejor", 120, 170)}
      {ttx("s5-b", "es que puedes", "cotizar", 110, 160, sm2="tu artículo")}
      {tt("s5-c", "desde tu", "celular", 120, 160)}
      {tt("s5-d", "sin", "", 120, chip="compromiso", chsize=112)}
      <div class="sombrab" id="s5-sb" style="top:1000px"></div>
      <div class="balanza" id="s5-bal" data-layout-allow-overlap>{balanza}</div>
      <div class="okb" id="s5-okb" data-layout-allow-overlap><svg viewBox="0 0 100 100"><path d="M18 52 L42 74 L84 28"/></svg></div>
      {senal}
      {objeto("s5-cel", O_CELULAR, 445, 1180, 190)}
      {cadena}{chispas}
    </div>
    {pers("s5-p", "fuera", vertical=True)}
    <div class="flash" id="s5-fl"></div>""", f"""
      FL_IN(tl, "#s5-mov"); FLASH(tl, "#s5-fl", 0.3);
      tl.fromTo("#s5-cam", {{ scale: 1.06, transformOrigin: "540px 600px" }}, {{ scale: 1.13, duration: {D[5]}, ease: "none", immediateRender: false }}, 0);
      // y lo mejor: confeti de marca alrededor del titular (por encima de la cara)
      SM(tl, "#s5-a", 0.04); BG(tl, "#s5-a", 0.19, 0.035);
      const CONF = {[[x, y] for x, y, _ in CONF]};
      CONF.forEach((c, k) => {{
        tl.fromTo("#s5-k" + k, {{ opacity: 0, x: 0, y: 0, rotate: 0, scale: 0.5 }}, {{ opacity: 1, x: c[0], y: c[1], rotate: (k % 2 ? 1 : -1) * (180 + k * 20), scale: 1, duration: 0.42, ease: "power3.out", immediateRender: false }}, 0.24 + (k % 4) * 0.015);
        tl.to("#s5-k" + k, {{ y: c[1] + 150, rotate: (k % 2 ? 1 : -1) * (360 + k * 20), opacity: 0, duration: 0.45, ease: "power1.in" }}, 0.68 + (k % 4) * 0.015); }});
      OUT(tl, "#s5-a", 0.60);
      // es que puedes cotizar tu artículo: la balanza duda («cotizar»), cae el artículo («tu artículo») y se equilibra
      SM(tl, "#s5-b", 0.70); BG(tl, "#s5-b", 1.30, 0.03); SM2(tl, "#s5-b", 1.87);
      SBIN(tl, "#s5-sb", 0.9);
      tl.fromTo("#s5-bal", {{ opacity: 0, y: 90, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, 0.94);
      const ROT = (t, d, kf) => {{
        tl.fromTo("#s5-viga", {{ rotation: kf[0][0], svgOrigin: "280 101" }}, {{ keyframes: kf.slice(1).map(k => ({{ rotation: k[0], duration: k[1], ease: d, svgOrigin: "280 101" }})), immediateRender: false }}, t);
        tl.fromTo(["#s5-pi", "#s5-pd"], {{ rotation: -kf[0][0], transformOrigin: "50% 0%" }}, {{ keyframes: kf.slice(1).map(k => ({{ rotation: -k[0], duration: k[1], ease: d, transformOrigin: "50% 0%" }})), immediateRender: false }}, t); }};
      ROT(1.30, "sine.inOut", [[0], [-6, 0.12], [5, 0.12], [-3, 0.1], [0, 0.1]]);
      tl.fromTo("#s5-art", {{ opacity: 0, y: -330 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power2.in", immediateRender: false }}, 1.84);
      ROT(2.04, "power2.out", [[0], [-12, 0.16]]);
      tl.fromTo("#s5-mon ellipse", {{ opacity: 0, y: -300 }}, {{ opacity: 1, y: 0, duration: 0.16, ease: "power2.in", stagger: 0.05, immediateRender: false }}, 2.06);
      ROT(2.24, "back.out(2)", [[-12], [0, 0.24]]);
      tl.fromTo("#s5-okb", {{ opacity: 0, scale: 0, rotate: -40 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.3, ease: "back.out(2.2)", immediateRender: false }}, 2.28);
      HIDE(tl, "#s5-okb path", 110); DRAW(tl, "#s5-okb path", 110, 2.34, 0.2);
      OUT(tl, "#s5-b", 2.44);
      tl.to(["#s5-bal", "#s5-okb"], {{ opacity: 0, y: 60, scale: 0.85, filter: "blur(6px)", duration: 0.24, ease: "power2.in" }}, 2.44);
      // desde tu celular: el artículo 3D del celular con su señal
      SM(tl, "#s5-c", 2.60); BG(tl, "#s5-c", 3.16, 0.035);
      tl.fromTo("#s5-cel", {{ opacity: 0, y: 120, rotationX: 50, transformPerspective: 900 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }}, 2.68);
      tl.fromTo("#s5-cel .brillo", {{ x: 0 }}, {{ x: 420, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 3.0);
      HIDE(tl, "#s5-sen path", 600); DRAW(tl, "#s5-sen path", 600, 3.16, 0.24, 0.07);
      tl.fromTo("#s5-sen", {{ opacity: 1 }}, {{ opacity: 0.35, duration: 0.12, yoyo: true, repeat: 1, ease: "none", immediateRender: false }}, 3.5);
      OUT(tl, "#s5-c", 3.70);
      tl.to(["#s5-cel", "#s5-sen"], {{ opacity: 0, y: 50, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 3.72);
      // sin compromiso: la cadena aparece en «sin» y se rompe en «compromiso»
      SM(tl, "#s5-d", 3.84); CHIP(tl, "#s5-d", 4.08);
      tl.fromTo("#s5-cad", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.8)", immediateRender: false }}, 3.86);
      tl.fromTo(["#s5-cl", "#s5-cl2"], {{ x: 0 }}, {{ x: -10, duration: 0.12, ease: "power2.out", immediateRender: false }}, 4.04);
      tl.fromTo("#s5-cr", {{ x: 0 }}, {{ x: 10, duration: 0.12, ease: "power2.out", immediateRender: false }}, 4.04);
      tl.to(["#s5-cl", "#s5-cl2"], {{ x: -420, y: 220, rotation: -50, svgOrigin: "180 110", opacity: 0, duration: 0.42, ease: "power2.in" }}, 4.18);
      tl.to("#s5-cr", {{ x: 420, y: 220, rotation: 50, svgOrigin: "380 110", opacity: 0, duration: 0.42, ease: "power2.in" }}, 4.18);
      for (let k = 0; k < 10; k++) {{
        const a = k * Math.PI / 5 + 0.3;
        tl.fromTo("#s5-c" + k, {{ opacity: 1, x: 0, y: 0, scale: 1 }}, {{ opacity: 0, x: Math.cos(a) * 260, y: Math.sin(a) * 180, scale: 0.4, duration: 0.45, ease: "power3.out", immediateRender: false }}, 4.18); }}
      PV_OUT(tl, "#s5-p", {r(D[5] - 0.33)});""")

# ---------------------------------------------------------------- S6 · Somos Prestaclick, escríbenos y conoce cuánto podemos prestarte. (T6, plano completo)
# Voz (local, energía): Somos[0.08] Prestaclick[0.30] escríbenos[1.06] y[1.70] conoce[1.82] cuánto[2.14] podemos[2.48] prestarte[3.04]
#   (fin 3,48). Cara en y≈700. Número: el de la imagen de cierre del cliente (917 661 758).
def bezier(p, n):
    pts = []
    for k in range(n + 1):
        t = k / n
        x = sum(c * p[i][0] for i, c in enumerate([(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3]))
        y = sum(c * p[i][1] for i, c in enumerate([(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3]))
        pts.append((x, y))
    return pts
RUTA = [(-90, 1380), (330, 1060), (720, 1500), (1180, 1180)]
PTS = bezier(RUTA, 10)
SEG = [math.dist(PTS[k - 1], PTS[k]) for k in range(1, len(PTS))]
AV_T = 0.40
AV_KF = []
for k in range(1, len(PTS)):
    (x0, y0), (x1, y1) = PTS[k - 1], PTS[k]
    AV_KF.append({"x": round(x1, 1), "y": round(y1, 1), "rotation": round(math.degrees(math.atan2(y1 - y0, x1 - x0)), 1),
                  "duration": round(AV_T * SEG[k - 1] / sum(SEG), 4), "ease": "none"})
RUTA_LEN = math.ceil(sum(math.dist(a, b) for a, b in zip(bezier(RUTA, 200), bezier(RUTA, 200)[1:]))) + 20
AV_R0 = round(math.degrees(math.atan2(PTS[1][1] - PTS[0][1], PTS[1][0] - PTS[0][0])), 1)
ruta_d = f"M{RUTA[0][0]} {RUTA[0][1]} C{RUTA[1][0]} {RUTA[1][1]} {RUTA[2][0]} {RUTA[2][1]} {RUTA[3][0]} {RUTA[3][1]}"
marcas = "".join(f'<i class="mk" style="left:{30 + k * 87}px"></i>' for k in range(9))
comp5("s6", D[6], f"""
    #s6-bl {{ top: 250px; }}
    #s6-des {{ left: 160px; top: 1330px; }}""", f"""
    <div class="mov" id="s6-mov">
      <div class="cam" id="s6-cam">{vid("s6-v", V(6), D[6])}</div>
      <div class="sombra"></div>
      {tt("s6-a", "somos", "", 150)}
      <div class="blw" id="s6-bl" data-layout-allow-overlap><div class="bl" id="s6-blc"><div class="iso" id="s6-iso"></div>
        <img class="logo" id="s6-logo" src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"><div class="brillo"></div></div></div>
      {tt("s6-b", "", "escríbenos", 160, 150)}
      {tt("s6-c", "y conoce cuánto podemos", "prestarte", 150, 150)}
      <div class="sombrab" id="s6-sb" style="top:1000px;height:700px"></div>
      <svg class="estela" viewBox="0 0 1080 1920" data-layout-allow-overlap data-layout-allow-overflow><defs><mask id="s6-mask" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920">
        <path id="s6-mp" d="{ruta_d}" fill="none" stroke="#fff" stroke-width="40"/></mask></defs>
        <path id="s6-tr" d="{ruta_d}" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round" stroke-dasharray="2 26" mask="url(#s6-mask)" style="filter:drop-shadow(0 2px 4px rgba(2,18,66,.6))"/></svg>
      <svg class="avion" id="s6-av" viewBox="0 0 150 96" data-layout-allow-overlap>
        <path d="M148 48 L4 6 L46 48 L4 90 Z" fill="#ffffff" stroke="#021242" stroke-width="5" stroke-linejoin="round"/>
        <path d="M148 48 L46 48 L4 90 Z" fill="#CAD2F8"/><path d="M148 48 L46 48" stroke="#021242" stroke-width="5" stroke-linecap="round"/></svg>
      <div class="num" id="s6-num" style="top:1060px" data-layout-allow-overlap><div class="in"><div class="ic"><svg viewBox="0 0 100 100">{I_CHAT}</svg></div>917 661 758</div></div>
      <div class="desliz" id="s6-des" data-layout-allow-overlap><div class="pista"><div class="lleno" id="s6-lle"></div></div>{marcas}
        <div class="perilla" id="s6-per"><i></i></div></div>
      <div class="rip" id="s6-rip" style="left:824px;top:1330px" data-layout-allow-overlap></div>
    </div>
    <div class="azulz" id="s6-az"></div>
    <img class="isoz" id="s6-isoz" src="{ISO}" alt="">
    {pers("s6-p", "cubre", vertical=True)}
    <div class="flash" id="s6-fl"></div>""", f"""
      PV_IN(tl, "#s6-p"); FLASH(tl, "#s6-fl", 0.3);
      tl.fromTo("#s6-cam", {{ scale: 1.12, transformOrigin: "540px 700px" }}, {{ scale: 1.2, duration: {D[6]}, ease: "none", immediateRender: false }}, 0);
      // somos Prestaclick: un botón con el isotipo se expande y muestra el logo
      SM(tl, "#s6-a", 0.06);
      tl.fromTo("#s6-bl", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2)", immediateRender: false }}, 0.20);
      tl.fromTo("#s6-iso", {{ rotate: -90, scale: 0.6 }}, {{ rotate: 0, scale: 1, duration: 0.24, ease: "back.out(1.6)", immediateRender: false }}, 0.22);
      tl.fromTo("#s6-blc", {{ clipPath: "inset(0px 280px 0px 280px round 100px)" }}, {{ clipPath: "inset(0px 0px 0px 0px round 100px)", duration: 0.38, ease: "expo.inOut", immediateRender: false }}, 0.42);
      tl.to("#s6-iso", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, 0.44);
      tl.fromTo("#s6-logo", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.26, ease: "power3.out", immediateRender: false }}, 0.52);
      tl.fromTo("#s6-bl .brillo", {{ x: 0 }}, {{ x: 1100, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 0.72);
      OUT(tl, "#s6-a", 0.98); tl.to("#s6-bl", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 0.98);
      // escríbenos: el avión de papel vuela dejando su estela y aparece el número de contacto
      BG(tl, "#s6-b", 1.06, 0.03);
      SBIN(tl, "#s6-sb", 1.06);
      tl.fromTo("#s6-av", {{ opacity: 1, x: {PTS[0][0]}, y: {PTS[0][1]}, rotation: {AV_R0} }}, {{ keyframes: {json.dumps(AV_KF)}, immediateRender: false }}, 1.06);
      tl.fromTo("#s6-av", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.06, immediateRender: false }}, 1.46);
      HIDE(tl, "#s6-mp", {RUTA_LEN});
      tl.fromTo("#s6-mp", {{ strokeDasharray: {RUTA_LEN}, strokeDashoffset: {RUTA_LEN} }}, {{ strokeDashoffset: 0, duration: 0.4, ease: "none", immediateRender: false }}, 1.06);
      tl.to("#s6-tr", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, 1.62);
      tl.fromTo("#s6-num .in", {{ opacity: 0, scale: 0.4, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(1.9)", immediateRender: false }}, 1.30);
      OUT(tl, "#s6-b", 1.64);
      // y conoce cuánto podemos prestarte: el deslizador corre en «cuánto» y llega al final en «prestarte»
      SM(tl, "#s6-c", 1.76); BG(tl, "#s6-c", 3.04, 0.03);
      tl.fromTo("#s6-des", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.36, ease: "expo.out", immediateRender: false }}, 1.86);
      tl.fromTo("#s6-per", {{ x: 0 }}, {{ x: 700, duration: 0.86, ease: "power2.inOut", immediateRender: false }}, 2.14);
      tl.fromTo("#s6-lle", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.86, ease: "power2.inOut", immediateRender: false }}, 2.14);
      tl.fromTo("#s6-per", {{ scale: 1 }}, {{ scale: 1.16, duration: 0.1, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, 3.02);
      tl.fromTo("#s6-rip", {{ opacity: 1, scale: 0.6 }}, {{ opacity: 0, scale: 1.9, duration: 0.45, ease: "power2.out", immediateRender: false }}, 3.04);
      // cierre: zoom a través del isotipo
      tl.fromTo("#s6-per i", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.02, ease: "none", immediateRender: false }}, {r(D[6] - 0.50)});
      tl.fromTo("#s6-isoz", {{ opacity: 1, x: 426, y: 417, scale: 0.28, rotate: 0, transformOrigin: "19% 65%" }}, {{ x: 0, y: 0, scale: 1.3, rotate: -6, duration: 0.26, ease: "power3.inOut", immediateRender: false }}, {r(D[6] - 0.50)});
      tl.to("#s6-isoz", {{ scale: 16, rotate: 0, duration: 0.22, ease: "power3.in", transformOrigin: "19% 65%" }}, {r(D[6] - 0.22)});
      tl.fromTo("#s6-az", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08, ease: "none", immediateRender: false }}, {r(D[6] - 0.08)});""")

# ---------------------------------------------------------------- S7 · cierre: imagen del cliente (al final de todos los vídeos)
comp5("s7", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s7-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    #s7-az {{ opacity: 1; clip-path: circle(80% at 50% 50%); }}
    #s7-iso {{ opacity: 1; transform: scale(1.4); }}""", f"""
    <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    <div class="azulz" id="s7-az"></div>
    <img class="isoz" id="s7-iso" src="{ISO}" alt="">""", f"""
      // el azul del isotipo se cierra en un iris y descubre la imagen de cierre
      tl.fromTo("#s7-az", {{ clipPath: "circle(80% at 50% 50%)" }}, {{ clipPath: "circle(0% at 50% 50%)", duration: 0.55, ease: "power3.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s7-iso", {{ opacity: 1, scale: 1.4, rotate: 0 }}, {{ opacity: 0, scale: 0, rotate: 40, duration: 0.5, ease: "power3.inOut", immediateRender: false }}, 0.06);
      tl.fromTo("#s7-img", {{ scale: 1.1 }}, {{ scale: 1.0, duration: 0.7, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s7-img", {{ scale: 1.03, duration: {r(CIERRE - 0.7)}, ease: "none" }}, 0.7);""")

# ---------------------------------------------------------------- index
AUDIO = "assets/audio/mezcla_v001.wav"
NS = len(E)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, NS + 1))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Prestaclick — ¿Necesitas un poco de dinero extra? (vídeo 5, v001)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v001.py -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música (Mixkit 33 «Motivating Mornings», bajo la voz) + efectos Mixkit nuevos -->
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
