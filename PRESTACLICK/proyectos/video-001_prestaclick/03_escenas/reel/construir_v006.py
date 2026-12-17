"""Genera las composiciones HyperFrames del vídeo 1 de Prestaclick: «¿Tienes un negocio y te falta capital…?», v006.

v006: animaciones atenuadas sin perder dinamismo (menos rebote, zoom y desenfoque de corte más suaves, destellos más bajos,
baldosas que giran y flotan menos) y efectos −15 % (mezcla_v005).
v005: T2 recortada desde 1.30 s (sin nada de la voz de hombre): S2 dura 1.05 s menos y sus animaciones se adelantan; audio mezcla_v004.
v004: audio mezcla_v003 (sin la voz de hombre de fondo cerca de 0:04); imagen igual que v003.
v003: S4 con las baldosas equilibradas (cuadrícula 2×2 simétrica, colores en damero, entrada en zigzag a ritmo de 0,25 s; «garantía» con escudo y candado en espejo); audio mezcla_v002.
v002: T2 es voz en off: no se muestra su imagen (la mano); solo se usa su audio y la escena crema ocupa todo el tramo.

Método (el mismo de Habita): EDL por transcripción palabra a palabra (../../edl.json, ../../01_transcripcion/palabras_montaje.json).
Marca (../../../../MARCA/MARCA.md): Rubik; azul noche #021242, azul eléctrico #002BE8, lima #DEF989, lavanda #CAD2F8, crema #F8F7F4.
Estilo (referencias del usuario, ../../../../REFERENCIAS/REFERENCIAS.md):
- Ref 01: titulares grandes arriba (frase pequeña + palabra grande), subtítulo de UNA palabra a media altura.
- Ref 02: escenas de fondo crema con iconos «3D» en baldosas (aquí en azul eléctrico de marca) y lista de puntos.
- Firma de marca: la palabra clave va en la caja lima ligeramente girada del logo («click»), y el cursor del isotipo hace clic.
Las caras (y≈480–760 en todas las tomas) quedan libres: titulares en la franja superior (y 150–470), iconos a los lados.
Datos: solo lo que dice la voz (préstamos de hasta dos mil soles) y el contacto de la imagen de cierre del cliente (917 661 758).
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

# ---------------------------------------------------------------- S1 · gancho (T1: camina hacia cámara, corona navideña a la derecha)
# Voz (local): ¿Tienes[0.15] un[0.52] negocio[0.65] y[1.13] te[1.25] falta[1.35] capital[1.62] para[2.09] esta[2.37] campaña[2.65] navideña?[3.14]
comp("s1", D[1], "", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), D[1])}</div>
    <div class="sombra"></div>
    {tt("s1-a", "¿tienes un", "negocio?", 230, 160)}
    {tt("s1-b", "y te falta", "", 230, chip="capital", chsize=160)}
    {tt("s1-c", "para esta campaña", "", 215, chip="navideña", chsize=120)}
    {tile("s1-t1", I_TIENDA, 70, 1020)}
    {tile("s1-t2", I_BILLETE, 70, 1020, cls="lima")}
    {tile("s1-t3", I_REGALO, 70, 1020)}
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo("#s1-cam", {{ scale: 1.0, transformOrigin: "540px 620px" }}, {{ scale: 1.08, duration: {D[1]}, ease: "none", immediateRender: false }}, 0);
      tl.fromTo("#s1-fl", {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, 0);
      SM(tl, "#s1-a", 0.15); BG(tl, "#s1-a", 0.62);
      TILE(tl, "#s1-t1", 0.65);
      OUT(tl, "#s1-a", 1.08); TOUT(tl, "#s1-t1", 1.45);
      SM(tl, "#s1-b", 1.13); CHIP(tl, "#s1-b", 1.58);
      TILE(tl, "#s1-t2", 1.62, 12);
      OUT(tl, "#s1-b", 2.04); TOUT(tl, "#s1-t2", 2.6);
      SM(tl, "#s1-c", 2.12); CHIP(tl, "#s1-c", 3.10, 0.03);
      TILE(tl, "#s1-t3", 2.65, -10);
      tl.to("#s1-fl", {{ opacity: 0.55, duration: 0.2, ease: "power2.in" }}, {r(D[1] - 0.2)});""")

