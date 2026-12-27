"""v003: solo cambia el audio (mezcla_v003: voz en off sin golpes de viento y voz más clara en todo el vídeo); la imagen es la de la v001/v002.
Genera las composiciones HyperFrames del vídeo 4 de Prestaclick: «¿Tienes una cuota por pagar…?», v001.

Estilo de marca igual que los vídeos 1–3 (Rubik, paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4, titulares arriba con frase
pequeña + palabra grande, caja lima del logo, baldosas 3D, cursor del isotipo, lo secundario a la altura del ombligo con velo
azul noche, imagen de cierre del cliente). La base (estilos, ayudas JS, iconos y artículos 3D) es la misma del vídeo 3.
Pedido del usuario: organizar el material nuevo, efectos de sonido DIFERENTES y música pro, mismo estilo de Prestaclick →
animaciones nuevas en este vídeo: recibo que sale impreso con sello «POR PAGAR», billete en piezas al que le falta una,
subrayado a mano, logo que gira en 3D con ondas y chispas, velocímetro cuya aguja salta en «rápidos», artículo conectado con
circuitos y candado que se cierra, reloj que gira y se voltea en moneda con el isotipo, tarjetas repartidas como naipes con
check, lío de líneas que se desenreda en una recta, app de la marca en el teléfono (sincroniza, créditos con avance, semana con
el día marcado y aviso con campana), abanico de billetes y clic del cursor con onda.
Transiciones nuevas: cortina lima diagonal con el isotipo, barrido vertical con desenfoque y puertas azul noche.
Voz en off (T4: mano, árboles y plaza con el móvil): solo su audio, con una escena gráfica (estudio azul con haces de luz) encima.
Datos: solo lo que dice la voz; sin cifras. Caras: y≈420–700 en las tomas; titulares encima y lo demás desde y≈1000.
Uso (desde 03_escenas/reel): python3 construir_v003.py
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



# ================================================================= vídeo 4: efectos nuevos (ninguno repetido de los vídeos 1–3)
V4 = f"""
    .ttx .sm2 {{ display: block; font-weight: 500; font-size: 54px; line-height: 1.1; opacity: 0; margin-top: 6px;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}
    .bgw {{ position: relative; display: inline-block; z-index: 0; }}
    .tw {{ position: absolute; opacity: 0; z-index: 7; }}
    .tile.obj {{ position: relative; left: 0; top: 0; opacity: 1; overflow: hidden; }}
    .tile.obj .brillo {{ position: absolute; top: -40px; left: -120px; width: 70px; height: 300px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); }}
    /* todo lo de la escena se mueve junto en el barrido vertical */
    .mov {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    /* cortina lima diagonal con el isotipo (transición de este vídeo) */
    .wipe {{ position: absolute; top: -100px; width: 1680px; height: 2120px; z-index: 40; pointer-events: none; }}
    .wipe.fuera {{ left: 1520px; }} .wipe.cubre {{ left: -300px; }}
    .wipe i {{ position: absolute; top: 0; height: 100%; transform: skewX(-14deg); }}
    .wipe i.n {{ left: -120px; width: 160px; background: {BLUE}; }}
    .wipe i.l {{ left: 0; width: 100%; background: linear-gradient(100deg, #efffb4 0%, {LIME} 38%, #cfec74 100%); }}
    .wipe img {{ position: absolute; left: 720px; top: 953px; width: 240px; }}
    /* puertas azul noche que se cierran y se abren (paso a la escena gráfica) */
    .puerta {{ position: absolute; top: 0; width: 540px; height: 1920px; z-index: 40; pointer-events: none;
      background: linear-gradient(180deg, #0b2585 0%, {NAVY} 70%); }}
    .puerta.i {{ left: 0; box-shadow: inset -10px 0 0 {LIME}; }} .puerta.d {{ left: 540px; box-shadow: inset 10px 0 0 {LIME}; }}
    .puerta.fuera.i {{ transform: translateX(-560px); }} .puerta.fuera.d {{ transform: translateX(560px); }}
    /* recibo que sale impreso de una ranura */
    .rec {{ position: absolute; width: 480px; height: 520px; z-index: 9; opacity: 0; }}
    .rec .ranura {{ position: absolute; left: 0; top: 0; width: 480px; height: 52px; border-radius: 26px; z-index: 3;
      background: linear-gradient(180deg, #22357a, {NAVY}); box-shadow: 0 16px 34px rgba(2,18,66,.45), inset 0 3px 0 rgba(255,255,255,.18); }}
    .rec .ranura i {{ position: absolute; left: 40px; right: 40px; top: 22px; height: 8px; border-radius: 4px; background: #000a2e; box-shadow: 0 0 14px rgba(222,249,137,.6); }}
    .rec .boca {{ position: absolute; left: 40px; top: 26px; width: 400px; height: 494px; overflow: hidden; z-index: 2; }}
    .rec .papel {{ position: absolute; left: 0; top: 0; width: 400px; height: 470px; background: #fff; padding: 52px 40px 0; }}
    .rec .cab {{ font-weight: 800; font-size: 46px; color: {NAVY}; letter-spacing: .1em; text-align: center; padding-bottom: 16px; border-bottom: 4px dashed {LAV}; margin-bottom: 26px; }}
    .rec .ln {{ display: block; height: 22px; border-radius: 11px; background: {LAV}; margin: 0 0 22px; }}
    .rec .ln.gr {{ height: 34px; background: {BLUE}; margin-top: 30px; }}
    .rec .sello {{ position: absolute; left: 34px; top: 236px; width: 332px; height: 112px; border: 9px solid {BLUE}; border-radius: 18px; color: {BLUE};
      font-weight: 900; font-size: 48px; letter-spacing: .02em; display: flex; align-items: center; justify-content: center; opacity: 0;
      background: rgba(255,255,255,.82); transform: rotate(-12deg); }}
    /* billete en piezas: falta una */
    .puz {{ position: absolute; width: 600px; height: 300px; z-index: 9; opacity: 0; }}
    .puz .hueco {{ position: absolute; inset: 0; border-radius: 30px; border: 5px dashed rgba(255,255,255,.8); background: rgba(2,18,66,.28); }}
    .puz .pz {{ position: absolute; width: 300px; height: 150px; overflow: hidden; opacity: 0; filter: drop-shadow(0 14px 22px rgba(2,18,66,.35)); }}
    .puz .pz svg {{ position: absolute; width: 600px; height: 300px; }}
    .puz .falta {{ position: absolute; left: 300px; top: 150px; width: 300px; height: 150px; display: flex; align-items: center; justify-content: center;
      color: {LIME}; font-weight: 800; font-size: 96px; opacity: 0; text-shadow: 0 4px 16px rgba(2,18,66,.6); }}
    /* subrayado a mano */
    .subr {{ position: absolute; z-index: 9; overflow: visible; }}
    .subr path {{ fill: none; stroke: {LIME}; stroke-linecap: round; filter: drop-shadow(0 3px 6px rgba(2,18,66,.5)); }}
    /* tarjeta del logo con ondas */
    .logo-c {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; z-index: 9; }}
    .logo-c .in {{ opacity: 0; position: relative; padding: 34px 56px; border-radius: 40px; background: #fff; box-shadow: 0 26px 60px rgba(2,18,66,.4); overflow: hidden; }}
    .logo-c img {{ display: block; width: 520px; }}
    .logo-c .brillo {{ position: absolute; top: -60px; left: -160px; width: 90px; height: 360px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.95), rgba(255,255,255,0)); }}
    .onda {{ position: absolute; left: 190px; width: 700px; height: 260px; border-radius: 50%; border: 6px solid {LIME}; opacity: 0; z-index: 8; }}
    .chispa {{ position: absolute; width: 18px; height: 18px; border-radius: 50%; background: {LIME}; opacity: 0; z-index: 8; box-shadow: 0 0 12px rgba(222,249,137,.8); }}
    /* velocímetro */
    .gauge {{ position: absolute; width: 580px; height: 420px; border-radius: 60px; z-index: 9; opacity: 0;
      background: linear-gradient(170deg, #ffffff, #eef1ff 70%, {LAV}); box-shadow: 0 34px 70px rgba(2,18,66,.45), inset 0 -12px 0 rgba(2,18,66,.07); }}
    .gauge svg {{ position: absolute; left: 40px; top: 28px; width: 500px; height: 280px; overflow: visible; }}
    .gauge .lb {{ position: absolute; left: 0; right: 0; top: 318px; text-align: center; color: {NAVY}; font-weight: 900; font-size: 66px; letter-spacing: .02em; }}
    .gauge .lb .c {{ display: inline-block; opacity: 0; }}
    .rayas {{ position: absolute; width: 260px; height: 300px; z-index: 8; }}
    .rayas i {{ position: absolute; right: 0; height: 10px; border-radius: 5px; background: linear-gradient(90deg, rgba(222,249,137,0), {LIME}); opacity: 0; }}
    /* artículo con circuitos y candado */
    .circ {{ position: absolute; width: 900px; height: 520px; z-index: 9; }}
    .circ svg.pistas {{ position: absolute; left: 0; top: 0; width: 900px; height: 520px; overflow: visible; }}
    .circ .pista {{ fill: none; stroke: rgba(255,255,255,.9); stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 3px 6px rgba(2,18,66,.55)); }}
    .circ .nodo {{ fill: {LIME}; stroke: {NAVY}; stroke-width: 5; opacity: 0; }}
    .cand {{ position: absolute; width: 132px; height: 132px; border-radius: 50%; background: {NAVY}; box-shadow: 0 0 0 7px {LIME}, 0 18px 36px rgba(2,18,66,.5); opacity: 0; z-index: 3; }}
    .cand svg {{ position: absolute; left: 22px; top: 18px; width: 88px; height: 88px; overflow: visible; }}
    /* escena gráfica: estudio azul con haces de luz */
    .estudio {{ position: absolute; inset: 0; overflow: hidden; background: linear-gradient(165deg, #0b2ba6 0%, #05196e 45%, {NAVY} 100%); }}
    .estudio .haz {{ position: absolute; top: -300px; width: 260px; height: 2600px; transform: rotate(18deg);
      background: linear-gradient(90deg, rgba(222,249,137,0), rgba(222,249,137,.10), rgba(222,249,137,0)); }}
    .estudio .orbe {{ position: absolute; border-radius: 50%; filter: blur(80px); }}
    .estudio .pt {{ position: absolute; width: 10px; height: 10px; border-radius: 50%; background: {LAV}; opacity: .35; }}
    .estudio .isoG {{ position: absolute; opacity: .07; }}
    /* reloj que se convierte en moneda */
    .reloj {{ position: absolute; width: 420px; height: 420px; z-index: 8; opacity: 0; }}
    .reloj .cara {{ position: absolute; inset: 0; border-radius: 50%; background: radial-gradient(circle at 38% 32%, #fff, #e8ecff 60%, #c3cdf6);
      box-shadow: inset 0 0 0 18px {NAVY}, inset 0 0 0 26px #22357a, 0 40px 80px rgba(0,0,0,.45); }}
    .reloj .cara svg {{ position: absolute; inset: 0; width: 420px; height: 420px; overflow: visible; }}
    .reloj .ficha {{ position: absolute; inset: 0; border-radius: 50%; opacity: 0; overflow: hidden;
      background: radial-gradient(circle at 36% 30%, #fbffe6, {LIME} 55%, #a9cc4c);
      box-shadow: inset 0 0 0 16px rgba(2,18,66,.12), inset 0 0 0 22px rgba(255,255,255,.35), 0 40px 80px rgba(0,0,0,.45); }}
    .reloj .ficha .aro {{ position: absolute; inset: 40px; border-radius: 50%; border: 5px dashed rgba(2,18,66,.4); }}
    .reloj .ficha img {{ position: absolute; left: 105px; top: 112px; width: 210px; }}
    .reloj .ficha .brillo {{ position: absolute; top: -60px; left: -160px; width: 100px; height: 560px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.85), rgba(255,255,255,0)); }}
    .estrella {{ position: absolute; width: 80px; height: 80px; opacity: 0; z-index: 9; overflow: visible; }}
    .estrella path {{ fill: {LIME}; }}
    /* tarjetas repartidas como naipes */
    .carta {{ position: absolute; left: 110px; width: 860px; height: 160px; border-radius: 40px; z-index: 9; opacity: 0;
      background: linear-gradient(180deg, #fff, #eef1ff); box-shadow: 0 26px 50px rgba(0,0,0,.35), inset 0 -8px 0 rgba(2,18,66,.06);
      display: flex; align-items: center; gap: 30px; padding-left: 26px; color: {NAVY}; font-weight: 800; font-size: 56px; letter-spacing: -0.02em; white-space: nowrap; }}
    .carta .ic {{ width: 110px; height: 110px; border-radius: 30px; flex: none; display: flex; align-items: center; justify-content: center;
      background: linear-gradient(145deg, #f0ffbe, {LIME} 55%, #b9d968); box-shadow: inset 0 4px 0 rgba(255,255,255,.6); }}
    .carta .ic svg {{ width: 66px; height: 66px; overflow: visible; }}
    .carta .ic svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .carta .ok {{ position: absolute; right: 30px; top: 45px; width: 70px; height: 70px; border-radius: 50%; border: 5px solid {LAV}; background: rgba(202,210,248,0); }}
    .carta .ok svg {{ position: absolute; left: 12px; top: 12px; width: 36px; height: 36px; overflow: visible; }}
    .carta .ok svg * {{ fill: none; stroke: {NAVY}; stroke-width: 15; stroke-linecap: round; stroke-linejoin: round; }}
    /* lío que se desenreda en línea recta */
    .enredo {{ position: absolute; width: 800px; height: 340px; z-index: 9; overflow: visible; }}
    .enredo .lio {{ fill: none; stroke: {LAV}; stroke-width: 10; stroke-linecap: round; stroke-linejoin: round; opacity: .9; }}
    .enredo .recta {{ fill: none; stroke: {LIME}; stroke-width: 16; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 0 10px rgba(222,249,137,.6)); }}
    /* app en el teléfono */
    .tel .app {{ position: absolute; inset: 0; }}
    .tel .app .logo2 {{ position: absolute; left: 86px; top: 70px; width: 200px; }}
    .tel .app .sync {{ position: absolute; left: 116px; top: 230px; width: 140px; height: 140px; opacity: 0; overflow: visible; }}
    .tel .app .tit {{ position: absolute; left: 34px; top: 160px; color: {NAVY}; font-weight: 800; font-size: 34px; letter-spacing: -0.01em; opacity: 0; }}
    .tel .app .fila {{ position: absolute; left: 26px; width: 320px; height: 104px; border-radius: 24px; background: #fff; opacity: 0;
      box-shadow: 0 10px 22px rgba(2,18,66,.14); }}
    .tel .app .fila .ic {{ position: absolute; left: 16px; top: 18px; width: 68px; height: 68px; border-radius: 20px;
      background: linear-gradient(145deg, #3a63ff, {BLUE} 55%, #0020b0); }}
    .tel .app .fila .ic svg {{ position: absolute; left: 12px; top: 12px; width: 44px; height: 44px; overflow: visible; }}
    .tel .app .fila .ic svg * {{ fill: none; stroke: #fff; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    .tel .app .fila .ic svg .lima {{ stroke: {LIME}; }}
    .tel .app .fila b {{ position: absolute; left: 100px; height: 14px; border-radius: 7px; background: {LAV}; }}
    .tel .app .fila .barra2 {{ position: absolute; left: 100px; top: 70px; width: 196px; height: 14px; border-radius: 7px; background: rgba(202,210,248,.55); overflow: hidden; }}
    .tel .app .fila .barra2 i {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; border-radius: 7px; background: linear-gradient(90deg, #b9dd5a, {LIME}); transform-origin: 0 50%; }}
    .tel .app .sem {{ position: absolute; left: 26px; top: 480px; width: 320px; height: 120px; border-radius: 24px; background: #fff; opacity: 0;
      box-shadow: 0 10px 22px rgba(2,18,66,.14); }}
    .tel .app .sem i {{ position: absolute; top: 40px; width: 34px; height: 56px; border-radius: 12px; background: {LAV}; opacity: .8; }}
    .tel .app .sem i.hoy {{ opacity: 1; }}
    .tel .app .sem .raya {{ position: absolute; left: 22px; top: 16px; width: 120px; height: 12px; border-radius: 6px; background: {NAVY}; opacity: .25; }}
    .tel .app .noti {{ position: absolute; left: 16px; top: 64px; width: 340px; height: 100px; border-radius: 28px; background: #fff; z-index: 3;
      box-shadow: 0 16px 34px rgba(2,18,66,.3); display: flex; align-items: center; gap: 18px; padding-left: 18px; opacity: 0;
      color: {NAVY}; font-weight: 800; font-size: 32px; letter-spacing: -0.01em; white-space: nowrap; }}
    .tel .app .noti .cp {{ width: 64px; height: 64px; border-radius: 50%; background: {LIME}; flex: none; position: relative; }}
    .tel .app .noti .cp svg {{ position: absolute; left: 13px; top: 12px; width: 38px; height: 40px; overflow: visible; }}
    .tel .app .noti .cp svg * {{ fill: none; stroke: {NAVY}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    /* abanico de billetes */
    .abanico {{ position: absolute; width: 500px; height: 380px; z-index: 9; }}
    .abanico .bill {{ position: absolute; left: 70px; top: 150px; width: 360px; height: 180px; border-radius: 20px; overflow: hidden; opacity: 0;
      transform-origin: 50% 100%; box-shadow: 0 16px 30px rgba(2,18,66,.4); }}
    .abanico .bill svg {{ position: absolute; inset: 0; width: 360px; height: 180px; }}
    .rip {{ position: absolute; width: 120px; height: 120px; border-radius: 50%; border: 7px solid #fff; opacity: 0; z-index: 13; }}"""

JS4 = """
      // cortina lima diagonal: entra al final de una escena y sale al comienzo de la siguiente
      const WOUT = (tl, sel, t) => {
        tl.fromTo(sel, { x: 0 }, { x: -1820, duration: 0.26, ease: "power2.in", immediateRender: false }, t);
        tl.fromTo(sel + " img", { rotate: -30, scale: 0.7 }, { rotate: 0, scale: 1, duration: 0.26, ease: "power2.out", immediateRender: false }, t); };
      const WIN = (tl, sel) => {
        tl.fromTo(sel, { x: 0 }, { x: -1820, duration: 0.38, ease: "power3.out", immediateRender: false }, 0);
        tl.fromTo(sel + " img", { scale: 1 }, { scale: 0.6, rotate: 20, duration: 0.3, ease: "power2.in", immediateRender: false }, 0); };
      // barrido vertical con desenfoque (toda la escena)
      const VOUT = (tl, sel, t) => tl.to(sel, { y: -220, scale: 1.22, filter: "blur(16px)", duration: 0.2, ease: "power2.in" }, t);
      const VIN = (tl, sel, flash) => {
        tl.fromTo(sel, { y: 220, scale: 1.22, filter: "blur(16px)" }, { y: 0, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.3 }, { opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, 0); };
      // puertas
      const PCIERRA = (tl, id, t) => {
        tl.fromTo(id + "-pi", { x: -560 }, { x: 0, duration: 0.28, ease: "power3.in", immediateRender: false }, t);
        tl.fromTo(id + "-pd", { x: 560 }, { x: 0, duration: 0.28, ease: "power3.in", immediateRender: false }, t); };
      const PABRE = (tl, id) => {
        tl.fromTo(id + "-pi", { x: 0 }, { x: -560, duration: 0.5, ease: "expo.inOut", immediateRender: false }, 0.02);
        tl.fromTo(id + "-pd", { x: 0 }, { x: 560, duration: 0.5, ease: "expo.inOut", immediateRender: false }, 0.02); };
      const SM2 = (tl, sel, t) => tl.fromTo(sel + " .sm2", { opacity: 0, y: 12, filter: "blur(5px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, t);
      // golpe lateral corto
      const SHAKE = (tl, sel, t) => tl.fromTo(sel, { x: 0 }, { keyframes: [ { x: -12, duration: 0.04 }, { x: 10, duration: 0.04 }, { x: -6, duration: 0.04 }, { x: 0, duration: 0.05 } ], immediateRender: false }, t);
      // trazo oculto desde el primer fotograma (se dibuja después con DRAW)
      const HIDE = (tl, sel, len) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: len, duration: 0.01, immediateRender: true }, 0);
      const DRAW = (tl, sel, len, t, d = 0.4, st = 0) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: d, ease: "power2.out", stagger: st, immediateRender: false }, t);"""


def comp4(cid, dur, css, body, js):
    comp(cid, dur, REF3 + "\n" + V4 + "\n" + css, body, JS_REF3 + "\n" + JS4 + "\n" + js)


def ttx(id_, sm, bg, top, size=150, sm2=None, cls="", z=8):
    """Titular de la ref 01 con segunda frase pequeña debajo (sm2)."""
    sm_h = f'<div class="sm">{sm}</div>' if sm else ""
    bg_h = f'<div class="bg" style="font-size:{size}px"><span class="bgw">{letras(bg)}</span></div>' if bg else ""
    s2 = f'<div class="sm2">{sm2}</div>' if sm2 else ""
    return (f'<div class="tt ttx {cls}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>{sm_h}{bg_h}{s2}</div>')


def wipe(id_, cls):
    return (f'<div class="wipe {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion><i class="n"></i><i class="l"></i>'
            f'<img src="assets/img/isotipo-prestaclick_transparente.png" alt=""></div>')


def puertas(id_, cls=""):
    return (f'<div class="puerta i {cls}" id="{id_}-pi" data-layout-allow-overlap data-layout-allow-occlusion></div>'
            f'<div class="puerta d {cls}" id="{id_}-pd" data-layout-allow-overlap data-layout-allow-occlusion></div>')


I_PERSONA = '<circle cx="50" cy="30" r="17"/><path d="M16 90 C16 64 32 54 50 54 C68 54 84 64 84 90"/>'
I_RECTA = '<path d="M10 50 L86 50"/><path d="M64 28 L88 50 L64 72"/>'
I_CAMPANA = '<path d="M26 72 L26 46 C26 30 36 20 50 20 C64 20 74 30 74 46 L74 72 L82 80 L18 80 Z"/><path d="M42 88 C44 94 56 94 58 88"/><path d="M50 10 L50 20"/>'
I_SYNC = '<path d="M80 50 A30 30 0 1 1 66 24"/><path d="M58 16 L68 24 L60 34"/>'
I_CHECK = '<path d="M20 52 L42 72 L80 30"/>'
ESTRELLA = '<path d="M50 0 C54 34 66 46 100 50 C66 54 54 66 50 100 C46 66 34 54 0 50 C34 46 46 34 50 0 Z"/>'

# billete (dibujado aquí; sin cifras)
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


# ---------------------------------------------------------------- S1 · ¿Tienes una cuota por pagar y todavía no tienes el dinero completo? (T1)
# Voz (local, comprobado con la energía de la voz): ¿Tienes[0.00] una[0.41] cuota[0.60] por[0.85] pagar[1.04] y[1.39] todavía[1.43]
#   no[1.84] tienes[1.99] el[2.30] dinero[≈2.36] completo[≈2.60] (cierre de la «c» a 2,58 s)
zig = " ".join(f"{k * 20}px {470 if k % 2 == 0 else 450}px" for k in range(20, -1, -1))
PZ = [("0", "0", "30px 0 0 0", "0", "0"), ("300px", "0", "0 30px 0 0", "-300px", "0"),
      ("0", "150px", "0 0 0 30px", "0", "-150px"), ("300px", "150px", "0 0 30px 0", "-300px", "-150px")]
piezas = "".join(f'<div class="pz" id="s1-p{k}" style="left:{l};top:{t};border-radius:{br}"><svg viewBox="0 0 600 300" style="left:{sl};top:{st}">{BILL}</svg></div>'
                 for k, (l, t, br, sl, st) in enumerate(PZ))
comp4("s1", D[1], f"""
    #s1-rec {{ left: 300px; top: 1080px; }}
    #s1-rec .papel {{ clip-path: polygon(0 0, 400px 0, {zig}); }}
    #s1-puz {{ left: 240px; top: 1160px; }}""", f"""
    <div class="mov" id="s1-mov">
      <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
      <div class="sombra"></div>
      {ttx("s1-a", "¿tienes una", "cuota", 140, 170, sm2="por pagar?")}
      {tt("s1-b", "y todavía no tienes el", "dinero", 120, 150, chip="completo?", chsize=104)}
      <div class="sombrab" id="s1-sb" style="top:960px"></div>
      <div class="rec" id="s1-rec" data-layout-allow-overlap><div class="ranura"><i></i></div>
        <div class="boca"><div class="papel" id="s1-pap"><div class="cab">CUOTA</div>
          <i class="ln" style="width:74%"></i><i class="ln" style="width:52%"></i><i class="ln" style="width:64%"></i><i class="ln gr" style="width:44%"></i>
          <div class="sello" id="s1-sello">POR PAGAR</div></div></div></div>
      <div class="puz" id="s1-puz" data-layout-allow-overlap><div class="hueco" id="s1-hueco"></div>{piezas}<div class="falta" id="s1-falta">?</div></div>
    </div>
    {wipe("s1-w", "fuera")}
    <div class="flash" id="s1-fl"></div>""", f"""
      // apertura: el plano se asienta con un destello lima
      tl.fromTo("#s1-cam", {{ scale: 1.1, filter: "blur(8px)", transformOrigin: "540px 640px" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s1-cam", {{ scale: 1.05, duration: {r(D[1] - 0.5)}, ease: "none" }}, 0.5);
      tl.fromTo("#s1-fl", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.45, ease: "power2.out", immediateRender: false }}, 0);
      // ¿tienes una cuota por pagar?: el recibo sale impreso y cae el sello
      SM(tl, "#s1-a", 0.04); BG(tl, "#s1-a", 0.58, 0.03); SM2(tl, "#s1-a", 0.85);
      SBIN(tl, "#s1-sb", 0.25);
      tl.fromTo("#s1-rec", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 0.28);
      tl.fromTo("#s1-pap", {{ y: -470 }}, {{ y: 0, duration: 0.6, ease: "power1.inOut", immediateRender: true }}, 0.32);
      tl.fromTo("#s1-sello", {{ opacity: 0, scale: 2.4, rotate: -26 }}, {{ opacity: 1, scale: 1, rotate: -12, duration: 0.2, ease: "power3.in", immediateRender: false }}, 0.86);
      SHAKE(tl, "#s1-rec", 1.06);
      tl.to("#s1-rec", {{ opacity: 0, y: 90, scale: 0.9, filter: "blur(6px)", duration: 0.24, ease: "power2.in" }}, 1.56);
      OUT(tl, "#s1-a", 1.24);
      // y todavía no tienes el dinero completo: el billete se arma… y le falta una pieza
      SM(tl, "#s1-b", 1.42); BG(tl, "#s1-b", 2.34, 0.03); CHIP(tl, "#s1-b", 2.58);
      tl.fromTo("#s1-puz", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "power3.out", immediateRender: false }}, 1.7);
      const P0 = [[-320, -220, -28], [320, -240, 24], [-340, 220, 20]];
      P0.forEach((p, k) => {{
        tl.fromTo("#s1-p" + k, {{ opacity: 0, x: p[0], y: p[1], rotate: p[2] }}, {{ opacity: 1, x: 0, y: 0, rotate: 0, duration: 0.32, ease: "back.out(1.6)", immediateRender: false }}, 2.22 + k * 0.09); }});
      tl.fromTo("#s1-p3", {{ opacity: 0, x: 460, y: 300, rotate: 34 }}, {{ opacity: 1, x: 54, y: 34, rotate: 10, duration: 0.3, ease: "power3.out", immediateRender: false }}, 2.6);
      tl.fromTo("#s1-p3", {{ rotate: 10 }}, {{ keyframes: [ {{ rotate: 3, duration: 0.05 }}, {{ rotate: 15, duration: 0.05 }}, {{ rotate: 5, duration: 0.05 }}, {{ rotate: 12, duration: 0.06 }} ], immediateRender: false }}, 2.9);
      tl.fromTo("#s1-falta", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(2)", immediateRender: false }}, 2.92);
      tl.fromTo("#s1-hueco", {{ borderColor: "rgba(255,255,255,.8)" }}, {{ borderColor: "{LIME}", duration: 0.1, yoyo: true, repeat: 1, immediateRender: false }}, 2.92);
      WOUT(tl, "#s1-w", {r(D[1] - 0.26)});""")

# ---------------------------------------------------------------- S2 · Para esos momentos existe Prestaclick (T2, plano medio digital)
# Voz (local): Para[0.09] esos[0.27] momentos[0.56] existe[1.16] Prestaclick[1.64] (pausa 1,43–1,63 s medida en la energía)
ondas = "".join(f'<div class="onda" id="s2-o{k}" style="top:{314 - 130}px" data-layout-allow-overlap></div>' for k in range(3))
chispas = "".join(f'<div class="chispa" id="s2-k{k}" style="left:531px;top:305px" data-layout-allow-overlap></div>' for k in range(10))
comp4("s2", D[2], "", f"""
    <div class="mov" id="s2-mov">
      <div class="cam" id="s2-cam">{vid("s2-v", V(2), D[2])}</div>
      <div class="sombra"></div>
      {ttx("s2-a", "para esos", "momentos", 130, 150)}
      <svg class="subr" id="s2-sub" viewBox="0 0 700 70" style="left:190px;top:322px;width:700px;height:70px" data-layout-allow-overlap>
        <path id="s2-s1" d="M14 40 C180 16 430 12 686 28" style="stroke-width:13"/><path id="s2-s2" d="M90 58 C280 44 470 42 620 52" style="stroke-width:7"/></svg>
      {ttx("s2-b", "existe", "", 130)}
      {ondas}{chispas}
      <div class="logo-c" id="s2-logo" style="top:220px" data-layout-allow-overlap><div class="in"><img src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"><div class="brillo"></div></div></div>
    </div>
    {wipe("s2-w", "cubre")}
    <div class="flash" id="s2-fl"></div>""", f"""
      WIN(tl, "#s2-w");
      // plano medio digital (la toma es de cuerpo entero)
      tl.fromTo("#s2-cam", {{ scale: 1.12, transformOrigin: "520px 640px" }}, {{ scale: 1.17, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      SM(tl, "#s2-a", 0.12); BG(tl, "#s2-a", 0.56, 0.025);
      HIDE(tl, "#s2-s1", 760); HIDE(tl, "#s2-s2", 600);
      DRAW(tl, "#s2-s1", 760, 0.78, 0.3); DRAW(tl, "#s2-s2", 600, 0.9, 0.25);
      OUT(tl, "#s2-a", 1.0); tl.to("#s2-sub", {{ opacity: 0, y: -18, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }}, 1.0);
      SM(tl, "#s2-b", 1.16);
      // existe Prestaclick: la tarjeta del logo gira en 3D, ondas lima y chispas
      tl.fromTo("#s2-logo .in", {{ opacity: 0, rotationY: -95, scale: 0.6, transformPerspective: 1000 }}, {{ opacity: 1, rotationY: 0, scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }}, 1.6);
      tl.fromTo(".onda", {{ opacity: 0.95, scale: 0.5 }}, {{ opacity: 0, scale: 1.4, duration: 0.6, ease: "power2.out", stagger: 0.1, immediateRender: false }}, 1.68);
      for (let k = 0; k < 10; k++) {{
        const a = k * Math.PI / 5 + 0.2;
        tl.fromTo("#s2-k" + k, {{ opacity: 1, x: 0, y: 0, scale: 1 }}, {{ opacity: 0, x: Math.cos(a) * 430, y: Math.sin(a) * 150, scale: 0.4, duration: 0.5, ease: "power3.out", immediateRender: false }}, 1.7); }}
      tl.fromTo("#s2-logo .brillo", {{ x: 0 }}, {{ x: 900, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 1.82);
      VOUT(tl, "#s2-mov", {r(D[2] - 0.2)});""")

# ---------------------------------------------------------------- S3 · una alternativa de préstamos rápidos con garantía electrónica (T3, plano medio)
# Voz (local): una[0.08] alternativa[0.15] de[0.77] préstamos[0.95] rápidos[1.30] con[1.80] garantía[1.90] electrónica[≈2.18]
# Velocímetro: arco de radio 200 con centro (250, 250) → longitud 628
import math
marcas = "".join(
    f'<line x1="{250 + 168 * math.cos(math.radians(180 - k * 22.5)):.1f}" y1="{250 - 168 * math.sin(math.radians(180 - k * 22.5)):.1f}" '
    f'x2="{250 + 150 * math.cos(math.radians(180 - k * 22.5)):.1f}" y2="{250 - 150 * math.sin(math.radians(180 - k * 22.5)):.1f}" '
    f'stroke="#021242" stroke-opacity=".35" stroke-width="6" stroke-linecap="round"/>' for k in range(9))
rayas = "".join(f'<i style="top:{y}px;width:{w}px"></i>' for y, w in [(40, 220), (110, 160), (180, 240), (250, 140)])
PISTAS = ["M340 200 H220 V90 H120", "M340 262 H80", "M340 322 H230 V440 H140", "M560 200 H690 V80 H790",
          "M560 262 H830", "M560 322 H670 V450 H780", "M450 372 V488", "M450 150 V36"]
NODOS = [(120, 90), (80, 262), (140, 440), (790, 80), (830, 262), (780, 450), (450, 488), (450, 36)]
pistas = "".join(f'<path class="pista" d="{d}"/>' for d in PISTAS) + "".join(f'<circle class="nodo" cx="{x}" cy="{y}" r="15"/>' for x, y in NODOS)
comp4("s3", D[3], f"""
    #s3-gau {{ left: 250px; top: 1060px; }}
    #s3-ray {{ left: -10px; top: 1120px; }}
    #s3-cir {{ left: 90px; top: 1010px; }}
    #s3-cir .tw {{ z-index: 2; }}
    #s3-can {{ left: 525px; top: 108px; }}""", f"""
    <div class="mov" id="s3-mov">
      <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
      <div class="sombra"></div>
      {ttx("s3-a", "una alternativa de", "préstamos", 110, 140)}
      {ttx("s3-b", "con garantía", "electrónica", 110, 140)}
      <div class="sombrab" id="s3-sb" style="top:960px;height:700px"></div>
      <div class="rayas" id="s3-ray" data-layout-allow-overlap>{rayas}</div>
      <div class="gauge" id="s3-gau" data-layout-allow-overlap><svg viewBox="0 0 500 280">
        <path d="M50 250 A200 200 0 0 1 450 250" fill="none" stroke="#CAD2F8" stroke-width="34" stroke-linecap="round"/>
        <path id="s3-arc" d="M50 250 A200 200 0 0 1 450 250" fill="none" stroke="#DEF989" stroke-width="34" stroke-linecap="round" style="filter:drop-shadow(0 0 8px rgba(222,249,137,.8))"/>
        {marcas}
        <g id="s3-agu"><path d="M243 250 L250 78 L257 250 Z" fill="#021242"/></g>
        <circle cx="250" cy="250" r="24" fill="#021242"/><circle cx="250" cy="250" r="10" fill="#DEF989"/></svg>
        <div class="lb">{letras("RÁPIDOS")}</div></div>
      <div class="circ" id="s3-cir" data-layout-allow-overlap><svg class="pistas" viewBox="0 0 900 520">{pistas}</svg>
        {objeto("s3-cel", O_CELULAR, 340, 150, 220)}
        <div class="cand" id="s3-can"><svg viewBox="0 0 100 100"><path id="s3-asa" d="M32 48 V34 C32 14 68 14 68 34 V48" fill="none" stroke="#DEF989" stroke-width="10" stroke-linecap="round"/>
          <rect x="20" y="46" width="60" height="44" rx="10" fill="#DEF989"/><circle cx="50" cy="64" r="7" fill="#021242"/><rect x="47" y="66" width="6" height="14" rx="3" fill="#021242"/></svg></div></div>
    </div>
    {puertas("s3", "fuera")}
    <div class="flash" id="s3-fl"></div>""", f"""
      VIN(tl, "#s3-mov", "#s3-fl");
      tl.fromTo("#s3-cam", {{ scale: 1.0, transformOrigin: "540px 600px" }}, {{ scale: 1.05, duration: {D[3]}, ease: "none", immediateRender: false }}, 0);
      SM(tl, "#s3-a", 0.08); BG(tl, "#s3-a", 0.93, 0.025);
      // préstamos rápidos: velocímetro 3D, la aguja salta al máximo en «rápidos»
      SBIN(tl, "#s3-sb", 0.82);
      tl.fromTo("#s3-gau", {{ opacity: 0, y: 90, rotationX: 50, transformPerspective: 1100 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, 0.86);
      tl.fromTo("#s3-agu", {{ rotation: -90, svgOrigin: "250 250" }}, {{ rotation: -70, svgOrigin: "250 250", duration: 0.3, ease: "power2.out", immediateRender: true }}, 0.9);
      tl.fromTo("#s3-arc", {{ strokeDasharray: 628, strokeDashoffset: 628 }}, {{ strokeDashoffset: 560, duration: 0.3, ease: "power2.out", immediateRender: true }}, 0.9);
      tl.to("#s3-agu", {{ rotation: 80, svgOrigin: "250 250", duration: 0.5, ease: "back.out(2.4)" }}, 1.28);
      tl.to("#s3-arc", {{ strokeDashoffset: 40, duration: 0.5, ease: "power3.out" }}, 1.28);
      tl.fromTo("#s3-gau .lb .c", {{ opacity: 0, y: 24, scale: 1.3 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.28, ease: "back.out(2)", stagger: 0.025, immediateRender: false }}, 1.3);
      tl.fromTo("#s3-ray i", {{ opacity: 0, x: 120 }}, {{ opacity: 1, x: -60, duration: 0.25, ease: "power2.out", stagger: 0.03, immediateRender: false }}, 1.3);
      tl.to("#s3-ray i", {{ opacity: 0, x: -200, duration: 0.2, ease: "power2.in", stagger: 0.02 }}, 1.58);
      tl.to("#s3-agu", {{ keyframes: [ {{ rotation: 74, duration: 0.05 }}, {{ rotation: 80, duration: 0.05 }}, {{ rotation: 76, duration: 0.05 }}, {{ rotation: 80, duration: 0.05 }} ] }}, 1.56);
      OUT(tl, "#s3-a", 1.64);
      tl.to("#s3-gau", {{ opacity: 0, scale: 0.85, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }}, 1.66);
      // con garantía electrónica: el artículo se conecta con circuitos y se cierra el candado
      SM(tl, "#s3-b", 1.8); BG(tl, "#s3-b", 2.18, 0.02);
      tl.fromTo("#s3-cel", {{ opacity: 0, scale: 0.6, rotate: -12 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.42, ease: "back.out(1.6)", immediateRender: false }}, 1.84);
      HIDE(tl, "#s3-cir .pista", 420);
      DRAW(tl, "#s3-cir .pista", 420, 1.98, 0.38, 0.035);
      tl.fromTo("#s3-cir .nodo", {{ opacity: 0, scale: 0, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)", stagger: 0.03, immediateRender: false }}, 2.22);
      tl.to("#s3-cir .pista", {{ stroke: "{LIME}", duration: 0.3, ease: "power1.out", stagger: 0.02 }}, 2.3);
      tl.fromTo("#s3-cel .brillo", {{ x: 0 }}, {{ x: 480, duration: 0.45, ease: "power2.inOut", immediateRender: false }}, 2.28);
      tl.fromTo("#s3-can", {{ opacity: 0, scale: 0, rotate: -40 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.36, ease: "back.out(2.4)", immediateRender: false }}, 2.3);
      tl.fromTo("#s3-asa", {{ y: -12 }}, {{ y: 0, duration: 0.12, ease: "power3.in", immediateRender: false }}, 2.5);
      tl.fromTo("#s3-can", {{ scale: 1 }}, {{ scale: 1.12, duration: 0.1, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 2.7);
      PCIERRA(tl, "#s3", {r(D[3] - 0.28)});""")

# ---------------------------------------------------------------- S4 · voz en off (mano, árboles y plaza): escena gráfica
# Voz (local): Porque[0.02] sabemos[0.39] que[0.88] tu[1.09] tiempo[1.23] vale[1.64] te[≈2.0] ofrecemos[2.17] una[2.64] atención[2.80]
#   rápida[3.23] personalizada[3.72] y[4.48] sin[4.61] complicaciones[4.84] innecesarias[5.57]
ticks = "".join(f'<line x1="{210 + (150 if k % 3 == 0 else 162) * math.sin(math.radians(k * 30)):.1f}" y1="{210 - (150 if k % 3 == 0 else 162) * math.cos(math.radians(k * 30)):.1f}" '
                f'x2="{210 + 178 * math.sin(math.radians(k * 30)):.1f}" y2="{210 - 178 * math.cos(math.radians(k * 30)):.1f}" stroke="#021242" stroke-width="{12 if k % 3 == 0 else 7}" stroke-linecap="round"/>'
                for k in range(12))
PTS = [(80, 300), (960, 260), (180, 760), (900, 700), (70, 1180), (1000, 1120), (260, 1600), (820, 1560), (520, 1780), (40, 1500), (980, 1820), (600, 120)]
puntos = "".join(f'<div class="pt" style="left:{x}px;top:{y}px"></div>' for x, y in PTS)
estrellas = "".join(f'<svg class="estrella" id="s4-e{k}" viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px">{ESTRELLA}</svg>'
                    for k, (x, y, s) in enumerate([(300, 610, 70), (720, 600, 90), (290, 960, 56), (730, 950, 64)]))
LIO = ("M30 170 C80 40 160 300 220 150 S330 30 300 200 S180 300 260 260 S420 80 400 180 S330 300 470 230 "
       "S600 60 560 170 S480 290 620 250 S740 120 770 170")
CARTAS = [("s4-c1", 560, I_RAYO, "Rápida"), ("s4-c2", 760, I_PERSONA, "Personalizada"), ("s4-c3", 960, I_RECTA, "Sin complicaciones")]
cartas = "".join(f'<div class="carta" id="{i}" style="top:{y}px" data-layout-allow-overlap><div class="ic"><svg viewBox="0 0 100 100">{ic}</svg></div>{tx}'
                 f'<div class="ok"><svg viewBox="0 0 100 100">{I_CHECK}</svg></div></div>' for i, y, ic, tx in CARTAS)
comp4("s4", D[4], f"""
    #s4-rel {{ left: 330px; top: 600px; }}
    #s4-enr {{ left: 140px; top: 1190px; }}""", f"""
    <div class="estudio" id="s4-bg" data-layout-allow-occlusion>
      <div class="orbe" id="s4-o1" style="left:-220px;top:160px;width:760px;height:760px;background:rgba(0,43,232,.6)"></div>
      <div class="orbe" id="s4-o2" style="left:560px;top:1260px;width:720px;height:720px;background:rgba(202,210,248,.22)"></div>
      <div class="haz" id="s4-h1" style="left:-160px"></div><div class="haz" id="s4-h2" style="left:520px;opacity:.7"></div>
      {puntos}
      <img class="isoG" src="assets/img/isotipo-prestaclick_transparente.png" style="left:560px;top:1400px;width:620px" alt="">
    </div>
    {tt("s4-a", "porque sabemos que", "tu tiempo", 170, 150, chip="vale", chsize=120)}
    <div class="reloj" id="s4-rel" data-layout-allow-overlap>
      <div class="cara" id="s4-cara"><svg viewBox="0 0 420 420">{ticks}
        <g id="s4-hh"><path d="M210 210 L210 120" stroke="#021242" stroke-width="16" stroke-linecap="round"/></g>
        <g id="s4-mm"><path d="M210 210 L210 66" stroke="#002BE8" stroke-width="10" stroke-linecap="round"/></g>
        <circle cx="210" cy="210" r="17" fill="#DEF989" stroke="#021242" stroke-width="5"/></svg></div>
      <div class="ficha" id="s4-fic"><div class="aro"></div><img src="assets/img/isotipo-prestaclick_transparente.png" alt=""><div class="brillo"></div></div></div>
    {estrellas}
    {ttx("s4-b", "te ofrecemos una", "atención", 190, 170)}
    {cartas}
    <svg class="enredo" id="s4-enr" viewBox="0 0 800 340" data-layout-allow-overlap>
      <path class="lio" id="s4-lio" d="{LIO}"/>
      <path class="recta" id="s4-rec" d="M40 170 L740 170 M700 130 L744 170 L700 210"/></svg>
    {puertas("s4")}
    <div class="flash" id="s4-fl"></div>
    {wipe("s4-w", "fuera")}""", f"""
      PABRE(tl, "#s4");
      tl.fromTo("#s4-h1", {{ x: 0 }}, {{ x: 380, duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s4-h2", {{ x: 0 }}, {{ x: 300, duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s4-bg .pt", {{ y: 0 }}, {{ y: -140, duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s4-o1", {{ x: 0, y: 0 }}, {{ x: 160, y: 120, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s4-o2", {{ x: 0, y: 0 }}, {{ x: -180, y: -100, duration: {D[4]}, ease: "sine.inOut", immediateRender: false }}, 0);
      // porque sabemos que tu tiempo vale: reloj que gira deprisa y se voltea en una moneda con el isotipo
      SM(tl, "#s4-a", 0.06); BG(tl, "#s4-a", 1.07, 0.025); CHIP(tl, "#s4-a", 1.62);
      tl.fromTo("#s4-rel", {{ opacity: 0, scale: 0.5, rotationX: 60, transformPerspective: 1200 }}, {{ opacity: 1, scale: 1, rotationX: 0, duration: 0.55, ease: "back.out(1.4)", immediateRender: false }}, 0.4);
      tl.fromTo("#s4-mm", {{ rotation: 0, svgOrigin: "210 210" }}, {{ rotation: 1080, svgOrigin: "210 210", duration: 1.1, ease: "power1.inOut", immediateRender: false }}, 0.5);
      tl.fromTo("#s4-hh", {{ rotation: 0, svgOrigin: "210 210" }}, {{ rotation: 90, svgOrigin: "210 210", duration: 1.1, ease: "power1.inOut", immediateRender: false }}, 0.5);
      tl.fromTo("#s4-cara", {{ rotationY: 0, transformPerspective: 1200 }}, {{ rotationY: 90, duration: 0.14, ease: "power2.in", immediateRender: false }}, 1.58);
      tl.to("#s4-cara", {{ opacity: 0, duration: 0.01 }}, 1.72);
      tl.fromTo("#s4-fic", {{ opacity: 1, rotationY: -90, transformPerspective: 1200 }}, {{ opacity: 1, rotationY: 0, duration: 0.34, ease: "back.out(1.7)", immediateRender: false }}, 1.72);
      tl.fromTo("#s4-fic .brillo", {{ x: 0 }}, {{ x: 640, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 1.9);
      tl.fromTo(".estrella", {{ opacity: 0, scale: 0, rotate: -60 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.3, ease: "back.out(2)", stagger: 0.05, immediateRender: false }}, 1.8);
      tl.to(".estrella", {{ opacity: 0, scale: 0.3, rotate: 60, duration: 0.2, ease: "power2.in", stagger: 0.03 }}, 2.18);
      OUT(tl, "#s4-a", 2.0);
      tl.to("#s4-rel", {{ opacity: 0, y: -60, scale: 0.6, filter: "blur(8px)", duration: 0.3, ease: "power2.in" }}, 2.2);
      // te ofrecemos una atención rápida, personalizada y sin complicaciones: tarjetas repartidas como naipes
      SM(tl, "#s4-b", 2.16); BG(tl, "#s4-b", 2.78, 0.03);
      [["#s4-c1", 3.2], ["#s4-c2", 3.7], ["#s4-c3", 4.58]].forEach(([c, t]) => {{
        tl.fromTo(c, {{ opacity: 0, y: -70, rotationX: -80, transformPerspective: 1000, transformOrigin: "50% 0%" }}, {{ opacity: 1, y: 0, rotationX: 0, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, t);
        DRAW(tl, c + " .ic svg *", 300, t + 0.12, 0.4, 0.05); }});
      [["#s4-c1", 3.45], ["#s4-c2", 3.95], ["#s4-c3", 5.72]].forEach(([c, t]) => {{
        tl.to(c + " .ok", {{ backgroundColor: "{LIME}", borderColor: "{LIME}", duration: 0.15, ease: "power2.out" }}, t);
        tl.fromTo(c + " .ok", {{ scale: 0.7 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2.5)", immediateRender: false }}, t);
        DRAW(tl, c + " .ok svg *", 120, t + 0.04, 0.22); }});
      tl.fromTo("#s4-c1 .ok svg *, #s4-c2 .ok svg *, #s4-c3 .ok svg *", {{ strokeDasharray: 120, strokeDashoffset: 120 }}, {{ strokeDashoffset: 120, duration: 0.01, immediateRender: true }}, 0);
      // complicaciones: un lío de líneas… innecesarias: se desenreda en una recta lima
      HIDE(tl, "#s4-lio", 4000); HIDE(tl, "#s4-rec", 900);
      DRAW(tl, "#s4-lio", 4000, 4.82, 0.6);
      tl.to("#s4-lio", {{ scaleY: 0.04, opacity: 0, transformOrigin: "50% 50%", duration: 0.28, ease: "power3.in" }}, 5.52);
      DRAW(tl, "#s4-rec", 900, 5.62, 0.34);
      WOUT(tl, "#s4-w", {r(D[4] - 0.26)});""")

# ---------------------------------------------------------------- S5 · Además, con nuestra plataforma podrás estar al tanto de tus créditos y de tus próximas fechas de pago (T5, sentada)
# Voz (local): Además[0.00] con[0.42] nuestra[0.58] plataforma[0.96] podrás[1.52] estar[1.84] al[2.11] tanto[2.22] de[2.54] tus[2.68]
#   créditos[3.00] y[3.49] de[3.62] tus[3.74] próximas[4.04] fechas[4.48] de[5.01] pago[5.19]
dias = "".join(f'<i class="{"hoy" if k == 4 else ""}" id="s5-d{k}" style="left:{22 + k * 42}px"></i>' for k in range(7))
comp4("s5", D[5], f"""
    #s5-tel {{ left: 340px; top: 1060px; }}""", f"""
    <div class="mov" id="s5-mov">
      <div class="cam" id="s5-cam">{vid("s5-v", V(5), D[5])}</div>
      <div class="sombra"></div>
      {ttx("s5-a", "además, con nuestra", "plataforma", 130, 150)}
      {ttx("s5-b", "podrás estar al tanto de tus", "créditos", 130, 150)}
      {ttx("s5-c", "y de tus próximas", "fechas", 130, 150, sm2="de pago")}
      <div class="sombrab" id="s5-sb" style="top:980px;height:940px"></div>
      <div class="tel" id="s5-tel" data-layout-allow-overlap><div class="pant"><div class="isla"></div><div class="app">
        <img class="logo2" src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick">
        <svg class="sync" id="s5-sync" viewBox="0 0 100 100"><circle cx="50" cy="50" r="38" fill="none" stroke="#CAD2F8" stroke-width="9"/>
          <path id="s5-sarc" d="M50 12 A38 38 0 0 1 88 50" fill="none" stroke="#002BE8" stroke-width="9" stroke-linecap="round"/></svg>
        <div class="tit" id="s5-tit">Mis créditos</div>
        <div class="fila" id="s5-f1" style="top:214px"><div class="ic"><svg viewBox="0 0 100 100">{I_CELULAR}</svg></div><b style="top:26px;width:150px"></b><b style="top:48px;width:96px;opacity:.6"></b><div class="barra2"><i id="s5-b1"></i></div></div>
        <div class="fila" id="s5-f2" style="top:334px"><div class="ic"><svg viewBox="0 0 100 100">{I_LAPTOP}</svg></div><b style="top:26px;width:130px"></b><b style="top:48px;width:110px;opacity:.6"></b><div class="barra2"><i id="s5-b2"></i></div></div>
        <div class="sem" id="s5-sem"><div class="raya"></div>{dias}</div>
        <div class="noti" id="s5-noti"><div class="cp"><svg id="s5-camp" viewBox="0 0 100 100">{I_CAMPANA}</svg></div>Próximo pago</div>
      </div></div></div>
    </div>
    {wipe("s5-w", "cubre")}
    <div class="flash" id="s5-fl"></div>""", f"""
      WIN(tl, "#s5-w");
      tl.fromTo("#s5-cam", {{ scale: 1.0, transformOrigin: "540px 560px" }}, {{ scale: 1.06, duration: {D[5]}, ease: "none", immediateRender: false }}, 0);
      SM(tl, "#s5-a", 0.06); BG(tl, "#s5-a", 0.88, 0.02); OUT(tl, "#s5-a", 1.42);
      // con nuestra plataforma: el teléfono sube con la app de la marca
      SBIN(tl, "#s5-sb", 0.88);
      tl.fromTo("#s5-tel", {{ opacity: 0, y: 520, rotationX: 35, scale: 0.88, transformPerspective: 1200, transformOrigin: "50% 0%" }}, {{ opacity: 1, y: 0, rotationX: 0, scale: 0.88, duration: 0.6, ease: "back.out(1.2)", immediateRender: false }}, 0.92);
      tl.to("#s5-tel", {{ y: -10, duration: 3.6, ease: "sine.inOut" }}, 1.6);
      // podrás estar al tanto: la app se sincroniza
      SM(tl, "#s5-b", 1.56);
      tl.fromTo("#s5-sync", {{ opacity: 0, scale: 0.5, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, 1.56);
      tl.fromTo("#s5-sync", {{ rotation: 0 }}, {{ rotation: 540, duration: 1.3, ease: "power1.inOut", immediateRender: false }}, 1.56);
      tl.to("#s5-sync", {{ opacity: 0, scale: 0.6, duration: 0.18, ease: "power2.in" }}, 2.86);
      // de tus créditos: aparecen tus créditos con su avance
      BG(tl, "#s5-b", 2.98, 0.03);
      tl.fromTo("#s5-tit", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 2.98);
      tl.fromTo(["#s5-f1", "#s5-f2"], {{ opacity: 0, x: 320 }}, {{ opacity: 1, x: 0, duration: 0.42, ease: "expo.out", stagger: 0.12, immediateRender: false }}, 3.02);
      tl.fromTo("#s5-b1", {{ scaleX: 0 }}, {{ scaleX: 0.64, duration: 0.6, ease: "power2.out", immediateRender: false }}, 3.2);
      tl.fromTo("#s5-b2", {{ scaleX: 0 }}, {{ scaleX: 0.36, duration: 0.6, ease: "power2.out", immediateRender: false }}, 3.3);
      OUT(tl, "#s5-b", 3.4);
      // y de tus próximas fechas de pago: semana («y de tus»), día marcado («próximas»), aviso («fechas») y campana («pago»)
      SM(tl, "#s5-c", 3.56); BG(tl, "#s5-c", 4.46, 0.03); SM2(tl, "#s5-c", 4.98);
      tl.fromTo("#s5-sem", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, 3.62);
      tl.fromTo("#s5-sem i", {{ opacity: 0, scaleY: 0.3, transformOrigin: "50% 100%" }}, {{ opacity: 0.8, scaleY: 1, duration: 0.3, ease: "back.out(2)", stagger: 0.03, immediateRender: false }}, 3.66);
      tl.to("#s5-d4", {{ backgroundColor: "{LIME}", opacity: 1, boxShadow: "0 0 0 5px {NAVY}", duration: 0.15, ease: "power2.out" }}, 4.04);
      tl.fromTo("#s5-d4", {{ scale: 1 }}, {{ scale: 1.3, duration: 0.14, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 4.04);
      tl.fromTo("#s5-noti", {{ opacity: 0, y: -150 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "back.out(1.6)", immediateRender: false }}, 4.5);
      tl.fromTo("#s5-camp", {{ rotation: 0, transformOrigin: "50% 12%" }}, {{ keyframes: [ {{ rotation: -22, duration: 0.06 }}, {{ rotation: 20, duration: 0.07 }}, {{ rotation: -14, duration: 0.06 }}, {{ rotation: 0, duration: 0.07 }} ], immediateRender: false }}, 5.16);
      VOUT(tl, "#s5-mov", {r(D[5] - 0.2)});""")

# ---------------------------------------------------------------- S6 · Así que ya sabes, si necesitas dinero, te prestamos en un click (T6)
# Voz (local): Así[0.08] que[0.21] ya[0.34] sabes[0.46] si[0.89] necesitas[1.01] dinero[1.56] te[≈2.08] prestamos[2.16] en un[≈2.4]
#   click[≈2.62] (cierre de la «c» a 2,60 s, medido en la energía)
ANG = [-34, -17, 0, 17, 34]
billetes = "".join(f'<div class="bill" id="s6-b{k}"><svg viewBox="0 0 600 300">{BILL}</svg></div>' for k in range(5))
comp4("s6", D[6], f"""
    #s6-aba {{ left: 290px; top: 1080px; }}""", f"""
    <div class="mov" id="s6-mov">
      <div class="cam" id="s6-cam">{vid("s6-v", V(6), D[6])}</div>
      <div class="sombra"></div>
      {ttx("s6-a", "así que", "ya sabes", 150, 160)}
      {ttx("s6-b", "si necesitas", "dinero", 150, 170)}
      {tt("s6-c", "te prestamos en un", "", 150, chip="click", chsize=160)}
      <div class="sombrab" id="s6-sb" style="top:960px"></div>
      <div class="abanico" id="s6-aba" data-layout-allow-overlap>{billetes}</div>
      {cursor("s6-cur", 690, 300)}
      <div class="rip" id="s6-rip" style="left:654px;top:282px" data-layout-allow-overlap></div>
    </div>
    {wipe("s6-w", "fuera")}
    <div class="flash" id="s6-fl"></div>""", f"""
      VIN(tl, "#s6-mov", "#s6-fl");
      tl.fromTo("#s6-cam", {{ scale: 1.0, transformOrigin: "540px 600px" }}, {{ scale: 1.04, duration: 2.6, ease: "none", immediateRender: false }}, 0);
      SM(tl, "#s6-a", 0.06); BG(tl, "#s6-a", 0.26, 0.025); OUT(tl, "#s6-a", 0.8);
      // si necesitas dinero: abanico de billetes
      SM(tl, "#s6-b", 0.94); BG(tl, "#s6-b", 1.46, 0.03);
      SBIN(tl, "#s6-sb", 1.4);
      const ANG = {ANG};
      ANG.forEach((a, k) => {{
        tl.fromTo("#s6-b" + k, {{ opacity: 0, rotate: 0, y: 70, scale: 0.7 }}, {{ opacity: 1, rotate: a, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 1.5 + k * 0.035); }});
      tl.to("#s6-aba .bill", {{ rotate: 0, scale: 0.6, opacity: 0, y: 40, duration: 0.25, ease: "power2.in", stagger: 0.02 }}, 2.0);
      SBOUT(tl, "#s6-sb", 2.1);
      OUT(tl, "#s6-b", 2.02);
      // te prestamos en un click: caja lima y el cursor del isotipo hace clic
      SM(tl, "#s6-c", 2.16); CHIP(tl, "#s6-c", 2.56);
      CLICK(tl, "#s6-cur", 2.64, 160, 140);
      tl.fromTo("#s6-rip", {{ opacity: 1, scale: 0.3 }}, {{ opacity: 0, scale: 2.0, duration: 0.45, ease: "power2.out", immediateRender: false }}, 2.68);
      tl.to("#s6-cam", {{ scale: 1.1, duration: 0.35, ease: "expo.out" }}, 2.64);
      WOUT(tl, "#s6-w", {r(D[6] - 0.26)});""")

# ---------------------------------------------------------------- S7 · cierre: imagen del cliente (al final de todos los vídeos)
comp4("s7", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s7-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}""", f"""
    <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    {wipe("s7-w", "cubre")}""", f"""
      WIN(tl, "#s7-w");
      tl.fromTo("#s7-img", {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.6, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s7-img", {{ scale: 1.03, duration: {r(CIERRE - 0.6)}, ease: "none" }}, 0.6);""")

# ---------------------------------------------------------------- index
AUDIO = "assets/audio/mezcla_v003.wav"
NS = len(E)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, NS + 1))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Prestaclick — ¿Tienes una cuota por pagar? (vídeo 4, v003)</title>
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
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música (Mixkit 726 «Uplifting Bass», bajo la voz) + efectos Mixkit nuevos -->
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
