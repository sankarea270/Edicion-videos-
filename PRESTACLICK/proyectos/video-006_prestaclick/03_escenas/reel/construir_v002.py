"""v002: solo cambia el audio (mezcla_v002: música del usuario y voz más alta y clara); la imagen es la de la v001.
Genera las composiciones HyperFrames del vídeo 6 de Prestaclick: «Préstamo rápido y con tranquilidad», v001.

Estilo de marca igual que los vídeos 1–5 (Rubik, paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4, titulares arriba con frase
pequeña + palabra grande, caja lima del logo, baldosas 3D, lo secundario a la altura del ombligo con velo azul noche, imagen de
cierre del cliente). La base (estilos, ayudas JS, iconos y artículos 3D) es la misma de los vídeos 3–5.
Pedido del usuario: «siguiendo el mismo método de siempre» → mismo estilo, con animaciones, transiciones y efectos NUEVOS:
línea de pulso que late rápido en «rápido» y se calma en una onda lima en «tranquilidad» (letras que convergen despacio),
tarjeta del logo que gira en 3D sobre un fondo de radar, campana de cristal que cubre los artículos («cuidamos»), teléfono que
suelta cuatro botones de herramientas (pago, días, recordatorios y fotos: lo que dice la voz después), perilla de control con arco
lima (sin cifras), lupa sobre una tarjeta de pago sin importes, reloj de arena que se voltea en «días», notificaciones
«Recordatorio» que se apilan, destello de cámara y fotos instantáneas de artículos ilustrados, escudo hexagonal de panal
(«protegidos»), destellos («cuidados»), bóveda que guarda los artículos, cierra la puerta y enciende la luz lima («custodia
segura»), medallas de escudo y corazón con check, y sello del logo en «Prestaclick».
Transiciones nuevas: tijera diagonal, barrido de reloj, diafragma de cámara, ondas concéntricas, zoom a la puerta de la bóveda que
se abre a pantalla completa y franjas diagonales hacia el cierre.
Voces en off (T2 mano y cielo, T6 cielo de Cusco con el móvil): solo su audio, con escenas gráficas encima.
Datos: solo lo que dice la voz y el contacto de la imagen de cierre; sin cifras ni importes inventados. Caras: titulares encima.
Uso (desde 03_escenas/reel): python3 construir_v002.py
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




# ================================================================= vídeo 6: efectos nuevos (ninguno repetido de los vídeos 1–5)
import math, re
V6 = f"""
    .ttx .sm2 {{ display: block; font-weight: 500; font-size: 54px; line-height: 1.1; opacity: 0; margin-top: 6px;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}
    .bgw {{ position: relative; display: inline-block; z-index: 0; }}
    .tt.lim .bg {{ color: {LIME}; }}
    .tw {{ position: absolute; opacity: 0; z-index: 7; }}
    .tile.obj {{ position: relative; left: 0; top: 0; opacity: 1; overflow: hidden; }}
    .tile.obj .brillo {{ position: absolute; top: -40px; left: -120px; width: 70px; height: 300px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.75), rgba(255,255,255,0)); }}
    .mov {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    /* transición 1 · tijera diagonal (lima con filo azul noche / azul) */
    .tij {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }}
    .tij .in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform: rotate(-28deg); transform-origin: 540px 960px; }}
    .tij b {{ position: absolute; display: block; left: -810px; width: 2700px; height: 1400px; }}
    .tij b.a {{ top: -440px; background: {LIME}; box-shadow: inset 0 -18px 0 {NAVY}; }}
    .tij b.b {{ top: 960px; background: {BLUE}; }}
    .tij.fuera b.a {{ transform: translateY(-1500px); }} .tij.fuera b.b {{ transform: translateY(1500px); }}
    /* transición 2 · barrido de reloj (manecilla lima) */
    svg.reloj {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 40; pointer-events: none; overflow: hidden; }}
    /* transición 3 · diafragma de cámara */
    svg.diaf {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 40; pointer-events: none; overflow: hidden; }}
    svg.diaf polygon {{ stroke: {LIME}; stroke-width: 5; stroke-linejoin: round; }}
    /* transición 4 · ondas concéntricas */
    .ondas {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }}
    .ondas b {{ position: absolute; display: block; left: -960px; top: -200px; width: 3000px; height: 3000px; border-radius: 50%; transform: scale(0); }}
    /* transición 5 · puerta de bóveda a pantalla completa */
    .puertaG {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; opacity: 0;
      background: linear-gradient(150deg, #3a63ff 0%, {BLUE} 45%, #0a1d8f 100%); box-shadow: inset 0 0 0 26px #0a1d8f, inset 0 0 0 34px rgba(202,210,248,.35); }}
    .puertaG svg {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; }}
    .sombraP {{ position: absolute; inset: 0; z-index: 39; pointer-events: none; opacity: 0; background: {NAVY}; }}
    /* transición 6 · franjas diagonales */
    .franjas {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }}
    .franjas .in {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; transform: rotate(-28deg); transform-origin: 540px 960px; }}
    .franjas b {{ position: absolute; display: block; left: -810px; width: 2700px; height: 384px; }}
    .franjas.fuera b {{ transform: translateX(2800px); }}
    /* S1 · línea de pulso → onda tranquila */
    svg.pulso {{ position: absolute; left: 0; width: 1080px; height: 300px; z-index: 9; overflow: visible; pointer-events: none; }}
    svg.pulso .ecg {{ fill: none; stroke: #ffffff; stroke-width: 10; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 3px 8px rgba(2,18,66,.7)); }}
    svg.pulso .ond {{ fill: none; stroke: {LIME}; stroke-width: 10; stroke-linecap: round; filter: drop-shadow(0 3px 8px rgba(2,18,66,.6)); }}
    svg.pulso .pt {{ fill: {LIME}; opacity: 0; filter: drop-shadow(0 0 10px rgba(222,249,137,.9)); }}
    /* S2 · fondo de radar azul noche */
    .radar {{ position: absolute; inset: 0; overflow: hidden; background: radial-gradient(80% 55% at 50% 55%, #0b2fae 0%, #071a66 48%, {NAVY} 100%); }}
    .radar .aros {{ position: absolute; left: -660px; top: -140px; width: 2400px; height: 2400px; border-radius: 50%;
      background: repeating-radial-gradient(circle at 50% 50%, rgba(202,210,248,.13) 0 3px, rgba(202,210,248,0) 3px 130px); }}
    .radar .pto {{ position: absolute; width: 14px; height: 14px; border-radius: 50%; background: {LIME}; opacity: .55; box-shadow: 0 0 12px rgba(222,249,137,.8); }}
    .radar .isoG {{ position: absolute; opacity: .05; }}
    .lgw {{ position: absolute; left: 160px; width: 760px; height: 200px; z-index: 9; opacity: 0; filter: drop-shadow(0 26px 34px rgba(0,6,40,.5)); }}
    .lgc {{ position: absolute; inset: 0; border-radius: 100px; overflow: hidden; background: #fff; }}
    .lgc img {{ position: absolute; left: 70px; top: 28px; width: 620px; }}
    .lgc .brillo {{ position: absolute; top: -60px; left: -160px; width: 90px; height: 360px; transform: rotate(22deg);
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.95), rgba(255,255,255,0)); }}
    .lgr {{ position: absolute; left: 160px; width: 760px; height: 200px; border-radius: 100px; border: 9px solid {LIME}; opacity: 0; z-index: 8; }}
    /* S2 · campana de cristal */
    svg.cloche {{ position: absolute; left: 100px; top: 760px; width: 880px; height: 520px; z-index: 8; opacity: 0; overflow: visible; }}
    /* S2 · botones de herramientas */
    .herr {{ position: absolute; width: 180px; height: 180px; margin: -90px 0 0 -90px; border-radius: 50%; opacity: 0; z-index: 10;
      background: radial-gradient(circle at 36% 30%, #fff, #eef1ff 68%, {LAV}); box-shadow: 0 0 0 8px {LIME}, 0 22px 44px rgba(0,6,40,.5); }}
    .herr svg {{ position: absolute; left: 42px; top: 42px; width: 96px; height: 96px; overflow: visible; }}
    .herr svg * {{ fill: none; stroke: {BLUE}; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
    .herr svg .lima {{ stroke: {NAVY}; }}
    /* S2 · perilla de control */
    .dial {{ position: absolute; left: 250px; top: 860px; width: 580px; height: 580px; z-index: 9; opacity: 0; }}
    .dial svg {{ position: absolute; inset: 0; width: 580px; height: 580px; overflow: visible; }}
    .aro {{ position: absolute; border-radius: 50%; border: 9px solid {LIME}; opacity: 0; z-index: 8; }}
    /* S3 · tarjeta de pago (sin importes) y lupa */
    .recibo {{ position: absolute; left: 250px; top: 1250px; width: 580px; height: 330px; border-radius: 36px; background: #fff; overflow: hidden; opacity: 0; z-index: 9;
      box-shadow: 0 30px 60px rgba(2,18,66,.45); }}
    .recibo .cab {{ position: absolute; left: 0; top: 0; width: 580px; height: 92px; background: linear-gradient(135deg, #3a63ff, {BLUE}); }}
    .recibo .cab i {{ position: absolute; left: 30px; top: 20px; width: 52px; height: 52px; border-radius: 50%; background: {LIME}; }}
    .recibo .cab b {{ position: absolute; left: 104px; top: 35px; width: 210px; height: 22px; border-radius: 11px; background: rgba(255,255,255,.55); }}
    .recibo .ln {{ position: absolute; left: 40px; height: 20px; border-radius: 10px; background: {LAV}; }}
    .recibo .monto {{ position: absolute; left: 40px; top: 236px; width: 500px; height: 60px; border-radius: 18px; background: #eef1ff; overflow: hidden; }}
    .recibo .monto i {{ position: absolute; left: 0; top: 0; width: 500px; height: 60px; background: {LIME}; transform-origin: 0 50%; transform: scaleX(0); }}
    .recibo .monto b {{ position: absolute; left: 22px; top: 20px; width: 190px; height: 20px; border-radius: 10px; background: {NAVY}; opacity: .5; }}
    svg.lupa {{ position: absolute; left: 0; top: 0; width: 250px; height: 250px; z-index: 10; opacity: 0; overflow: visible; filter: drop-shadow(0 16px 24px rgba(2,18,66,.5)); }}
    /* S3 · reloj de arena */
    svg.arena {{ position: absolute; left: 390px; top: 1160px; width: 300px; height: 440px; z-index: 9; opacity: 0; overflow: visible; filter: drop-shadow(0 22px 34px rgba(2,18,66,.5)); }}
    /* S4 · notificaciones */
    .noti {{ position: absolute; left: 150px; width: 780px; height: 150px; border-radius: 42px; z-index: 9; opacity: 0;
      background: rgba(255,255,255,.94); box-shadow: 0 22px 46px rgba(2,18,66,.38); display: flex; align-items: center; gap: 26px; padding-left: 26px; }}
    .noti .ic {{ width: 98px; height: 98px; border-radius: 30px; background: linear-gradient(145deg, #3a63ff, {BLUE}); flex: none; display: flex; align-items: center; justify-content: center; }}
    .noti .ic svg {{ width: 62px; height: 62px; overflow: visible; }}
    .noti .ic svg * {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .noti .ic svg .lima {{ stroke: {LIME}; }}
    .noti .tx {{ display: flex; flex-direction: column; gap: 14px; }}
    .noti .tx b {{ color: {NAVY}; font-weight: 700; font-size: 46px; letter-spacing: -0.02em; line-height: 1; }}
    .noti .tx i {{ display: block; height: 18px; border-radius: 9px; background: {LAV}; }}
    .noti .pt {{ position: absolute; right: 34px; top: 30px; width: 22px; height: 22px; border-radius: 50%; background: {LIME}; box-shadow: 0 0 0 5px {NAVY}; }}
    /* S4 · fotos instantáneas */
    .foto {{ position: absolute; left: 390px; top: 1140px; width: 300px; height: 360px; border-radius: 14px; background: #fff; opacity: 0; z-index: 9;
      box-shadow: 0 24px 46px rgba(2,18,66,.42); }}
    .foto .img {{ position: absolute; left: 18px; top: 18px; width: 264px; height: 264px; border-radius: 6px; overflow: hidden;
      background: radial-gradient(circle at 50% 40%, #ffffff, #e4e9ff 60%, {LAV}); }}
    .foto .img svg {{ position: absolute; left: 32px; top: 32px; width: 200px; height: 200px; overflow: visible; }}
    .foto .pie {{ position: absolute; left: 30px; bottom: 30px; width: 150px; height: 14px; border-radius: 7px; background: {LAV}; }}
    .destello {{ position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: radial-gradient(60% 40% at 50% 70%, #ffffff, rgba(255,255,255,.7) 40%, rgba(255,255,255,0) 80%); }}
    /* S5 · escudo hexagonal de panal */
    svg.hexa {{ position: absolute; left: 90px; top: 700px; width: 900px; height: 800px; z-index: 8; overflow: visible; pointer-events: none; }}
    .escu {{ position: absolute; left: 455px; top: 640px; width: 170px; height: 170px; border-radius: 50%; z-index: 10; opacity: 0;
      background: radial-gradient(circle at 36% 30%, #f6ffd6, {LIME} 60%, #b9d968); box-shadow: 0 0 0 9px {NAVY}, 0 20px 40px rgba(0,6,40,.5); }}
    .escu svg {{ position: absolute; left: 35px; top: 35px; width: 100px; height: 100px; overflow: visible; }}
    .escu svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    svg.chispa {{ position: absolute; width: 90px; height: 90px; z-index: 11; opacity: 0; overflow: visible; }}
    /* S5 · bóveda */
    .boveda {{ position: absolute; left: 240px; top: 880px; width: 600px; height: 600px; z-index: 6; opacity: 0; }}
    .boveda .cuerpo {{ position: absolute; inset: 0; border-radius: 64px; background: linear-gradient(160deg, #2a3f8f, {NAVY} 70%);
      box-shadow: inset 0 6px 0 rgba(255,255,255,.18), 0 40px 70px rgba(0,6,40,.55); }}
    .boveda .hueco {{ position: absolute; left: 60px; top: 60px; width: 480px; height: 480px; border-radius: 42px;
      background: radial-gradient(circle at 50% 45%, #0b2a9e, #020a2e 75%); box-shadow: inset 0 0 40px rgba(0,0,0,.6); }}
    .boveda .pata {{ position: absolute; bottom: -34px; width: 90px; height: 40px; border-radius: 0 0 16px 16px; background: {NAVY}; }}
    .puerta {{ position: absolute; left: 300px; top: 940px; width: 480px; height: 480px; z-index: 8; opacity: 0; }}
    .puerta .hoja {{ position: absolute; inset: 0; border-radius: 42px; background: linear-gradient(150deg, #3a63ff 0%, {BLUE} 45%, #0a1d8f 100%);
      box-shadow: inset 0 0 0 14px #0a1d8f, inset 0 0 0 18px rgba(202,210,248,.35), 0 20px 40px rgba(0,6,40,.45); }}
    .puerta svg {{ position: absolute; inset: 0; width: 480px; height: 480px; overflow: visible; }}
    /* S6 · medallas */
    .med {{ position: absolute; width: 250px; height: 250px; z-index: 9; opacity: 0; }}
    .med .dis {{ position: absolute; left: 25px; top: 25px; width: 200px; height: 200px; border-radius: 50%;
      background: radial-gradient(circle at 36% 30%, #f6ffd6, {LIME} 60%, #b9d968); box-shadow: 0 0 0 9px {NAVY}, 0 22px 40px rgba(2,18,66,.5); }}
    .med .dis svg {{ position: absolute; left: 45px; top: 45px; width: 110px; height: 110px; overflow: visible; }}
    .med .dis svg * {{ fill: none; stroke: {NAVY}; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
    .med svg.orb {{ position: absolute; inset: 0; width: 250px; height: 250px; overflow: visible; }}
    .med svg.orb circle {{ fill: none; stroke: #fff; stroke-width: 6; stroke-dasharray: 4 18; stroke-linecap: round; filter: drop-shadow(0 2px 4px rgba(2,18,66,.6)); }}"""

JS6 = """
      const SM2 = (tl, sel, t) => tl.fromTo(sel + " .sm2", { opacity: 0, y: 12, filter: "blur(5px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.3, ease: "power3.out", immediateRender: false }, t);
      const SHAKE = (tl, sel, t) => tl.fromTo(sel, { x: 0 }, { keyframes: [ { x: -12, duration: 0.04 }, { x: 10, duration: 0.04 }, { x: -6, duration: 0.04 }, { x: 0, duration: 0.05 } ], immediateRender: false }, t);
      const HIDE = (tl, sel, len) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: len, duration: 0.01, immediateRender: true }, 0);
      const DRAW = (tl, sel, len, t, d = 0.4, st = 0) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: d, ease: "power2.out", stagger: st, immediateRender: false }, t);
      const FLASH = (tl, sel, o = 0.35) => tl.fromTo(sel, { opacity: o }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0);
      // «rápido»: las letras llegan de golpe, inclinadas, desde la derecha
      const BGR = (tl, sel, t) => tl.fromTo(sel + " .bg .c", { opacity: 0, x: 90, skewX: -28, filter: "blur(8px)" }, { opacity: 1, x: 0, skewX: 0, filter: "blur(0px)", duration: 0.22, ease: "power4.out", stagger: 0.014, immediateRender: false }, t);
      // «tranquilidad»: las letras separadas convergen despacio desde el centro
      const BGT = (tl, sel, t, d = 0.9) => tl.fromTo(sel + " .bg .c", { opacity: 0, x: (i, e, a) => (i - (a.length - 1) / 2) * 30, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: d, ease: "sine.inOut", stagger: { each: 0.022, from: "center" }, immediateRender: false }, t);
      // tijera diagonal: las hojas se cierran en perpendicular y se abren deslizando a lo largo del corte
      const TJ_OUT = (tl, sel, t) => { tl.fromTo(sel + " .a", { y: -1500 }, { y: 0, duration: 0.28, ease: "power3.in", immediateRender: false }, t);
        tl.fromTo(sel + " .b", { y: 1500 }, { y: 0, duration: 0.28, ease: "power3.in", immediateRender: false }, t + 0.02); };
      const TJ_IN = (tl, sel) => { tl.fromTo(sel + " .a", { x: 0 }, { x: -2800, duration: 0.46, ease: "power3.inOut", immediateRender: false }, 0.02);
        tl.fromTo(sel + " .b", { x: 0 }, { x: 2800, duration: 0.46, ease: "power3.inOut", immediateRender: false }, 0.02); };
      // barrido de reloj: el azul se dibuja en sentido horario detrás de la manecilla lima
      const RL_OUT = (tl, sel, t, d = 0.38) => { tl.fromTo(sel + " .sec", { strokeDashoffset: 3613 }, { strokeDashoffset: 0, duration: d, ease: "power2.in", immediateRender: false }, t);
        tl.fromTo(sel + " .man", { opacity: 1, rotation: 0, svgOrigin: "540 960" }, { rotation: 360, duration: d, ease: "power2.in", immediateRender: false }, t); };
      const RL_IN = (tl, sel, d = 0.44) => { tl.fromTo(sel + " .sec", { strokeDashoffset: 0 }, { strokeDashoffset: -3613, duration: d, ease: "power2.out", immediateRender: false }, 0);
        tl.fromTo(sel + " .man", { opacity: 1, rotation: 0, svgOrigin: "540 960" }, { rotation: 360, duration: d, ease: "power2.out", immediateRender: false }, 0);
        tl.to(sel + " .man", { opacity: 0, duration: 0.12, ease: "power2.in" }, d - 0.1); };"""


_ORIG = re.compile(r'fromTo\(([^;]*?), \{([^{}]*?)\b(transformOrigin|svgOrigin): "([^"]+)"([^{}]*?)\}, \{ ')
def comp6(cid, dur, css, body, js):
    """Como comp(), pero repite transformOrigin/svgOrigin de los valores iniciales en los finales de cada fromTo:
    si solo están en los iniciales, GSAP no los mantiene y el zoom se hace desde el centro."""
    comp(cid, dur, REF3 + "\n" + V6 + "\n" + css, body, JS_REF3 + "\n" + JS6 + "\n" + js)
    f = C / f"{cid}.html"
    f.write_text(_ORIG.sub(lambda m: m.group(0) + f'{m.group(3)}: "{m.group(4)}", ', f.read_text()))


def ttx(id_, sm, bg, top, size=150, sm2=None, cls="", z=8):
    """Titular de la ref 01 con segunda frase pequeña debajo (sm2)."""
    sm_h = f'<div class="sm">{sm}</div>' if sm else ""
    bg_h = f'<div class="bg" style="font-size:{size}px"><span class="bgw">{letras(bg)}</span></div>' if bg else ""
    s2 = f'<div class="sm2">{sm2}</div>' if sm2 else ""
    return (f'<div class="tt ttx {cls}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>{sm_h}{bg_h}{s2}</div>')


def tij(id_, cls):
    return f'<div class="tij {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion><div class="in"><b class="a"></b><b class="b"></b></div></div>'


def reloj(id_, cubre):
    off = 0 if cubre else 3613
    return (f'<svg class="reloj" id="{id_}" viewBox="0 0 1080 1920" data-layout-allow-overlap data-layout-allow-occlusion>'
            f'<circle class="sec" cx="540" cy="960" r="575" fill="none" stroke="{BLUE}" stroke-width="1150" transform="rotate(-90 540 960)" '
            f'style="stroke-dasharray:3613;stroke-dashoffset:{off}"/>'
            f'<g class="man" style="opacity:{1 if cubre else 0}"><rect x="532" y="-260" width="16" height="1226" rx="8" fill="{LIME}"/>'
            f'<circle cx="540" cy="960" r="30" fill="{LIME}" stroke="{NAVY}" stroke-width="8"/></g></svg>')


# diafragma: 6 hojas en molinete alrededor de un hexágono de radio R (R=1400 abierto, R=0 cerrado)
def _hojas(R, L=4200, cx=540, cy=960):
    V = [(cx + R * math.cos(math.radians(-90 + 60 * i)), cy + R * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
    U = []
    for i in range(6):
        a = math.radians(-90 + 60 * i); b = math.radians(-90 + 60 * (i + 1))
        dx, dy = math.cos(b) - math.cos(a), math.sin(b) - math.sin(a); n = math.hypot(dx, dy)
        U.append((dx / n, dy / n))
    out = []
    for i in range(6):
        v0, v1, u, up = V[i], V[(i + 1) % 6], U[i], U[i - 1]
        pts = [v0, v1, (v1[0] + L * u[0], v1[1] + L * u[1]), (v0[0] + L * up[0], v0[1] + L * up[1])]
        out.append(" ".join(f"{x:.1f},{y:.1f}" for x, y in pts))
    return out
AP_ABIERTO, AP_CERRADO = _hojas(1400), _hojas(0)
def diaf(id_, cerrado):
    pts = AP_CERRADO if cerrado else AP_ABIERTO
    return (f'<svg class="diaf" id="{id_}" viewBox="0 0 1080 1920" data-layout-allow-overlap data-layout-allow-occlusion><g class="g">'
            + "".join(f'<polygon id="{id_}-h{k}" points="{p}" fill="{NAVY if k % 2 else BLUE}"/>' for k, p in enumerate(pts)) + "</g></svg>")
def diaf_js(id_, t, cerrar, d):
    a, b = (AP_ABIERTO, AP_CERRADO) if cerrar else (AP_CERRADO, AP_ABIERTO)
    ease = "power2.in" if cerrar else "power3.out"
    js = "".join(f'      tl.fromTo("#{id_}-h{k}", {{ attr: {{ points: "{a[k]}" }} }}, {{ attr: {{ points: "{b[k]}" }}, duration: {d}, ease: "{ease}", immediateRender: false }}, {t});\n' for k in range(6))
    r0, r1 = (0, 60) if cerrar else (60, 120)
    js += f'      tl.fromTo("#{id_} .g", {{ rotation: {r0}, svgOrigin: "540 960" }}, {{ rotation: {r1}, duration: {d}, ease: "{ease}", immediateRender: false }}, {t});'
    return js


def ondas(id_, cx=540, cy=1300):
    cols = [LIME, NAVY, BLUE]
    return (f'<div class="ondas" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>'
            + "".join(f'<b style="left:{cx - 1500}px;top:{cy - 1500}px;background:{c}"></b>' for c in cols) + "</div>")


# rueda de la puerta de la bóveda (radios, aro y cubo); escala libre
def rueda(cx, cy, r, gid):
    rad = "".join(f'<path d="M{cx + r * 0.22 * math.cos(math.radians(a)):.1f} {cy + r * 0.22 * math.sin(math.radians(a)):.1f} L{cx + r * math.cos(math.radians(a)):.1f} {cy + r * math.sin(math.radians(a)):.1f}" stroke="#CAD2F8" stroke-width="{r * 0.11:.1f}" stroke-linecap="round"/>'
                  f'<circle cx="{cx + r * 1.06 * math.cos(math.radians(a)):.1f}" cy="{cy + r * 1.06 * math.sin(math.radians(a)):.1f}" r="{r * 0.13:.1f}" fill="#DEF989" stroke="#021242" stroke-width="{r * 0.04:.1f}"/>' for a in (45, 135, 225, 315))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r * 0.92:.1f}" fill="none" stroke="#0a1d8f" stroke-width="{r * 0.16:.1f}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.92:.1f}" fill="none" stroke="#CAD2F8" stroke-opacity=".5" stroke-width="{r * 0.04:.1f}"/>'
            f'<g id="{gid}">{rad}<circle cx="{cx}" cy="{cy}" r="{r * 0.26:.1f}" fill="#021242" stroke="#CAD2F8" stroke-width="{r * 0.05:.1f}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.1:.1f}" fill="#DEF989"/></g>')


def franjas(id_, cls):
    cols = [LIME, BLUE, NAVY, LAV, BLUE, LIME]
    return (f'<div class="franjas {cls}" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion><div class="in">'
            + "".join(f'<b style="top:{-192 + k * 384}px;background:{c}"></b>' for k, c in enumerate(cols)) + "</div></div>")


I_CAMPANA = '<path d="M50 12 C32 12 24 26 24 42 L24 60 L14 74 L86 74 L76 60 L76 42 C76 26 68 12 50 12 Z"/><path class="lima" d="M40 82 C42 90 58 90 60 82"/>'
I_CORAZON = '<path d="M50 88 C22 70 8 52 8 34 C8 20 19 10 32 10 C40 10 46 14 50 20 C54 14 60 10 68 10 C81 10 92 20 92 34 C92 52 78 70 50 88 Z"/><path class="lima" d="M33 44 L45 56 L67 34"/>'
ESTRELLA = "M50 0 C54 36 64 46 100 50 C64 54 54 64 50 100 C46 64 36 54 0 50 C36 46 46 36 50 0 Z"
LOGO = "assets/img/logo-prestaclick_transparente.png"
ISO = "assets/img/isotipo-prestaclick_transparente.png"
I_CHECK = '<path d="M20 52 L42 72 L80 30"/>'

# ---------------------------------------------------------------- S1 · Un préstamo no solo debe ser rápido, también tiene que darte tranquilidad. (T1, plano completo)
# Voz (local, energía): Un préstamo[0.10–0.72] no solo debe ser … rápido[1.52–1.70] también[1.76] tiene que darte[2.28]
#   tranquilidad[2.50–3.48]. Cara en y≈600–640: titulares por encima de y≈480.
ECG = [(0, 150), (330, 150), (362, 104), (392, 196), (424, 24), (458, 276), (492, 150), (560, 150), (588, 122), (616, 150), (1080, 150)]
ECG_D = "M" + " L".join(f"{x} {y}" for x, y in ECG)
ECG_LEN = round(sum(math.dist(ECG[i], ECG[i + 1]) for i in range(len(ECG) - 1)) + 2)
ECG_T = 0.42
ECG_KF = [{"x": ECG[i + 1][0], "y": ECG[i + 1][1], "duration": round(ECG_T * math.dist(ECG[i], ECG[i + 1]) / ECG_LEN, 4), "ease": "none"} for i in range(len(ECG) - 1)]
ONDA_D = "M0 150 " + " ".join(f"Q{67.5 + 270 * k} 100 {135 + 270 * k} 150 Q{202.5 + 270 * k} 200 {270 + 270 * k} 150" for k in range(5))
ONDA_LEN = 1470
comp6("s1", D[1], "", f"""
    <div class="mov" id="s1-mov">
      <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
      <div class="sombra"></div>
      {tt("s1-a", "un préstamo no solo debe ser", "rápido,", 110, 170)}
      {tt("s1-b", "también tiene que darte", "tranquilidad", 110, 130)}
      <div class="sombrab" id="s1-sb" style="top:1110px"></div>
      <svg class="pulso" id="s1-pul" viewBox="0 0 1080 300" style="top:1240px" data-layout-allow-overlap>
        <path id="s1-ecg" class="ecg" d="{ECG_D}"/>
        <g id="s1-ondw"><path id="s1-ond" class="ond" d="{ONDA_D}"/></g>
        <circle id="s1-pt" class="pt" cx="0" cy="0" r="16"/></svg>
    </div>
    {tij("s1-tj", "fuera")}
    <div class="flash" id="s1-fl"></div>""", f"""
      // apertura: el plano pasa de desenfocado a nítido
      tl.fromTo("#s1-cam", {{ scale: 1.07, filter: "blur(12px)", transformOrigin: "560px 640px" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }}, 0);
      FLASH(tl, "#s1-fl", 0.4);
      // un préstamo no solo debe ser rápido: golpe de cámara y la línea de pulso late deprisa
      SM(tl, "#s1-a", 0.10); BGR(tl, "#s1-a", 1.50);
      tl.to("#s1-cam", {{ scale: 1.2, duration: 0.2, ease: "expo.out" }}, 1.52);
      SBIN(tl, "#s1-sb", 1.36);
      HIDE(tl, "#s1-ecg", {ECG_LEN});
      tl.fromTo("#s1-ecg", {{ strokeDasharray: {ECG_LEN}, strokeDashoffset: {ECG_LEN} }}, {{ strokeDashoffset: 0, duration: {ECG_T}, ease: "none", immediateRender: false }}, 1.52);
      tl.fromTo("#s1-pt", {{ opacity: 1, x: 0, y: 150 }}, {{ keyframes: {json.dumps(ECG_KF)}, immediateRender: false }}, 1.52);
      tl.to("#s1-pt", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {r(1.52 + ECG_T)});
      OUT(tl, "#s1-a", 2.04);
      // también tiene que darte tranquilidad: el pulso se calma en una onda lima, la cámara se abre despacio
      SM(tl, "#s1-b", 2.12); BGT(tl, "#s1-b", 2.48, 0.85);
      tl.to("#s1-ecg", {{ scaleY: 0.06, opacity: 0, svgOrigin: "540 150", duration: 0.4, ease: "power2.inOut" }}, 2.40);
      HIDE(tl, "#s1-ond", {ONDA_LEN});
      tl.fromTo("#s1-ond", {{ strokeDasharray: {ONDA_LEN}, strokeDashoffset: {ONDA_LEN} }}, {{ strokeDashoffset: 0, duration: 0.8, ease: "sine.inOut", immediateRender: false }}, 2.50);
      tl.fromTo("#s1-ondw", {{ x: 0 }}, {{ x: -270, duration: {r(D[1] - 2.5)}, ease: "none", immediateRender: false }}, 2.50);
      tl.fromTo("#s1-ondw", {{ scaleY: 1, svgOrigin: "540 150" }}, {{ scaleY: 0.55, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }}, 2.60);
      tl.to("#s1-cam", {{ scale: 1.08, duration: 1.0, ease: "sine.inOut" }}, 2.50);
      TJ_OUT(tl, "#s1-tj", {r(D[1] - 0.32)});""")

# ---------------------------------------------------------------- S2 · Por eso, en Prestaclick cuidamos tus artículos y te damos las herramientas para tener el
#   control de tus créditos. (T2 en off: mano y cielo con el móvil → solo su audio, escena gráfica sobre radar azul noche)
# Voz (local, energía): Por[0.10] eso en … Prestaclick[0.56–1.22] cuidamos[1.32] tus[1.66] artículos[1.80–2.42] y[2.46] te[2.54]
#   damos[2.68] las[3.00] herramientas[3.18] para[3.78] tener[3.96] el[4.18] control[4.26] de[4.62] tus[4.76] créditos[4.86–5.38]
PTOS = [(140, 520), (930, 610), (220, 1560), (880, 1460), (520, 1760), (80, 1100), (1000, 1180)]
pts2 = "".join(f'<div class="pto" style="left:{x}px;top:{y}px"></div>' for x, y in PTOS)
cloche = ('<svg class="cloche" id="s2-clo" viewBox="0 0 880 520" data-layout-allow-overlap>'
          '<path d="M30 470 C30 170 210 52 440 52 C670 52 850 170 850 470 Z" fill="#ffffff" fill-opacity=".13" stroke="#ffffff" stroke-opacity=".85" stroke-width="7"/>'
          '<path d="M120 380 C120 230 210 140 330 108" fill="none" stroke="#ffffff" stroke-opacity=".8" stroke-width="18" stroke-linecap="round"/>'
          '<path d="M108 430 L108 412" fill="none" stroke="#ffffff" stroke-opacity=".8" stroke-width="18" stroke-linecap="round"/>'
          '<rect x="400" y="14" width="80" height="44" rx="20" fill="#DEF989" stroke="#021242" stroke-width="6"/>'
          '<rect x="0" y="462" width="880" height="34" rx="17" fill="#CAD2F8"/><rect x="40" y="492" width="800" height="22" rx="11" fill="#021242" fill-opacity=".7"/>'
          '<defs><clipPath id="s2-cc"><path d="M30 470 C30 170 210 52 440 52 C670 52 850 170 850 470 Z"/></clipPath></defs>'
          '<g clip-path="url(#s2-cc)"><rect id="s2-glint" x="-120" y="40" width="70" height="440" fill="#ffffff" fill-opacity=".35" transform="skewX(-18)"/></g></svg>')
HERR = [("s2-h1", I_BILLETE, 190, 880), ("s2-h2", I_CALEND, 890, 880), ("s2-h3", I_CAMPANA, 190, 1400), ("s2-h4", I_CAMARA, 890, 1400)]
herr = "".join(f'<div class="herr" id="{i}" style="left:{x}px;top:{y}px" data-layout-allow-overlap><svg viewBox="0 0 100 100">{ic}</svg></div>' for i, ic, x, y in HERR)
ARC_R, ARC_LEN = 222, 1047
def _pt(a, rr, c=290):
    return c + rr * math.sin(math.radians(a)), c - rr * math.cos(math.radians(a))
sx, sy = _pt(-135, ARC_R); ex, ey = _pt(135, ARC_R)
ARC_D = f"M{sx:.1f} {sy:.1f} A{ARC_R} {ARC_R} 0 1 1 {ex:.1f} {ey:.1f}"
mk = "".join(f'<path d="M{_pt(a, 258)[0]:.1f} {_pt(a, 258)[1]:.1f} L{_pt(a, 278)[0]:.1f} {_pt(a, 278)[1]:.1f}" stroke="#CAD2F8" stroke-opacity=".7" stroke-width="7" stroke-linecap="round"/>' for a in range(-135, 136, 15))
grip = "".join(f'<path d="M{_pt(a, 140)[0]:.1f} {_pt(a, 140)[1]:.1f} L{_pt(a, 156)[0]:.1f} {_pt(a, 156)[1]:.1f}" stroke="#CAD2F8" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 30))
dial = (f'<svg viewBox="0 0 580 580"><defs><radialGradient id="gKnob" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#ffffff"/>'
        f'<stop offset=".7" stop-color="#eef1ff"/><stop offset="1" stop-color="#CAD2F8"/></radialGradient></defs>{mk}'
        f'<path d="{ARC_D}" fill="none" stroke="#CAD2F8" stroke-opacity=".28" stroke-width="28" stroke-linecap="round"/>'
        f'<path id="s2-arc" d="{ARC_D}" fill="none" stroke="#DEF989" stroke-width="28" stroke-linecap="round" style="stroke-dasharray:{ARC_LEN};stroke-dashoffset:{ARC_LEN}"/>'
        f'<circle cx="290" cy="290" r="178" fill="#021242"/><circle cx="290" cy="290" r="166" fill="url(#gKnob)"/>'
        f'<g id="s2-knob">{grip}<path d="M290 236 L290 150" stroke="#021242" stroke-width="22" stroke-linecap="round"/>'
        f'<circle cx="290" cy="150" r="13" fill="#DEF989" stroke="#021242" stroke-width="5"/></g>'
        f'<circle cx="290" cy="290" r="34" fill="#002BE8"/><circle cx="290" cy="290" r="13" fill="#DEF989"/></svg>')
comp6("s2", D[2], f"""
    #s2-tel {{ left: 340px; top: 760px; }}""", f"""
    <div class="mov" id="s2-mov">
      <div class="radar" id="s2-bg" data-layout-allow-occlusion><div class="aros" id="s2-aros" data-layout-allow-overflow></div>{pts2}
        <img class="isoG" src="{ISO}" alt="" style="left:600px;top:1360px;width:620px" data-layout-allow-overflow></div>
      {tt("s2-a", "por eso, en", "", 610)}
      <div class="lgr" id="s2-lgr" style="top:720px" data-layout-allow-overlap></div>
      <div class="lgw" id="s2-lg" style="top:720px" data-layout-allow-overlap><div class="lgc"><img src="{LOGO}" alt="Prestaclick"><div class="brillo"></div></div></div>
      {tt("s2-b", "cuidamos tus", "artículos", 230, 160)}
      {objeto("s2-o1", O_CELULAR, 175, 1010, 200)}{objeto("s2-o2", O_LAPTOP, 440, 1010, 200)}{objeto("s2-o3", O_CAMARA, 705, 1010, 200)}
      {cloche}
      {tt("s2-c", "y te damos las", "herramientas", 230, 130)}
      <div class="tel" id="s2-tel" data-layout-allow-overlap><div class="pant"><div class="isla"></div>
        <img class="logo" src="{LOGO}" alt=""><img class="iso" src="{ISO}" alt=""></div></div>
      {herr}
      {ttx("s2-d", "para tener el", "control", 230, 170, sm2="de tus créditos")}
      <div class="aro" id="s2-aro" style="left:250px;top:860px;width:580px;height:580px" data-layout-allow-overlap></div>
      <div class="dial" id="s2-dial" data-layout-allow-overlap>{dial}</div>
    </div>
    {tij("s2-tj", "cubre")}
    {reloj("s2-rl", False)}""", f"""
      TJ_IN(tl, "#s2-tj");
      // radar que respira
      tl.fromTo("#s2-aros", {{ scale: 1, rotate: 0 }}, {{ scale: 1.12, rotate: 8, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s2-bg .pto", {{ opacity: 0.2 }}, {{ opacity: 0.8, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 3, stagger: 0.17, immediateRender: false }}, 0.2);
      // por eso, en Prestaclick: la tarjeta del logo gira en 3D y se asienta; aro lima
      SM(tl, "#s2-a", 0.10);
      tl.fromTo("#s2-lg", {{ opacity: 0, rotationX: -95, y: 40, transformPerspective: 1200, transformOrigin: "50% 0%" }}, {{ opacity: 1, rotationX: 0, y: 0, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, 0.52);
      tl.fromTo("#s2-lg .brillo", {{ x: 0 }}, {{ x: 1100, duration: 0.55, ease: "power2.inOut", immediateRender: false }}, 0.82);
      tl.fromTo("#s2-lgr", {{ opacity: 1, scale: 1 }}, {{ opacity: 0, scale: 1.22, duration: 0.45, ease: "power2.out", immediateRender: false }}, 0.70);
      OUT(tl, "#s2-a", 1.18);
      tl.to("#s2-lg", {{ opacity: 0, rotationX: 90, y: -40, transformPerspective: 1200, transformOrigin: "50% 100%", duration: 0.24, ease: "power2.in" }}, 1.12);
      // cuidamos tus artículos: tres artículos y la campana de cristal baja a protegerlos
      SM(tl, "#s2-b", 1.32); BG(tl, "#s2-b", 1.80, 0.03);
      ["#s2-o1", "#s2-o2", "#s2-o3"].forEach((s, k) => {{
        tl.fromTo(s, {{ opacity: 0, y: 90, scale: 0.5 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.7)", immediateRender: false }}, 1.34 + k * 0.07);
        tl.fromTo(s + " .brillo", {{ x: 0 }}, {{ x: 420, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 1.84 + k * 0.05); }});
      tl.fromTo("#s2-clo", {{ opacity: 0, y: -760 }}, {{ opacity: 1, y: 0, duration: 0.42, ease: "bounce.out", immediateRender: false }}, 1.60);
      tl.fromTo("#s2-glint", {{ x: 0 }}, {{ x: 1150, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 1.96);
      OUT(tl, "#s2-b", 2.34);
      tl.to("#s2-clo", {{ y: -900, opacity: 0, duration: 0.3, ease: "power2.in" }}, 2.32);
      tl.to(["#s2-o1", "#s2-o2", "#s2-o3"], {{ y: 260, opacity: 0, scale: 0.7, duration: 0.26, ease: "power2.in", stagger: 0.03 }}, 2.34);
      // y te damos las herramientas: sube el teléfono y suelta cuatro botones (pago, días, recordatorios, fotos)
      SM(tl, "#s2-c", 2.46); BG(tl, "#s2-c", 3.18, 0.025);
      tl.fromTo("#s2-tel", {{ opacity: 0, y: 520, rotate: -10, scale: 0.84, transformOrigin: "50% 50%" }}, {{ opacity: 1, y: 0, rotate: 0, scale: 0.84, duration: 0.55, ease: "expo.out", immediateRender: false }}, 2.56);
      {json.dumps([[i, 540 - x, 1160 - y] for i, _, x, y in HERR])}.forEach((h, k) => {{
        tl.fromTo("#" + h[0], {{ opacity: 0, x: h[1], y: h[2], scale: 0.2 }}, {{ opacity: 1, x: 0, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.6)", immediateRender: false }}, 3.16 + k * 0.05);
        tl.fromTo("#" + h[0] + " svg *", {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.4, ease: "power2.out", stagger: 0.04, immediateRender: false }}, 3.24 + k * 0.05);
        tl.to("#" + h[0], {{ x: h[1], y: h[2] - 10, scale: 0, opacity: 0, duration: 0.28, ease: "power3.in" }}, 3.80 + k * 0.02); }});
      OUT(tl, "#s2-c", 3.66);
      tl.to("#s2-tel", {{ y: 560, opacity: 0, rotate: 8, duration: 0.3, ease: "power2.in" }}, 3.70);
      // para tener el control de tus créditos: la perilla gira y el arco lima se llena (sin cifras)
      SM(tl, "#s2-d", 3.78); BG(tl, "#s2-d", 4.26, 0.035); SM2(tl, "#s2-d", 4.62);
      tl.fromTo("#s2-dial", {{ opacity: 0, scale: 0.6, rotate: -20 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }}, 3.84);
      tl.fromTo("#s2-knob", {{ rotation: -135, svgOrigin: "290 290" }}, {{ rotation: 100, duration: 0.62, ease: "back.out(1.3)", immediateRender: false }}, 4.26);
      tl.fromTo("#s2-arc", {{ strokeDashoffset: {ARC_LEN} }}, {{ strokeDashoffset: {round(ARC_LEN * (1 - 235 / 270))}, duration: 0.62, ease: "back.out(1.3)", immediateRender: false }}, 4.26);
      tl.fromTo("#s2-dial", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.1, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 4.78);
      tl.fromTo("#s2-aro", {{ opacity: 1, scale: 0.9 }}, {{ opacity: 0, scale: 1.3, duration: 0.5, ease: "power2.out", immediateRender: false }}, 4.80);
      RL_OUT(tl, "#s2-rl", {r(D[2] - 0.32)}, 0.3);""")

# ---------------------------------------------------------------- S3 · Conoce cuánto tienes que pagar y cuántos días te quedan. (T3, plano medio)
# Voz (local, energía): Conoce[0.02] cuánto[0.39] tienes[0.96] que[1.22] pagar[1.36] y[1.74] cuántos[1.88] días[2.18] te[2.42]
#   quedan[2.54–2.88]. Cara alta (ojos y≈425): cámara 1,2 desde arriba → cabeza desde y≈380.
lupa = ('<svg class="lupa" id="s3-lupa" viewBox="0 0 250 250" data-layout-allow-overlap>'
        '<path d="M150 150 L226 226" stroke="#021242" stroke-width="30" stroke-linecap="round"/>'
        '<path d="M150 150 L226 226" stroke="#002BE8" stroke-width="14" stroke-linecap="round"/>'
        '<circle cx="96" cy="96" r="80" fill="#CAD2F8" fill-opacity=".38" stroke="#021242" stroke-width="18"/>'
        '<path d="M50 80 C56 58 72 46 92 42" fill="none" stroke="#ffffff" stroke-width="12" stroke-linecap="round" stroke-opacity=".9"/></svg>')
VIDRIO = "M70 40 L230 40 C230 130 165 190 158 220 C165 250 230 310 230 400 L70 400 C70 310 135 250 142 220 C135 190 70 130 70 40 Z"
arena = ('<svg class="arena" id="s3-are" viewBox="0 0 300 440" data-layout-allow-overlap>'
         '<g id="s3-gir">'
         '<path d="M84 384 L216 384 L150 228 Z" fill="#DEF989" id="s3-sa"/>'
         f'<path d="{VIDRIO}" fill="#ffffff" fill-opacity=".2" stroke="#ffffff" stroke-width="7" stroke-linejoin="round"/>'
         '<rect x="34" y="34" width="16" height="372" rx="8" fill="#021242"/><rect x="250" y="34" width="16" height="372" rx="8" fill="#021242"/>'
         '<rect x="14" y="0" width="272" height="40" rx="14" fill="#021242"/><rect x="14" y="400" width="272" height="40" rx="14" fill="#021242"/>'
         '<rect x="30" y="12" width="240" height="8" rx="4" fill="#CAD2F8" fill-opacity=".4"/><rect x="30" y="420" width="240" height="8" rx="4" fill="#CAD2F8" fill-opacity=".4"/></g>'
         '<g id="s3-sb2" style="opacity:0"><path id="s3-st" d="M84 56 L216 56 L150 212 Z" fill="#DEF989"/>'
         '<rect id="s3-chorro" x="147" y="214" width="6" height="172" rx="3" fill="#DEF989"/>'
         '<path id="s3-mon" d="M70 386 L230 386 L150 316 Z" fill="#DEF989"/></g></svg>')
comp6("s3", D[3], "", f"""
    <div class="mov" id="s3-mov">
      <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
      <div class="sombra"></div>
      {tt("s3-a", "conoce cuánto tienes que", "pagar", 90, 170)}
      {tt("s3-b", "y cuántos días te", "quedan", 90, 170)}
      <div class="sombrab" id="s3-sb" style="top:1100px;height:700px"></div>
      <div class="recibo" id="s3-rec" data-layout-allow-overlap><div class="cab"><i></i><b></b></div>
        <i class="ln" style="top:122px;width:420px"></i><i class="ln" style="top:166px;width:300px"></i>
        <div class="monto"><i id="s3-mi"></i><b></b></div></div>
      {lupa}
      {arena}
    </div>
    {reloj("s3-rl", True)}
    {diaf("s3-ap", False)}""", f"""
      RL_IN(tl, "#s3-rl");
      tl.fromTo("#s3-cam", {{ scale: 1.2, transformOrigin: "540px 0px" }}, {{ scale: 1.26, duration: {D[3]}, ease: "none", immediateRender: false }}, 0);
      // conoce cuánto tienes que pagar: la lupa recorre la tarjeta de pago y en «pagar» se marca el importe (sin cifras)
      SM(tl, "#s3-a", 0.04); BG(tl, "#s3-a", 1.32, 0.035);
      SBIN(tl, "#s3-sb", 0.2);
      tl.fromTo("#s3-rec", {{ opacity: 0, y: 140, rotate: 5 }}, {{ opacity: 1, y: 0, rotate: -2, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }}, 0.30);
      tl.fromTo("#s3-rec .ln", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.3, ease: "power2.out", stagger: 0.07, immediateRender: true }}, 0.55);
      tl.fromTo("#s3-lupa", {{ opacity: 1, x: -300, y: 1180, rotate: -20 }}, {{ keyframes: [ {{ x: 300, y: 1150, rotate: 0, duration: 0.42, ease: "power3.out" }},
        {{ x: 470, y: 1200, duration: 0.3, ease: "sine.inOut" }}, {{ x: 360, y: 1262, duration: 0.3, ease: "sine.inOut" }} ], immediateRender: false }}, 0.40);
      tl.fromTo("#s3-lupa", {{ scale: 1 }}, {{ scale: 1.14, duration: 0.1, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 1.36);
      tl.fromTo("#s3-mi", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.36, ease: "power3.out", immediateRender: false }}, 1.38);
      OUT(tl, "#s3-a", 1.68);
      tl.to("#s3-rec", {{ x: -900, opacity: 0, duration: 0.28, ease: "power2.in" }}, 1.58);
      tl.to("#s3-lupa", {{ x: -540, opacity: 0, duration: 0.28, ease: "power2.in" }}, 1.61);
      // y cuántos días te quedan: el reloj de arena se voltea en «días» y la arena empieza a caer
      SM(tl, "#s3-b", 1.78); BG(tl, "#s3-b", 2.54, 0.04);
      tl.fromTo("#s3-are", {{ opacity: 0, scale: 0.4, y: 80 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(1.7)", immediateRender: false }}, 1.80);
      tl.fromTo("#s3-gir", {{ rotation: 0, svgOrigin: "150 220" }}, {{ rotation: 180, duration: 0.38, ease: "power3.inOut", immediateRender: false }}, 2.18);
      tl.fromTo("#s3-sa", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.01, immediateRender: false }}, 2.56);
      tl.fromTo("#s3-sb2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, immediateRender: false }}, 2.56);
      tl.fromTo("#s3-st", {{ scale: 1, svgOrigin: "150 212" }}, {{ scale: 0.5, duration: {r(D[3] - 2.56)}, ease: "none", immediateRender: false }}, 2.56);
      tl.fromTo("#s3-mon", {{ scale: 0, svgOrigin: "150 386" }}, {{ scale: 0.75, duration: {r(D[3] - 2.56)}, ease: "power1.out", immediateRender: false }}, 2.56);
      tl.fromTo("#s3-chorro", {{ scaleY: 0, svgOrigin: "150 214" }}, {{ scaleY: 1, duration: 0.14, ease: "power2.in", immediateRender: false }}, 2.56);
{diaf_js("s3-ap", r(D[3] - 0.32), True, 0.3)}""")

# ---------------------------------------------------------------- S4 · Y también recibe recordatorios y consulta fotografías de tus artículos. (T4, plano medio corto)
# Voz (local, energía): Y también[0.06] recibe[0.30] recordatorios[0.48–1.16] y consulta[1.18] fotografías[1.70–2.18] de[2.20]
#   tus[2.46] artículos[2.66–3.20]. Cara (ojos y≈480): cámara 1,12 desde arriba → cabeza desde y≈425.
NOTI = [("s4-n1", 1120), ("s4-n2", 1290), ("s4-n3", 1460)]
noti = "".join(f'<div class="noti" id="{i}" style="top:{y}px" data-layout-allow-overlap><div class="ic"><svg viewBox="0 0 100 100">{I_CAMPANA}</svg></div>'
               f'<div class="tx"><b>Recordatorio</b><i style="width:{w}px"></i></div><i class="pt"></i></div>' for (i, y), w in zip(NOTI, (380, 300, 340)))
FOTOS = [("s4-f1", O_CELULAR, -270, 40, -13), ("s4-f2", O_AUDIFONOS, 0, -10, 2), ("s4-f3", O_CAMARA, 270, 40, 14)]
fotos = "".join(f'<div class="foto" id="{i}" data-layout-allow-overlap><div class="img"><svg viewBox="0 0 100 100" id="{i}-o">{_estilo(o)}</svg></div><i class="pie"></i></div>' for i, o, *_ in FOTOS)
comp6("s4", D[4], "", f"""
    <div class="mov" id="s4-mov">
      <div class="cam" id="s4-cam">{vid("s4-v", V(4), D[4])}</div>
      <div class="sombra"></div>
      {tt("s4-a", "y también recibe", "recordatorios", 90, 118)}
      {ttx("s4-b", "y consulta", "fotografías", 90, 128, sm2="de tus artículos")}
      <div class="sombrab" id="s4-sb" style="top:1060px;height:720px"></div>
      {noti}
      {fotos}
    </div>
    <div class="destello" id="s4-des"></div>
    {diaf("s4-ap", True)}
    <div class="flash" id="s4-fl"></div>
    {ondas("s4-on")}""", f"""
{diaf_js("s4-ap", 0, False, 0.42)}
      FLASH(tl, "#s4-fl", 0.7);
      tl.fromTo("#s4-cam", {{ scale: 1.12, transformOrigin: "540px 0px" }}, {{ scale: 1.18, duration: {D[4]}, ease: "none", immediateRender: false }}, 0);
      // y también recibe recordatorios: las notificaciones se apilan y la campana suena
      SM(tl, "#s4-a", 0.06); BG(tl, "#s4-a", 0.48, 0.022);
      SBIN(tl, "#s4-sb", 0.3);
      ["#s4-n1", "#s4-n2", "#s4-n3"].forEach((s, k) => {{
        tl.fromTo(s, {{ opacity: 0, y: -70, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.36, ease: "back.out(1.8)", immediateRender: false }}, 0.48 + k * 0.14);
        tl.fromTo(s + " .ic svg", {{ rotate: 0, transformOrigin: "50% 12%" }}, {{ keyframes: [ {{ rotate: 18, duration: 0.06 }}, {{ rotate: -16, duration: 0.07 }}, {{ rotate: 10, duration: 0.06 }}, {{ rotate: 0, duration: 0.07 }} ], immediateRender: false }}, 0.58 + k * 0.14);
        tl.fromTo(s + " .pt", {{ scale: 0 }}, {{ scale: 1, duration: 0.24, ease: "back.out(3)", immediateRender: false }}, 0.62 + k * 0.14); }});
      OUT(tl, "#s4-a", 1.08);
      tl.to(["#s4-n1", "#s4-n2", "#s4-n3"], {{ x: 980, opacity: 0, duration: 0.26, ease: "power3.in", stagger: 0.04 }}, 1.06);
      // y consulta fotografías de tus artículos: destello de cámara y las fotos instantáneas se abren en abanico
      SM(tl, "#s4-b", 1.18); BG(tl, "#s4-b", 1.70, 0.028); SM2(tl, "#s4-b", 2.22);
      tl.fromTo("#s4-des", {{ opacity: 0.95 }}, {{ opacity: 0, duration: 0.34, ease: "power2.out", immediateRender: false }}, 1.66);
      {json.dumps([[i, x, y, a] for i, _, x, y, a in FOTOS])}.forEach((f, k) => {{
        tl.fromTo("#" + f[0], {{ opacity: 0, x: 0, y: 120, rotate: 0, scale: 0.5 }}, {{ opacity: 1, x: f[1], y: f[2], rotate: f[3], scale: 1, duration: 0.5, ease: "back.out(1.5)", immediateRender: false }}, 1.70 + k * 0.06);
        tl.fromTo("#" + f[0] + "-o", {{ scale: 1, transformOrigin: "50% 50%" }}, {{ scale: 1.14, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 2.66 + k * 0.06);
        tl.to("#" + f[0], {{ y: f[2] - 16, duration: 0.8, ease: "sine.inOut" }}, 2.22 + k * 0.06); }});
      tl.fromTo("#s4-on b", {{ scale: 0 }}, {{ scale: 1, duration: 0.34, ease: "power2.in", stagger: 0.06, immediateRender: false }}, {r(D[4] - 0.46)});""")

# ---------------------------------------------------------------- S5 · Nosotros mantenemos tus artículos protegidos y bien cuidados, en un ambiente de custodia seguro.
#   (T6 en off: cielo de Cusco con el móvil → solo su audio, escena gráfica azul)
# Voz (local, energía): Nosotros[0.09] mantenemos[0.41] tus[1.00] artículos[1.11] protegidos[1.62] y[2.15] bien[2.26]
#   cuidados[2.48–3.02] en[2.98] un[3.11] ambiente[3.22] de[3.74] custodia[3.86] seguro[4.38–4.88]
def _hex(R, cx=450, cy=400, rot=0):
    return " ".join(f"{cx + R * math.cos(math.radians(rot + 60 * i)):.1f},{cy + R * math.sin(math.radians(rot + 60 * i)):.1f}" for i in range(6))
panal = ""
for fi in range(-6, 7):
    for co in range(-5, 6):
        hx, hy = 450 + co * 66, 400 + fi * 76 + (38 if co % 2 else 0)
        panal += f'<polygon points="{_hex(40, hx, hy)}"/>'
HEX_LEN = round(6 * 430) + 4
hexa = ('<svg class="hexa" id="s5-hex" viewBox="0 0 900 800" data-layout-allow-overlap><defs>'
        f'<clipPath id="s5-hc"><polygon points="{_hex(430)}"/></clipPath></defs>'
        f'<polygon points="{_hex(430)}" fill="#DEF989" fill-opacity=".07" id="s5-hf" style="opacity:0"/>'
        f'<g id="s5-pan" style="opacity:0" clip-path="url(#s5-hc)" fill="none" stroke="#DEF989" stroke-opacity=".3" stroke-width="3">{panal}</g>'
        f'<polygon id="s5-hl" points="{_hex(430)}" fill="none" stroke="#DEF989" stroke-width="12" stroke-linejoin="round" style="filter:drop-shadow(0 0 14px rgba(222,249,137,.8))"/></svg>')
CHISPAS = [(150, 930, 0.9), (880, 960, 0.7), (110, 1250, 0.6), (900, 1260, 1.0), (330, 900, 0.55), (690, 1270, 0.65)]
chispas = "".join(f'<svg class="chispa" id="s5-c{k}" viewBox="0 0 100 100" style="left:{x}px;top:{y}px" data-layout-allow-overlap><path d="{ESTRELLA}" fill="{LIME if k % 2 else "#ffffff"}"/></svg>' for k, (x, y, s) in enumerate(CHISPAS))
puerta_svg = ('<svg viewBox="0 0 480 480">' + rueda(240, 240, 120, "s5-rue")
              + '<rect x="-14" y="70" width="34" height="80" rx="12" fill="#021242"/><rect x="-14" y="330" width="34" height="80" rx="12" fill="#021242"/>'
              + '<circle id="s5-luz" cx="410" cy="70" r="20" fill="#CAD2F8" stroke="#021242" stroke-width="6"/></svg>')
comp6("s5", D[5], f"""
    .azul .orbe {{ opacity: .55; }}
    .tapa {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; background: {BLUE}; }}
    #s5-a .sm {{ font-size: 50px; }}""", f"""
    <div class="mov" id="s5-mov">
      <div class="azul" id="s5-bg" data-layout-allow-occlusion><div class="muro"></div><div class="piso" data-layout-allow-overflow></div>
        <div class="orbe" data-layout-allow-overflow style="left:-200px;top:300px;width:700px;height:700px;background:rgba(222,249,137,.22)"></div>
        <div class="orbe" data-layout-allow-overflow style="left:560px;top:1300px;width:700px;height:700px;background:rgba(202,210,248,.3)"></div></div>
      {tt("s5-a", "nosotros mantenemos tus artículos", "protegidos", 220, 150, cls="lim")}
      {tt("s5-b", "y bien", "cuidados,", 220, 160, cls="lim")}
      {tt("s5-c", "en un ambiente de", "custodia", 240, 160, chip="seguro", chsize=120, cls="lim")}
      <div class="boveda" id="s5-bov" data-layout-allow-overlap><div class="cuerpo"></div><div class="hueco"></div>
        <i class="pata" style="left:70px"></i><i class="pata" style="right:70px"></i></div>
      {hexa}
      {objeto("s5-o1", O_CELULAR, 165, 1000, 200)}{objeto("s5-o2", O_AUDIFONOS, 440, 1000, 200)}{objeto("s5-o3", O_CAMARA, 715, 1000, 200)}
      <div class="escu" id="s5-esc" data-layout-allow-overlap><svg viewBox="0 0 100 100">{I_ESCUDO}</svg></div>
      {chispas}
      <div class="puerta" id="s5-pue" data-layout-allow-overlap><div class="hoja"></div>{puerta_svg}</div>
      <div class="aro" id="s5-aro" style="left:660px;top:960px;width:100px;height:100px" data-layout-allow-overlap></div>
    </div>
    <div class="tapa" id="s5-tapa"></div>
    <div class="puertaG" id="s5-pg"><svg viewBox="0 0 1080 1920">{rueda(540, 960, 300, "s5-rg")}</svg></div>""", f"""
      // llegan las ondas: el último azul se abre desde el centro
      tl.fromTo("#s5-tapa", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.36, ease: "power2.out", immediateRender: false }}, 0.02);
      tl.fromTo("#s5-bg", {{ scale: 1.08 }}, {{ scale: 1, duration: {D[5]}, ease: "none", immediateRender: false }}, 0);
      // nosotros mantenemos tus artículos protegidos: escudo hexagonal de panal alrededor de los artículos
      SM(tl, "#s5-a", 0.09); BG(tl, "#s5-a", 1.62, 0.03);
      ["#s5-o1", "#s5-o2", "#s5-o3"].forEach((s, k) => {{
        tl.fromTo(s, {{ opacity: 0, y: 70, scale: 0.4, rotate: -12 + k * 12 }}, {{ opacity: 1, y: 0, scale: 1, rotate: 0, duration: 0.42, ease: "back.out(1.8)", immediateRender: false }}, 1.06 + k * 0.07);
        tl.to(s, {{ y: -10, duration: 0.7, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 1.6 + k * 0.1); }});
      HIDE(tl, "#s5-hl", {HEX_LEN});
      tl.fromTo("#s5-hl", {{ strokeDasharray: {HEX_LEN}, strokeDashoffset: {HEX_LEN} }}, {{ strokeDashoffset: 0, duration: 0.42, ease: "power2.inOut", immediateRender: false }}, 1.60);
      tl.fromTo(["#s5-pan", "#s5-hf"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }}, 1.86);
      tl.fromTo("#s5-hex", {{ scale: 1, transformOrigin: "50% 50%" }}, {{ scale: 1.04, duration: 0.12, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, 2.02);
      tl.fromTo("#s5-esc", {{ opacity: 0, scale: 0, rotate: -40 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.4, ease: "back.out(2)", immediateRender: false }}, 1.78);
      tl.fromTo("#s5-esc svg *", {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.05, immediateRender: false }}, 1.86);
      OUT(tl, "#s5-a", 2.06);
      // y bien cuidados: destellos y brillo sobre los artículos
      SM(tl, "#s5-b", 2.15); BG(tl, "#s5-b", 2.48, 0.035);
      {json.dumps([s for *_, s in CHISPAS])}.forEach((s, k) => {{
        tl.fromTo("#s5-c" + k, {{ opacity: 0, scale: 0, rotate: -45 }}, {{ keyframes: [ {{ opacity: 1, scale: s, rotate: 0, duration: 0.24, ease: "back.out(2.5)" }}, {{ opacity: 0, scale: 0, rotate: 45, duration: 0.3, ease: "power2.in", delay: 0.18 }} ], immediateRender: false }}, 2.46 + k * 0.05); }});
      ["#s5-o1", "#s5-o2", "#s5-o3"].forEach((s, k) => {{ tl.fromTo(s + " .brillo", {{ x: 0 }}, {{ x: 420, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 2.50 + k * 0.06); }});
      OUT(tl, "#s5-b", 2.88);
      tl.to(["#s5-hex", "#s5-esc"], {{ opacity: 0, scale: 1.15, duration: 0.3, ease: "power2.in" }}, 2.86);
      // en un ambiente de custodia seguro: la bóveda guarda los artículos, cierra la puerta, gira la rueda y se enciende la luz lima
      SM(tl, "#s5-c", 2.98); BG(tl, "#s5-c", 3.86, 0.035); CHIP(tl, "#s5-c", 4.38);
      tl.fromTo("#s5-bov", {{ opacity: 0, y: 260, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "expo.out", immediateRender: false }}, 2.96);
      tl.fromTo("#s5-pue", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.06, ease: "none", immediateRender: false }}, 3.56);
      tl.fromTo("#s5-pue", {{ rotationY: -96, transformPerspective: 1600, transformOrigin: "0% 50%" }}, {{ rotationY: 0, duration: 0.26, ease: "power3.in", immediateRender: false }}, 3.62);
      {json.dumps([[s, 540 - (x + 100), 1180 - (1000 + 100)] for s, x in (("#s5-o1", 165), ("#s5-o2", 440), ("#s5-o3", 715))])}.forEach((o, k) => {{
        tl.to(o[0], {{ x: o[1], y: o[2], scale: 0.3, opacity: 0, duration: 0.34, ease: "power3.in" }}, 3.16 + k * 0.08); }});
      SHAKE(tl, "#s5-mov", 3.88);
      tl.fromTo("#s5-rue", {{ rotation: 0, svgOrigin: "240 240" }}, {{ rotation: 225, duration: 0.42, ease: "back.out(1.4)", immediateRender: false }}, 4.02);
      tl.fromTo("#s5-luz", {{ fill: "{LAV}" }}, {{ fill: "{LIME}", duration: 0.08, ease: "none", immediateRender: false }}, 4.38);
      tl.fromTo("#s5-aro", {{ opacity: 1, scale: 0.5, x: 0, y: 0 }}, {{ opacity: 0, scale: 2.2, duration: 0.42, ease: "power2.out", immediateRender: false }}, 4.38);
      // zoom a la rueda de la bóveda y la puerta llena la pantalla
      tl.to("#s5-mov", {{ scale: 5, filter: "blur(10px)", transformOrigin: "540px 1180px", duration: 0.3, ease: "power3.in" }}, {r(D[5] - 0.30)});
      tl.fromTo("#s5-pg", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.14, ease: "power1.in", immediateRender: false }}, {r(D[5] - 0.16)});
      tl.fromTo("#s5-rg", {{ rotation: 0, svgOrigin: "540 960" }}, {{ rotation: 60, duration: 0.16, ease: "none", immediateRender: false }}, {r(D[5] - 0.16)});""")

# ---------------------------------------------------------------- S6 · Más seguridad y más confianza. Así es, Prestaclick. (T7, plano completo)
# Voz (local, energía): más[0.06] seguridad[0.22] y[0.76] más[0.86] confianza[1.16–1.78] Así[1.80] es[1.94]
#   Prestaclick[2.20–2.80]. Cara en y≈600–640: titulares por encima de y≈500.
def med(id_, icon, x, y):
    return (f'<div class="med" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap><svg class="orb" viewBox="0 0 250 250">'
            f'<circle cx="125" cy="125" r="120"/></svg><div class="dis"><svg viewBox="0 0 100 100">{icon}</svg></div></div>')
comp6("s6", D[6], "", f"""
    <div class="mov" id="s6-mov">
      <div class="cam" id="s6-cam">{vid("s6-v", V(6), D[6])}</div>
      <div class="sombra" style="height:760px"></div>
      {tt("s6-a", "más", "seguridad", 80, 128)}
      {tt("s6-b", "y más", "confianza.", 290, 128)}
      {tt("s6-c", "así es,", "", 200)}
      <div class="lgr" id="s6-lgr" style="top:300px" data-layout-allow-overlap></div>
      <div class="lgw" id="s6-lg" style="top:300px" data-layout-allow-overlap><div class="lgc"><img src="{LOGO}" alt="Prestaclick"><div class="brillo"></div></div></div>
      <div class="sombrab" id="s6-sb" style="top:1060px;height:640px"></div>
      {med("s6-m1", I_ESCUDO, 70, 1150)}{med("s6-m2", I_CORAZON, 760, 1150)}
    </div>
    <div class="sombraP" id="s6-sp"></div>
    <div class="puertaG" id="s6-pg" style="opacity:1"><svg viewBox="0 0 1080 1920">{rueda(540, 960, 300, "s6-rg")}</svg></div>
    {franjas("s6-fr", "fuera")}""", f"""
      // la puerta de la bóveda se abre (bisagra a la izquierda) y aparece ella
      tl.fromTo("#s6-pg", {{ rotationY: 0, transformPerspective: 1800, transformOrigin: "0% 50%" }}, {{ rotationY: -100, duration: 0.55, ease: "power2.inOut", immediateRender: false }}, 0.04);
      tl.fromTo("#s6-rg", {{ rotation: 60, svgOrigin: "540 960" }}, {{ rotation: 150, duration: 0.3, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s6-pg", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.08, ease: "none", immediateRender: false }}, 0.52);
      tl.fromTo("#s6-sp", {{ opacity: 0.7 }}, {{ opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, 0.04);
      tl.fromTo("#s6-cam", {{ scale: 1.24, transformOrigin: "540px 640px" }}, {{ scale: 1.12, duration: 0.6, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s6-cam", {{ scale: 1.2, duration: {r(D[6] - 0.6)}, ease: "none" }}, 0.6);
      // más seguridad y más confianza: titular en dos pisos y medallas de escudo y corazón con check
      SM(tl, "#s6-a", 0.08); BG(tl, "#s6-a", 0.22, 0.03);
      SM(tl, "#s6-b", 0.76); BG(tl, "#s6-b", 1.16, 0.03);
      SBIN(tl, "#s6-sb", 0.2);
      [["#s6-m1", 0.24], ["#s6-m2", 1.16]].forEach((m) => {{
        tl.fromTo(m[0], {{ opacity: 0, scale: 0, rotate: -90 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.9)", immediateRender: false }}, m[1]);
        tl.fromTo(m[0] + " .dis svg *", {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.06, immediateRender: false }}, m[1] + 0.1);
        tl.fromTo(m[0] + " svg.orb", {{ rotate: 0 }}, {{ rotate: 120, duration: 1.6, ease: "none", immediateRender: false }}, m[1]); }});
      OUT(tl, "#s6-a", 1.66); OUT(tl, "#s6-b", 1.68);
      tl.to(["#s6-m1", "#s6-m2"], {{ opacity: 0, scale: 0.6, filter: "blur(6px)", duration: 0.24, ease: "power2.in", stagger: 0.03 }}, 1.66);
      SBOUT(tl, "#s6-sb", 1.7);
      // así es, Prestaclick: el logo se estampa como un sello
      SM(tl, "#s6-c", 1.80);
      tl.fromTo("#s6-lg", {{ opacity: 0, scale: 2.4, rotate: -14 }}, {{ opacity: 1, scale: 1, rotate: -3, duration: 0.2, ease: "power3.in", immediateRender: false }}, 2.18);
      tl.fromTo("#s6-lgr", {{ opacity: 1, scale: 1, rotate: -3 }}, {{ opacity: 0, scale: 1.3, rotate: -3, duration: 0.42, ease: "power2.out", immediateRender: false }}, 2.38);
      tl.fromTo("#s6-lg .brillo", {{ x: 0 }}, {{ x: 1100, duration: 0.5, ease: "power2.inOut", immediateRender: false }}, 2.44);
      SHAKE(tl, "#s6-mov", 2.38);
      // franjas diagonales hacia la imagen de cierre
      tl.fromTo("#s6-fr b", {{ x: 2800 }}, {{ x: 0, duration: 0.32, ease: "power3.in", stagger: 0.025, immediateRender: false }}, {r(D[6] - 0.46)});""")

# ---------------------------------------------------------------- S7 · cierre: imagen del cliente (al final de todos los vídeos)
comp6("s7", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s7-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}""", f"""
    <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    {franjas("s7-fr", "cubre")}""", f"""
      // las franjas siguen su camino y descubren la imagen de cierre
      tl.fromTo("#s7-fr b", {{ x: 0 }}, {{ x: -2800, duration: 0.5, ease: "power3.inOut", stagger: 0.03, immediateRender: false }}, 0.02);
      tl.fromTo("#s7-img", {{ scale: 1.08 }}, {{ scale: 1.0, duration: 0.8, ease: "expo.out", immediateRender: false }}, 0.1);
      tl.to("#s7-img", {{ scale: 1.03, duration: {r(CIERRE - 0.9)}, ease: "none" }}, 0.9);""")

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
    <title>Prestaclick — Préstamo rápido y con tranquilidad (vídeo 6, v002)</title>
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
      <!-- Voz + música (bajo la voz) + efectos Mixkit nuevos -->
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