# ---------------------------------------------------------------- S2 · más mercadería, productos, oportunidades… más capital (T2 «off»: mano y luego cielo)
# Voz (local): más[0.10] mercadería[0.49] más[2.09] productos[2.31] más[2.81] oportunidades[3.00] de[3.66] venta[3.79]
#   y[4.09] para[4.36] todo[4.63] esto[4.79] necesitas[5.09] más[5.57] capital[5.95]
# 0–1.95: la mano en la plaza; 1.95: entra la escena crema de la ref 02 (lista con baldosas) desde abajo.
ROW = lambda i, icon, txt, y, cls="": (
    f'<div class="row" id="s2-r{i}" style="top:{y}px" data-layout-allow-overlap>{tile(f"s2-rt{i}", icon, 0, 0, 190, cls)}'
    f'<div class="lbl">{txt}</div></div>')
comp("s2", D[2], f"""
    .row {{ position: absolute; left: 100px; width: 900px; height: 190px; opacity: 0; }}
    .row .tile {{ opacity: 1; }}
    .row .lbl {{ position: absolute; left: 240px; top: 0; height: 190px; display: flex; align-items: center; color: {NAVY};
      font-weight: 700; font-size: 72px; line-height: 1.02; letter-spacing: -0.03em; }}
    .row .lbl b {{ font-weight: 400; color: {BLUE}; margin-right: .25em; }}
    #s2-mas {{ position: absolute; left: 100px; top: 150px; font-weight: 900; font-size: 150px; line-height: 1; letter-spacing: -0.04em; color: {BLUE}; opacity: 0; }}""", f"""
    <div class="crema" id="s2-crema" data-layout-allow-occlusion>
      <img class="marca" src="assets/img/isotipo-prestaclick_transparente.png" style="left:-220px;top:1060px;width:1050px;opacity:.13" alt="">
      {ROW(1, I_CAJA, "<b>más</b>mercadería", 330)}
      {ROW(2, I_BOLSA, "<b>más</b>productos", 600, "lima")}
      {ROW(3, I_SUBE, "<span><b>más</b>oportunidades<br>de venta</span>", 870)}
      {tt("s2-b", "y para todo esto", "necesitas", 330, 150, cls="navy")}
      {tt("s2-c", "", "", 620, chip="más capital", chsize=150)}
      {tile("s2-t2", I_BILLETE, 440, 900, cls="lima")}
      {cursor("s2-cur", 760, 760)}
    </div>
    <div class="flash" id="s2-fl"></div>""", f"""
      // T2 es voz en off: solo escena gráfica (ref 02); entra con el destello del corte
      tl.fromTo("#s2-crema", {{ scale: 1.04, filter: "blur(7px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s2-fl", {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 0);
      // la escena crema sube como una hoja y la lista empieza con «mercadería» ya dicha
      [["#s2-r1", 0.08], ["#s2-r2", 1.26], ["#s2-r3", 1.95]].forEach(([s, t]) => {{
        tl.fromTo(s, {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, t);
        tl.fromTo(s + " .tile", {{ scale: 0.6, rotate: -8 }}, {{ scale: 1, rotate: -3, duration: 0.5, ease: "back.out(1.4)", immediateRender: false }}, t);
        tl.fromTo(s + " svg *", {{ strokeDasharray: 600, strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: 0.05, immediateRender: false }}, t + 0.1); }});
      // «más mercadería» entra grande en el centro y sube a la lista cuando llega «más productos»
      tl.fromTo("#s2-r1", {{ y: 470, scale: 1.2, transformOrigin: "0% 50%" }}, {{ y: 0, scale: 1, duration: 0.42, ease: "expo.inOut" }}, 0.98);
      // «y para todo esto necesitas más capital»: la lista se va y llega la caja lima con clic
      tl.to(["#s2-r1", "#s2-r2", "#s2-r3"], {{ opacity: 0, y: -120, filter: "blur(8px)", duration: 0.3, ease: "power2.in", stagger: 0.04 }}, 2.95);
      SM(tl, "#s2-b", 3.25); BG(tl, "#s2-b", 4.00, 0.03);
      CHIP(tl, "#s2-c", 4.50, 0.025);
      TILE(tl, "#s2-t2", 4.90, 12);
      CLICK(tl, "#s2-cur", 4.95);
      tl.to("#s2-fl", {{ opacity: 0.55, duration: 0.18, ease: "power2.in" }}, {r(D[2] - 0.18)});""")

# ---------------------------------------------------------------- S3 · por eso en Prestaclick… préstamos de hasta dos mil soles (T3, fuente detrás)
# Voz (local): Por[0.15] eso[0.26] en[0.48] Prestaclick[0.59] te[1.32] ofrecemos[1.46] préstamos[2.02] de[2.55] hasta[2.68] dos mil[3.01] soles[≈3.6]
comp("s3", D[3], f"""
    #s3-logo {{ position: absolute; left: 190px; top: 305px; width: 700px; height: 190px; border-radius: 40px; background: {CREMA}; opacity: 0; z-index: 8;
      box-shadow: 0 24px 60px rgba(2,18,66,.4); }}
    #s3-logo img {{ position: absolute; left: 60px; top: 38px; width: 580px; height: 114px; object-fit: contain; }}
    #s3-por {{ top: 225px; }}""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), D[3])}</div>
    <div class="sombra"></div>
    {tt("s3-por", "por eso en", "", 225)}
    <div id="s3-logo"><img src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"></div>
    {tt("s3-b", "te ofrecemos", "préstamos", 230, 150)}
    {tt("s3-c", "de hasta", "", 215, chip="S/ 2,000", chsize=158)}
    {tile("s3-t", I_BILLETE, 70, 1040, cls="lima")}
    {cursor("s3-cur", 835, 330)}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, "#s3-cam", "#s3-fl", "540px 560px", 1.0);
      tl.to("#s3-cam", {{ scale: 1.07, duration: {r(D[3] - 0.34)}, ease: "none" }}, 0.34);
      SM(tl, "#s3-por", 0.15);
      tl.fromTo("#s3-logo", {{ opacity: 0, scale: 0.8, rotate: -3, y: 24 }}, {{ opacity: 1, scale: 1, rotate: 0, y: 0, duration: 0.5, ease: "back.out(1.3)", immediateRender: false }}, 0.55);
      tl.to("#s3-logo", {{ scale: 1.04, duration: 0.6, ease: "none" }}, 1.05);
      OUT(tl, ["#s3-por", "#s3-logo"], 1.26);
      SM(tl, "#s3-b", 1.32); BG(tl, "#s3-b", 1.98, 0.03);
      OUT(tl, "#s3-b", 2.5);
      SM(tl, "#s3-c", 2.55); CHIP(tl, "#s3-c", 2.98, 0.035);
      TILE(tl, "#s3-t", 3.05, 12);
      CLICK(tl, "#s3-cur", 3.55);""")

# ---------------------------------------------------------------- S4 · utiliza tus artículos electrónicos como garantía (T4, plano entero)
# Voz (local): Utiliza[0.15] una[0.43] de[0.59] tus[0.70] artículos[0.85] electrónicos[1.35] como[2.18] garantía[2.38]
comp("s4", D[4], "", f"""
    <div class="cam" id="s4-cam">{vid("s4-v", V(4), D[4])}</div>
    <div class="sombra"></div>
    {tt("s4-a", "utiliza tus", "artículos", 225, 140)}
    <div class="tt" id="s4-a2" style="top:425px" data-layout-allow-overlap><div class="bg" style="font-size:118px">{letras("electrónicos")}</div></div>
    {tile("s4-t1", I_CELULAR, 60, 960)}
    {tile("s4-t2", I_LAPTOP, 820, 960, cls="lima")}
    {tile("s4-t3", I_AUDIFONOS, 60, 1180, cls="lima")}
    {tile("s4-t5", I_CAMARA, 820, 1180)}
    {tt("s4-b", "como", "", 240, chip="garantía", chsize=170)}
    {tile("s4-t4", I_ESCUDO, 820, 1085)}
    {tile("s4-t6", I_CANDADO, 60, 1085, cls="lima")}
    <div class="flash" id="s4-fl"></div>""", f"""
      ENTER(tl, "#s4-cam", "#s4-fl", "540px 720px", 1.0);
      tl.to("#s4-cam", {{ scale: 1.08, duration: {r(D[4] - 0.34)}, ease: "none" }}, 0.34);
      SM(tl, "#s4-a", 0.15); BG(tl, "#s4-a", 0.82);
      tl.fromTo("#s4-a2 .c", {{ opacity: 0, y: 60, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.36, ease: "back.out(1.8)", stagger: 0.02, immediateRender: false }}, 1.32);
      // cuadrícula 2×2 en espejo: entran en zigzag (arriba izq., arriba der., abajo izq., abajo der.) cada 0,25 s
      TILE(tl, "#s4-t1", 0.85, -12); TILE(tl, "#s4-t2", 1.10, 12); TILE(tl, "#s4-t3", 1.35, -12); TILE(tl, "#s4-t5", 1.60, 12);
      OUT(tl, ["#s4-a", "#s4-a2"], 2.1);
      tl.to(["#s4-t1", "#s4-t2", "#s4-t3", "#s4-t5"], {{ opacity: 0, scale: 0.6, filter: "blur(8px)", duration: 0.22, ease: "power2.in", stagger: 0.03 }}, 2.08);
      SM(tl, "#s4-b", 2.18); CHIP(tl, "#s4-b", 2.36, 0.03);
      TILE(tl, "#s4-t6", 2.38, -12); TILE(tl, "#s4-t4", 2.38, 12);""")

# ---------------------------------------------------------------- S5 · y lo mejor, sin tener que vender tus artículos (T5)
# Voz (local): y[0.12] lo[0.16] mejor[0.28] sin[0.93] tener[1.03] que[1.28] vender[1.43] tus[1.80] artículos[1.90] electrónicos[2.37]
comp("s5", D[5], f"""
    #s5-raya {{ position: absolute; left: 300px; top: 375px; width: 480px; height: 18px; border-radius: 9px; background: {LIME}; z-index: 9;
      transform-origin: 0 50%; box-shadow: 0 4px 16px rgba(2,18,66,.45); }}
    #s5-abajo {{ position: absolute; left: 60px; width: 960px; top: 500px; text-align: center; font-weight: 600; font-size: 56px; color: #fff; opacity: 0; z-index: 8;
      text-shadow: 0 2px 14px rgba(2,18,66,.75), 0 1px 3px rgba(2,18,66,.6); }}""", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", V(5), D[5])}</div>
    <div class="sombra"></div>
    {tt("s5-a", "", "", 260, chip="y lo mejor:", chsize=140)}
    {tt("s5-b", "sin tener que", "vender", 230, 170)}
    <div id="s5-raya"></div>
    <div class="flash" id="s5-fl"></div>""", f"""
      ENTER(tl, "#s5-cam", "#s5-fl", "540px 560px", 1.0);
      tl.to("#s5-cam", {{ scale: 1.07, duration: {r(D[5] - 0.34)}, ease: "none" }}, 0.34);
      CHIP(tl, "#s5-a", 0.12, 0.03);
      OUT(tl, "#s5-a", 0.86);
      SM(tl, "#s5-b", 0.93); BG(tl, "#s5-b", 1.40, 0.035);
      tl.fromTo("#s5-raya", {{ scaleX: 0, rotate: -4 }}, {{ scaleX: 1, rotate: -4, duration: 0.28, ease: "power3.out" }}, 1.82);""")

# ---------------------------------------------------------------- S6 · así puedes darle impulso extra a tu negocio (T6)
# Voz (local): Así[0.15] puedes[0.31] darles[0.71] impulso[1.15] extra[1.66] a[2.05] tu[2.17] negocio[2.35]
comp("s6", D[6], "", f"""
    <div class="cam" id="s6-cam">{vid("s6-v", V(6), D[6])}</div>
    <div class="sombra"></div>
    {tt("s6-a", "así puedes darle un", "impulso", 215, 130, chip="extra", chsize=112)}
    {tt("s6-b", "a tu", "negocio", 240, 160)}
    {tile("s6-t1", I_COHETE, 820, 1020, cls="lima")}
    {tile("s6-t2", I_TIENDA, 60, 1020)}
    <div class="flash" id="s6-fl"></div>""", f"""
      ENTER(tl, "#s6-cam", "#s6-fl", "540px 560px", 1.0);
      tl.to("#s6-cam", {{ scale: 1.07, duration: {r(D[6] - 0.34)}, ease: "none" }}, 0.34);
      SM(tl, "#s6-a", 0.15); BG(tl, "#s6-a", 1.12, 0.03); CHIP(tl, "#s6-a", 1.62, 0.04);
      TILE(tl, "#s6-t1", 1.2, 12);
      tl.to("#s6-t1", {{ y: -220, opacity: 0, duration: 0.5, ease: "power2.in" }}, 2.0);
      OUT(tl, "#s6-a", 2.0);
      SM(tl, "#s6-b", 2.05); BG(tl, "#s6-b", 2.32, 0.03);
      TILE(tl, "#s6-t2", 2.35, -12);
      tl.to("#s6-fl", {{ opacity: 0.55, duration: 0.18, ease: "power2.in" }}, {r(D[6] - 0.18)});""")

# ---------------------------------------------------------------- S7 · escríbenos… ¿no tienes dinero? te prestamos en un click (T7)
# Voz (local): Escríbenos[0.15] y[0.81] cotiza[0.90] tu[1.36] artículo[1.56] ¿No[2.31] tienes[2.33] dinero?[2.68] te[3.17] prestamos[3.29] en[3.81] un[3.94] click[4.11]
comp("s7", D[7], f"""
    #s7-wa {{ position: absolute; left: 240px; top: 410px; width: 600px; height: 88px; border-radius: 52px; background: {BLUE}; color: #fff; opacity: 0; z-index: 8;
      box-shadow: 0 18px 44px rgba(2,18,66,.45); font-weight: 700; font-size: 48px; line-height: 88px; text-align: center; letter-spacing: .01em; }}
    #s7-wa svg {{ display: inline-block; width: 56px; height: 56px; vertical-align: -12px; margin-left: 14px; }}
    #s7-wa svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }}
    #s7-cot {{ position: absolute; left: 60px; width: 960px; top: 345px; text-align: center; font-weight: 500; font-size: 44px; color: #fff; opacity: 0; z-index: 8;
      text-shadow: 0 2px 14px rgba(2,18,66,.8), 0 1px 3px rgba(2,18,66,.6); }}
    #s7-cot b {{ font-weight: 800; color: {LIME}; }}""", f"""
    <div class="cam" id="s7-cam">{vid("s7-v", V(7), D[7])}</div>
    <div class="sombra"></div>
    {tt("s7-a", "", "escríbenos", 205, 128)}
    <div id="s7-wa" data-layout-allow-overlap>917 661 758<svg viewBox="0 0 100 100">{I_CHAT}</svg></div>
    <div id="s7-cot" data-layout-allow-overlap>y <b>cotiza</b> tu artículo</div>
    {tt("s7-b", "¿no tienes dinero?", "te prestamos", 200, 104, chip="en un click", chsize=90)}
    {cursor("s7-cur", 790, 375)}
    <div class="flash" id="s7-fl"></div>""", f"""
      ENTER(tl, "#s7-cam", "#s7-fl", "540px 620px", 1.0);
      tl.to("#s7-cam", {{ scale: 1.07, duration: {r(D[7] - 0.34)}, ease: "none" }}, 0.34);
      BG(tl, "#s7-a", 0.12, 0.03);
      tl.fromTo("#s7-wa", {{ opacity: 0, scale: 0.8, y: 20 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.4)", immediateRender: false }}, 0.5);
      tl.fromTo("#s7-cot", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 0.86);
      OUT(tl, ["#s7-a", "#s7-wa", "#s7-cot"], 2.2);
      SM(tl, "#s7-b", 2.3); BG(tl, "#s7-b", 3.15, 0.03); CHIP(tl, "#s7-b", 3.78, 0.03);
      CLICK(tl, "#s7-cur", 4.11);
      tl.to("#s7-fl", {{ opacity: 0.55, duration: 0.2, ease: "power2.in" }}, {r(D[7] - 0.2)});""")

# ---------------------------------------------------------------- S8 · cierre: imagen del cliente (va al final de todos los vídeos)
comp("s8", CIERRE, f"""
    #root {{ background: {CREMA}; }}
    #s8-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}""", """
    <img id="s8-img" data-layout-allow-overflow src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick">
    <div class="flash" id="s8-fl"></div>""", f"""
      tl.fromTo("#s8-img", {{ scale: 1.06, filter: "blur(7px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s8-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s8-fl", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- subtítulos: una palabra cada vez (ref 01), en píldora azul noche
W = json.loads((R.parent.parent / "01_transcripcion" / "palabras_montaje.json").read_text())
import re
items, js = [], []
# grupos de 2–3 palabras (mín. ~0,5 s en pantalla), sin cruzar cortes
grupos, g = [], []
for w in W:
    if g and (g[-1]["seg"] != w["seg"] or len(g) == 3 or (w["start"] - g[0]["start"] >= 0.55 and len(g) >= 2)
              or re.search(r"[,.?!:]$", g[-1]["text"])):
        grupos.append(g); g = []
    g.append(w)
grupos.append(g)
for i, g in enumerate(grupos):
    tx = " ".join(re.sub(r"[¿?¡!,.:;]", "", w["text"]) for w in g).lower()
    a = g[0]["start"]
    sig = grupos[i + 1][0]["start"] if i + 1 < len(grupos) and grupos[i + 1][0]["seg"] == g[0]["seg"] else START[g[0]["seg"]] + D[g[0]["seg"]] - 0.05
    b = max(min(sig, g[-1]["end"] + 0.5), a + 0.42)
    items.append(f'<div class="w" id="w{i}">{tx}</div>')
    js.append(f'tl.fromTo("#w{i}", {{ opacity: 0, scale: 0.92, y: 6 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.14, ease: "back.out(1.6)", immediateRender: false }}, {r(a)});'
              f' tl.set("#w{i}", {{ opacity: 0 }}, {r(b)});')
comp("subtitulos", FIN_VOZ, f"""
    #root {{ background: transparent; }}
    .fila {{ position: absolute; left: 0; width: 1080px; top: 1400px; display: flex; justify-content: center; }}
    .w {{ padding: 14px 30px 18px; border-radius: 22px; background: {NAVY}; box-shadow: 0 12px 30px rgba(2,18,66,.35);
      font-weight: 700; font-size: 60px; line-height: 1; color: #fff; opacity: 0; white-space: nowrap; }}""",
     "\n".join(f'    <div class="fila" data-layout-allow-overlap>{it}</div>' for it in items),
     "\n".join("      " + j for j in js))

# ---------------------------------------------------------------- index
AUDIO = "assets/audio/mezcla_v005.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 8))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Prestaclick — Te prestamos en un click (vídeo 1, v006)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: {NAVY}; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v006.py -->
{scenes}
      <div id="s8" data-composition-id="s8" data-composition-src="compositions/s8.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <div id="subs" data-composition-id="subtitulos" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="{FIN_VOZ}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:5"></div>
      <!-- Voz + música del usuario (bajo la voz) + efectos -->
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
