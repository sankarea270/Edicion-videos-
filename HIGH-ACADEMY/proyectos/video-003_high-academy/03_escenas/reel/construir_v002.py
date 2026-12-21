"""High Academy · vídeo 3 «Te doy tres ventajas para matricularte» (profe Miguel Ugarte, «el zorro de física»), v002.

Pedido del cliente sobre la v001: «Te falta el número 3; en la imagen ordena los espacios y añade animaciones de entrada a los
textos grandes como ZORRO; la música que te pasé también inclúyela, súbele el volumen» (+ toma nueva T4V3).
- Ventaja 3 (T4V3): «Número 3, grupos reducidos, solo 35 alumnos por salón, y un ambiente motivador» y el remate
  «No lo olvides, te espero en la academia más exclusiva del Cusco: High Academy». Todo lo que se muestra lo dice la voz.
- Espacios ordenados con una retícula fija en todas las escenas (márgenes laterales ≥ 80 px):
  · franja de cabecera (y 170–470): etiqueta «número» + medalla, centradas como un solo grupo; ahí mismo, cuando la cabecera
    se va, los títulos grandes (ZORRO con su etiqueta «el» centrada encima y separada, 3 VENTAJAS, TOP, 35, ¡NO LO OLVIDES!,
    MÁS EXCLUSIVA, logo), siempre por encima de la cabeza y sin tocar los bordes;
  · franja de subtítulo (centro y = 1245, sobre el velo): el icono va EN LÍNEA con el texto, a su izquierda, como un solo bloque
    centrado (en la v001 los iconos flotaban sueltos en sitios distintos).
- Cada título grande tiene su animación de entrada propia y visible (técnicas de Habita y Prestaclick, identidad High Academy):
  ZORRO: las letras caen desde arriba y rebotan una a una · VENTAJAS: una barra amarilla barre y lo revela ·
  TOP: cae enorme, golpea y suelta dos ecos · GRUPOS: las letras suben · REDUCIDOS: las letras llegan separadas y se juntan ·
  35: contador de rodillo 00 → 35 con rayos de los 8 colores · ¡NO LO OLVIDES!: tres sellos que se estampan al ritmo de la voz ·
  EXCLUSIVA: las letras giran en 3D y las cruza un brillo · logo: entra girando con confeti de estrellas.
- Transiciones: zoom con destello (→ meme), franjas de los 8 colores (meme → 1), barrido horizontal (1 → 2), barrido vertical
  (2 → 3), salto a plano corto con destello (3 → «No lo olvides»), iris con la estrella de 8 puntas que nace del logo (→ cierre).
- Cierre de 8 s con acercamiento y logo animado: el aprobado en el vídeo 2 (v014+), igual.
Montaje: ../../edl.json (montar_edl.py). Palabras: ../../01_transcripcion/palabras_montaje.json.
Uso: python3 construir_v002.py (desde 03_escenas/reel). Escribe compositions/s1…s7.html, index.html y momentos_v002.json (efectos).
"""
import json, math, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)
VER = "v002"

AZUL, VERDE, ROJO, AMARILLO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E"
MORADO_VINO, VERDE_CLARO, NARANJA, MARRON, MORADO = "#822459", "#9AC63F", "#F57021", "#8F331E", "#610074"
LOGO8 = [AZUL, VERDE, ROJO, AMARILLO, MORADO, VERDE_CLARO, NARANJA, MARRON]   # colores de la estrella del logo

EDL = json.loads((R.parent.parent / "edl.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}
D = {n: SEG[n][2] for n in SEG}
PAL = json.loads((R.parent.parent / "01_transcripcion/palabras_montaje.json").read_text())
FIN_VOZ = EDL["fin_voz"]
CIERRE = 8.0
SFX = []   # (tiempo de montaje, efecto, ajuste dB) → momentos_v002.json para mezcla_v002.py


def w(n, texto, k=0):
    """Inicio local (en la escena n) de la k-ésima aparición de la palabra dentro de esa escena."""
    a, d = SEG[n][1], SEG[n][2]
    c = [p for p in PAL if a - 0.01 <= p["start"] < a + d and p["text"].strip(",.:").lower() == texto.lower()]
    return round(c[k]["start"] - a, 3)


def fx(n, t_local, efecto, adj=0):
    SFX.append((round(SEG[n][1] + t_local, 3) if n else round(t_local, 3), efecto, adj))


FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w_}-normal.woff2") format("woff2"); font-weight: {w_}; font-style: normal; font-display: block; }}'
    for w_ in (400, 600, 800, 900))

SOMBRA_SUB = "0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55)"
BASE = f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #f4f4f4; font-family: "Poppins", sans-serif; }}
    .wh {{ position: absolute; inset: 0; }}
    .hh {{ position: absolute; inset: 0; transform: scale(1.03); }}
    .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .cam video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    .c {{ display: inline-block; }}
    /* título grande de la franja de cabecera (centrado, márgenes ≥ 80 px) */
    .tit {{ position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; opacity: 0; text-shadow: 0 10px 30px rgba(0,0,0,.18); }}
    /* franja de cabecera: etiqueta + medalla (o etiqueta + título) como UN grupo centrado */
    .hdr {{ position: absolute; left: 0; width: 1080px; top: 170px; height: 300px; display: flex; align-items: center; justify-content: center;
      gap: 14px; z-index: 18; pointer-events: none; }}
    /* franja de subtítulo: [icono] + texto, centrados como un bloque; las palabras entran al ritmo de la voz */
    .fila {{ position: absolute; left: 60px; width: 960px; top: 1160px; height: 170px; display: flex; align-items: center; justify-content: center;
      gap: 26px; opacity: 0; z-index: 20; }}
    .fila .txt {{ color: #fff; font-weight: 800; font-size: 74px; line-height: 1.05; letter-spacing: -0.01em; text-align: center; max-width: 960px;
      text-shadow: {SOMBRA_SUB}; }}
    .fila .tile ~ .txt {{ max-width: 760px; }}
    .fila .w {{ display: inline-block; opacity: 0; }}
    .fila b {{ color: {AMARILLO}; font-weight: 900; }}
    .fila .big {{ font-weight: 900; font-size: 104px; line-height: .98; letter-spacing: -0.03em; text-align: left; }}
    .fila .big .c {{ opacity: 0; }}
    .velo {{ position: absolute; left: 0; top: 1055px; width: 1080px; height: 380px; pointer-events: none; opacity: 0; z-index: 15;
      background: radial-gradient(80% 50% at 50% 50%, rgba(12,10,30,.60) 0%, rgba(12,10,30,.55) 40%, rgba(12,10,30,.24) 72%, rgba(12,10,30,0) 100%); }}
    .flash {{ position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }}
    /* etiqueta amarilla de la marca, texto negro */
    .chip {{ position: relative; flex: none; padding: 8px 30px 14px; border-radius: 20px; background: {AMARILLO}; color: #111; font-weight: 800;
      font-size: 66px; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; opacity: 0;
      box-shadow: 0 6px 0 rgba(0,0,0,.12), 0 16px 36px rgba(0,0,0,.28); }}
    /* medalla de número: disco con el color de la marca, cifra blanca, órbita punteada y 8 rayos con los colores del logo */
    .med {{ position: relative; flex: none; width: 300px; height: 300px; margin: 0 -18px; opacity: 0; isolation: isolate; }}
    .med .dis {{ position: absolute; left: 30px; top: 30px; width: 240px; height: 240px; border-radius: 50%;
      display: flex; align-items: center; justify-content: center; color: #fff; font-weight: 900; font-size: 190px; line-height: 1;
      box-shadow: inset 0 8px 0 rgba(255,255,255,.28), inset 0 -12px 0 rgba(0,0,0,.22), 0 0 0 10px #fff, 0 24px 50px rgba(0,0,0,.35); }}
    .med .dis span {{ display: block; transform: translateY(8px); text-shadow: 0 6px 18px rgba(0,0,0,.3); }}
    .med svg.o {{ position: absolute; inset: 0; width: 300px; height: 300px; overflow: visible; }}
    .med .orb {{ fill: none; stroke: #fff; stroke-width: 7; stroke-dasharray: 3 21; stroke-linecap: round; filter: drop-shadow(0 2px 3px rgba(0,0,0,.45)); }}
    .rayos {{ position: absolute; overflow: visible; opacity: 0; pointer-events: none; }}
    .rayos line {{ stroke-width: 18; stroke-linecap: round; }}
    .med .rayos {{ left: -140px; top: -140px; width: 580px; height: 580px; }}   /* primero en el DOM: queda detrás del disco */
    /* baldosa 3D con icono de línea (en línea con el subtítulo) */
    .tile {{ position: relative; flex: none; width: 150px; height: 150px; border-radius: 38px; opacity: 0;
      box-shadow: inset 0 5px 0 rgba(255,255,255,.30), inset 0 -8px 0 rgba(0,0,0,.20), 0 20px 40px rgba(0,0,0,.35); }}
    .tile svg {{ position: absolute; left: 22px; top: 22px; width: 106px; height: 106px; overflow: visible; }}
    .tile svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }}
    .tile.azul {{ background: linear-gradient(145deg, #5a8fd6 0%, {AZUL} 55%, #133f76 100%); }}
    .tile.verde {{ background: linear-gradient(145deg, #45c98a 0%, {VERDE} 55%, #01683a 100%); }}
    .tile.vino {{ background: linear-gradient(145deg, #b2548b 0%, {MORADO_VINO} 55%, #56163b 100%); }}
    .tile.naranja {{ background: linear-gradient(145deg, #ffa064 0%, {NARANJA} 55%, #b94c0f 100%); }}
    .tile.rojo {{ background: linear-gradient(145deg, #ff6a70 0%, {ROJO} 55%, #9c1018 100%); }}
    /* confeti de estrellas de 8 puntas */
    .conf {{ position: absolute; width: 56px; height: 56px; opacity: 0; z-index: 3; overflow: visible; }}
    /* transiciones */
    .rayas {{ position: absolute; left: -760px; top: -540px; width: 2600px; height: 3000px; display: flex; transform: rotate(-16deg); z-index: 45; pointer-events: none; }}
    .rayas b {{ display: block; flex: 1; height: 100%; }}
    .iris {{ position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 45; pointer-events: none; overflow: visible; }}"""

JS = """
      // golpe de zoom sobre la cara, con temblor
      const PUNCH = (tl, cams, origin, a, s0, s1, d) => {
        tl.set(cams, { transformOrigin: origin }, a);
        tl.to(cams, { scale: s1, duration: 0.12, ease: "expo.out" }, a);
        tl.to(cams, { x: "+=12", yoyo: true, repeat: 5, duration: 0.04, ease: "none" }, a + 0.12);
        tl.to(cams, { scale: s0, x: 0, duration: 0.3, ease: "power3.inOut" }, a + d); };
      // etiqueta amarilla: la caja se abre de izquierda a derecha y entran las letras
      const CHIP = (tl, sel, a, b) => {
        tl.set(sel, { transformOrigin: "0% 50%" }, 0);
        tl.fromTo(sel, { opacity: 0, scaleX: 0, rotate: -7 }, { opacity: 1, scaleX: 1, rotate: -3, duration: 0.3, ease: "expo.out", immediateRender: false }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: 20, filter: "blur(5px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.26, ease: "power3.out", stagger: 0.025, immediateRender: false }, a + 0.08);
        tl.to(sel, { opacity: 0, y: -16, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }, b - 0.2); };
      // medalla de número: entra girando con rebote; la órbita gira; 8 rayos con los colores del logo
      const MED = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.2, rotation: -200 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.7)", immediateRender: false }, a);
        tl.fromTo(sel + " .orb", { rotation: 0, svgOrigin: "150 150" }, { rotation: 140, svgOrigin: "150 150", duration: b - a, ease: "none", immediateRender: false }, a);
        tl.fromTo(sel + " .rayos", { opacity: 1, scale: 0.35, rotation: -10 }, { opacity: 0, scale: 1.25, rotation: 12, duration: 0.6, ease: "power2.out", immediateRender: false }, a + 0.08);
        tl.to(sel, { opacity: 0, scale: 0.7, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, b - 0.22); };
      // baldosa 3D: entra girando con rebote, el icono se dibuja y flota
      const TILE = (tl, sel, t, rot = -12) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.4, rotate: rot }, { opacity: 1, scale: 1, rotate: rot / 4, duration: 0.5, ease: "back.out(1.8)", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: 0.05, immediateRender: false }, t + 0.1);
        tl.fromTo(sel + " svg", { y: 0 }, { y: -6, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, t + 0.5); };
      const VELO = (tl, sel, a, b) => { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, a);
        tl.to(sel, { opacity: 0, duration: 0.25, ease: "power2.in" }, b - 0.25); };
      // ---- entradas de los títulos grandes
      // ZORRO: las letras caen desde arriba, girando, y rebotan una a una; salen subiendo en cascada
      const DROP = (tl, sel, a, b) => {
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .c", { y: -620, rotation: (i) => (i % 2 ? 18 : -18), scaleY: 1.3 }, { y: 0, rotation: 0, scaleY: 1, duration: 0.6, ease: "bounce.out", stagger: 0.06, immediateRender: false }, a);
        tl.fromTo(sel, { scale: 1 }, { scale: 1.04, duration: Math.max(0.2, b - a - 1.2), ease: "sine.inOut", immediateRender: false }, a + 0.88);
        tl.to(sel + " .c", { y: -70, opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in", stagger: 0.025 }, b - 0.3); };
      // VENTAJAS: una barra amarilla barre de izquierda a derecha, revela las letras y se recoge hacia la derecha
      const BARRA = (tl, sel, a, b) => {
        tl.set(sel + " .barra", { scaleX: 0, transformOrigin: "0% 50%" }, 0);
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .barra", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, transformOrigin: "0% 50%", duration: 0.2, ease: "power3.in", immediateRender: false }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: 26 }, { opacity: 1, y: 0, duration: 0.24, ease: "power3.out", stagger: 0.018, immediateRender: false }, a + 0.17);
        tl.fromTo(sel + " .barra", { scaleX: 1, transformOrigin: "100% 50%" }, { scaleX: 0, transformOrigin: "100% 50%", duration: 0.26, ease: "power3.out", immediateRender: false }, a + 0.2);
        tl.to(sel, { opacity: 0, y: -18, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }, b - 0.2); };
      // TOP: cae enorme y desenfocado, golpea y suelta dos ecos de contorno
      const SLAM = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 3.2, filter: "blur(18px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.24, ease: "power4.in", immediateRender: false }, a);
        tl.fromTo(sel + " .eco", { opacity: 0.9, scale: 1 }, { opacity: 0, scale: 1.6, duration: 0.5, ease: "power2.out", stagger: 0.09, immediateRender: false }, a + 0.24);
        tl.fromTo(sel, { scale: 1 }, { scale: 1.05, duration: Math.max(0.3, b - a - 0.75), ease: "sine.inOut", immediateRender: false }, a + 0.45);
        tl.to(sel, { opacity: 0, scale: 0.85, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }, b - 0.2); };
      // GRUPOS: las letras suben con rebote; REDUCIDOS: llegan separadas y se juntan (se «reducen»)
      const SUBE = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, y: 70, rotation: 10 }, { opacity: 1, y: 0, rotation: 0, duration: 0.36, ease: "back.out(2)", stagger: 0.035, immediateRender: false }, a);
      const JUNTA = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, x: (i, el, arr) => (i - (arr.length - 1) / 2) * 75 }, { opacity: 1, x: 0, duration: 0.55, ease: "expo.out", immediateRender: false }, a);
      // sello: la palabra se estampa (grande → tamaño real) y tiembla
      const SELLO = (tl, sel, a, rot = -3) => {
        tl.fromTo(sel, { opacity: 0, scale: 2.6, rotation: rot - 10 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.16, ease: "power3.in", immediateRender: false }, a);
        tl.fromTo(sel, { x: 0 }, { x: 7, duration: 0.03, ease: "none", yoyo: true, repeat: 3, immediateRender: false }, a + 0.16); };
      // EXCLUSIVA: las letras giran en 3D una a una
      const GIRA = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, rotationX: -95, transformPerspective: 600, y: 24 }, { opacity: 1, rotationX: 0, transformPerspective: 600, y: 0, duration: 0.42, ease: "back.out(1.8)", stagger: 0.03, immediateRender: false }, a);"""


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
      const tl = gsap.timeline({{ paused: true }});{JS}
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
""")


def vid(id_, src, start, dur, extra=""):
    return (f'<video id="{id_}" class="clip" data-start="{start}" data-duration="{dur}" src="{src}" '
            f'data-hf-media-start-basis="local" muted playsinline {extra}></video>')


def mano(cid, t0, t1, amp=1.0):
    """Cámara en mano suave (vídeo 2): deriva lenta determinista, un punto cada 0,3 s."""
    out, t, n = [], t0, int(cid[1:])
    while t + 0.3 <= t1:
        u = t + 0.3
        x = amp * (6 * math.sin(2 * math.pi * 0.37 * u + n) + 3 * math.sin(2 * math.pi * 0.91 * u + 2 * n))
        y = amp * (4 * math.sin(2 * math.pi * 0.29 * u + 1.7 * n) + 2 * math.sin(2 * math.pi * 1.13 * u + 0.4))
        r = amp * 0.18 * math.sin(2 * math.pi * 0.23 * u + 0.9 * n)
        out.append(f'tl.to("#{cid}-hh", {{ x: {x:.2f}, y: {y:.2f}, rotation: {r:.3f}, duration: 0.3, ease: "sine.inOut" }}, {t:.2f});')
        t = u
    return "\n      ".join(out)


def letras(s):
    return "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.3em">&nbsp;</span>' for c in s)


def tit(id_, text, top, size, color, z=2, extra=""):
    return (f'<div class="tit" id="{id_}" style="top:{top}px;font-size:{size}px;color:{color};z-index:{z}" '
            f'data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone {extra}>{letras(text)}</div>')


def fila(id_, palabras, tile_=None, top=None):
    """Subtítulo: palabras = lista de (texto, clave); ("<br>", None) parte la línea. tile_ = (id, icono, clase) va a la izquierda."""
    h, i = [], 0
    for p, k in palabras:
        if p == "<br>":
            h.append("<br>"); continue
        h.append(f'<span class="w w{i}">{"<b>" + p + "</b>" if k else p}</span>'); i += 1
    t = f'<div class="tile {tile_[2]}" id="{tile_[0]}"><svg viewBox="0 0 100 100">{tile_[1]}</svg></div>' if tile_ else ""
    st = f' style="top:{top}px"' if top else ""
    return (f'<div class="fila" id="{id_}"{st} data-layout-allow-overlap data-layout-allow-safe-zone>{t}'
            f'<div class="txt">{" ".join(h)}</div></div>')


def fila_js(sel, tiempos, b):
    """Las palabras suben con desenfoque una a una, en el instante en que se dicen; el bloque sale antes del siguiente."""
    js = [f'tl.set("{sel}", {{ opacity: 1, y: 0, filter: "blur(0px)" }}, {tiempos[0]});']
    for i, t in enumerate(tiempos):
        js.append(f'tl.fromTo("{sel} .w{i}", {{ opacity: 0, y: 28, scale: 0.9, filter: "blur(6px)" }}, '
                  f'{{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.2, ease: "back.out(1.8)", immediateRender: false }}, {t});')
    js.append(f'tl.to("{sel}", {{ opacity: 0, y: -12, filter: "blur(6px)", duration: 0.1, ease: "power2.in" }}, {round(b - 0.1, 3)});')
    return "\n      ".join(js)


def chip(id_, text, extra=""):
    return f'<div class="chip" id="{id_}" data-layout-allow-overlap data-layout-allow-safe-zone {extra}>{letras(text)}</div>'


def rayos_svg(r0=175, r1=270, cls="rayos", id_="", style=""):
    s = 2 * r1 + 40
    ls = "".join(f'<line x1="{s / 2 + r0 * math.cos(math.radians(22.5 + 45 * k)):.1f}" y1="{s / 2 + r0 * math.sin(math.radians(22.5 + 45 * k)):.1f}" '
                 f'x2="{s / 2 + r1 * math.cos(math.radians(22.5 + 45 * k)):.1f}" y2="{s / 2 + r1 * math.sin(math.radians(22.5 + 45 * k)):.1f}" stroke="{c}"/>'
                 for k, c in enumerate(LOGO8))
    idt = f' id="{id_}"' if id_ else ""
    return f'<svg class="{cls}"{idt} viewBox="0 0 {s} {s}" style="{style}" data-layout-allow-overlap data-layout-allow-occlusion>{ls}</svg>'


def med(id_, cifra, color):
    return (f'<div class="med" id="{id_}" data-layout-allow-overlap data-layout-allow-safe-zone data-layout-allow-occlusion>{rayos_svg()}'
            f'<div class="dis" style="background:radial-gradient(circle at 35% 28%, rgba(255,255,255,.35), rgba(255,255,255,0) 45%), {color}"><span>{cifra}</span></div>'
            f'<svg class="o" viewBox="0 0 300 300"><circle class="orb" cx="150" cy="150" r="146"/></svg></div>')


def estrella8(cx, cy, R, r):
    pts = []
    for k in range(16):
        a = math.radians(-90 + 22.5 * k); rr = R if k % 2 == 0 else r
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return " ".join(pts)


def confeti(pref, cx, cy, n=16, dist=(260, 520), z=3):
    """Estrellas de 8 puntas con los colores del logo; trayectorias deterministas (ángulo áureo)."""
    html, js = [], []
    for k in range(n):
        ang = math.radians(k * 137.508 + 10); d = dist[0] + (dist[1] - dist[0]) * ((k * 0.618) % 1)
        tx, ty = d * math.cos(ang), d * math.sin(ang) * 0.85
        s = 0.55 + 0.6 * ((k * 0.381) % 1); col = LOGO8[k % 8]
        html.append(f'<svg class="conf" id="{pref}{k}" viewBox="0 0 56 56" style="left:{cx - 28}px;top:{cy - 28}px;z-index:{z}" '
                    f'data-layout-allow-overlap data-layout-allow-occlusion><polygon points="{estrella8(28, 28, 27, 13)}" fill="{col}"/></svg>')
        js.append((f"#{pref}{k}", tx, ty, s, k))
    return "\n    ".join(html), js


def confeti_js(items, t):
    out = []
    for sel, tx, ty, s, k in items:
        out.append(f'tl.fromTo("{sel}", {{ opacity: 1, x: 0, y: 0, scale: 0.2, rotation: 0 }}, {{ x: {tx:.0f}, y: {ty:.0f}, scale: {s:.2f}, rotation: {180 + 40 * (k % 5)}, '
                   f'duration: 0.7, ease: "power3.out", immediateRender: false }}, {t + 0.012 * k:.3f});')
        out.append(f'tl.to("{sel}", {{ y: {ty + 90:.0f}, opacity: 0, duration: 0.55, ease: "power1.in" }}, {t + 0.72 + 0.012 * k:.3f});')
    return "\n      ".join(out)


def rayas(id_, cubierto):
    sc = 1 if cubierto else 0
    return (f'<div class="rayas" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow>'
            + "".join(f'<b style="background:{c};transform:scaleX({sc})"></b>' for c in LOGO8) + "</div>")


# ---- iconos de línea (viewBox 0 0 100 100)
I_ATOMO = ('<ellipse cx="50" cy="50" rx="44" ry="16"/><ellipse cx="50" cy="50" rx="44" ry="16" transform="rotate(60 50 50)"/>'
           '<ellipse cx="50" cy="50" rx="44" ry="16" transform="rotate(120 50 50)"/><circle cx="50" cy="50" r="6"/>')
I_MATRICULA = ('<rect x="20" y="16" width="60" height="74" rx="9"/><rect x="36" y="8" width="28" height="15" rx="5"/>'
               '<polyline points="33,56 46,69 69,42"/>')
I_BIRRETE = ('<path d="M50 18 L94 38 L50 58 L6 38 Z"/><path d="M26 48 L26 70 C37 81 63 81 74 70 L74 48"/><path d="M86 42 L86 68"/>')
I_NIVEL = ('<path d="M14 88 L14 64"/><path d="M38 88 L38 48"/><path d="M62 88 L62 30"/><path d="M86 88 L86 12"/>'
           '<polyline points="10,46 34,30 56,36 84,8"/><polyline points="70,8 84,8 84,22"/>')
I_GRUPO = ('<circle cx="50" cy="30" r="12"/><circle cx="22" cy="40" r="9"/><circle cx="78" cy="40" r="9"/>'
           '<path d="M28 86 C28 60 72 60 72 86"/><path d="M6 80 C6 62 26 58 36 64"/><path d="M94 80 C94 62 74 58 64 64"/>')
I_COHETE = ('<path d="M50 6 C66 18 72 40 66 64 L34 64 C28 40 34 18 50 6 Z"/><circle cx="50" cy="34" r="8"/>'
            '<path d="M34 48 L20 66 L34 66"/><path d="M66 48 L80 66 L66 66"/><path d="M42 72 L50 92 L58 72"/>')
I_ACTUAL = ('<path d="M82 42 A33 33 0 0 0 22 34"/><polyline points="18,16 22,34 40,30"/>'
            '<path d="M18 58 A33 33 0 0 0 78 66"/><polyline points="82,84 78,66 60,70"/>')
I_PIN = '<path d="M50 94 C50 94 18 60 18 38 A32 32 0 0 1 82 38 C82 60 50 94 50 94 Z"/><circle cx="50" cy="38" r="11"/>'

FL_OUT = lambda n, t: f'tl.to("#s{n}-fl", {{ opacity: 0.75, duration: 0.1, ease: "power2.in" }}, {t});'

# ================================================================ S1 · T1
# «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.»
n, d1 = 1, D[1]
cams1 = '["#s1-cam", "#s1-cam2"]'
c1_html, c1_js = confeti("s1-k", 540, 300, n=18, dist=(300, 560))
T = {k: w(1, k) for k in ("yo", "miguel", "ugarte", "el", "zorro", "de", "física", "te", "doy", "tres", "ventajas", "para", "matricularte", "en", "high", "academy")}
fin_vent = round(T["matricularte"] + 0.3, 3)
comp("s1", d1, f"""
    #s1-logo {{ position: absolute; left: 360px; top: 120px; width: 360px; height: 357px; object-fit: contain; opacity: 0; z-index: 2;
      filter: drop-shadow(0 14px 30px rgba(0,0,0,.18)); }}
    #s1-vent {{ position: relative; flex: none; font-weight: 900; font-size: 104px; line-height: 1; letter-spacing: -0.04em; color: {AZUL};
      white-space: nowrap; opacity: 0; padding: 6px 18px 14px; text-shadow: 0 10px 30px rgba(0,0,0,.18); }}
    #s1-vent .c {{ opacity: 0; }}
    #s1-vent .barra {{ position: absolute; inset: 0; background: {AMARILLO}; border-radius: 16px; transform: scaleX(0); }}""", f"""
    <div class="wh" id="s1-w">
    <div class="hh" id="s1-hh">
      <div class="cam" id="s1-cam">{vid("s1-v", "assets/video/m01_T1V3.mp4", 0, d1)}</div>
      {tit("s1-zorro", "ZORRO", 275, 240, MARRON)}
      <img id="s1-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-occlusion>
      {c1_html}
      <div class="cam" id="s1-cam2" style="z-index:5">{vid("s1-sil", "assets/video/m01_T1V3_silueta.webm", 0, d1, "data-layout-allow-occlusion")}</div>
    </div>
    <div class="hdr" style="top:165px;height:110px">{chip("s1-el", "el")}</div>
    <div class="hdr">{med("s1-m3", "3", MORADO)}<div id="s1-vent" data-layout-allow-overlap data-layout-allow-safe-zone><i class="barra"></i>{letras("VENTAJAS")}</div></div>
    <div class="velo" id="s1-velo"></div>
    {fila("s1-a", [("Yo,", 0), ("Miguel", 1), ("Ugarte", 1)])}
    {fila("s1-c", [("de", 0), ("física", 1)], ("s1-t1", I_ATOMO, "azul"))}
    {fila("s1-d", [("te", 0), ("doy", 0)])}
    {fila("s1-e", [("para", 0), ("matricularte", 1)], ("s1-t2", I_MATRICULA, "verde"))}
    {fila("s1-f", [("en", 0), ("High", 1), ("Academy", 1)])}
    </div>
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo({cams1}, {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.to({cams1}, {{ scale: 1.04, duration: 2.4, ease: "none" }}, 0.5);
      VELO(tl, "#s1-velo", 0.1, {d1});
      {fila_js("#s1-a", [0.1, T["miguel"], T["ugarte"]], T["de"])}
      CHIP(tl, "#s1-el", {T["el"]}, {T["te"]});
      DROP(tl, "#s1-zorro", {T["zorro"]}, {T["te"]});
      {fila_js("#s1-c", [T["de"], T["física"]], T["te"])}
      TILE(tl, "#s1-t1", {T["de"]});
      tl.fromTo("#s1-t1 ellipse", {{ rotation: 0, svgOrigin: "50 50" }}, {{ rotation: 90, svgOrigin: "50 50", duration: 0.8, ease: "none", immediateRender: false }}, {T["física"] + 0.1});
      {fila_js("#s1-d", [T["te"], T["doy"]], T["para"])}
      MED(tl, "#s1-m3", {T["tres"]}, {fin_vent});
      BARRA(tl, "#s1-vent", {T["ventajas"]}, {fin_vent});
      PUNCH(tl, {cams1}, "540px 560px", {T["ventajas"] + 0.02}, 1.04, 1.2, 0.42);
      {fila_js("#s1-e", [T["para"], T["matricularte"]], T["en"])}
      TILE(tl, "#s1-t2", {T["para"]}, 12);
      {fila_js("#s1-f", [T["en"], T["high"], T["academy"]], d1)}
      tl.fromTo("#s1-logo", {{ opacity: 0, scale: 0.3, rotation: -120 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, {T["high"]});
      tl.to("#s1-logo", {{ rotation: 10, duration: 0.6, ease: "none" }}, {T["high"] + 0.5});
      {confeti_js(c1_js, T["high"] + 0.12)}
      tl.to({cams1}, {{ scale: 1.12, transformOrigin: "540px 600px", duration: 0.45, ease: "power2.in" }}, {round(d1 - 0.45, 3)});
      {FL_OUT(1, round(d1 - 0.1, 3))}
      {mano("s1", 0.3, d1 - 0.12)}""")
fx(1, T["el"], "marimba_2", -6)
fx(1, T["zorro"] + 0.2, "golpe", 0); fx(1, T["zorro"] + 0.45, "golpe", -9)
fx(1, T["de"] + 0.1, "campana", -5)
fx(1, T["tres"], "golpe", -1); fx(1, T["tres"] + 0.05, "marimba_2", -6)
fx(1, T["ventajas"], "aire", -7); fx(1, T["ventajas"] + 0.02, "punch", 0)
fx(1, T["para"] + 0.1, "marimba_1", -5)
fx(1, T["high"], "arpegio", -3)
fx(1, d1 - 0.3, "barrido_a", -1)

# ================================================================ S2 · meme «¡La curiosidad me está matando!» (Patacláun)
n, d2 = 2, D[2]
alto = 810; top = round((1920 - alto) / 2)
comp("s2", d2, f"""
    #root {{ background: #1a120a; }}
    #s2-bg {{ position: absolute; inset: 0; overflow: hidden; }}
    #s2-bg video {{ position: absolute; left: -90px; top: -60px; width: 1260px; height: 2040px; object-fit: cover; filter: blur(40px) brightness(.55); }}
    #s2-fg {{ position: absolute; left: 0; top: {top}px; width: 1080px; height: {alto}px; box-shadow: 0 30px 90px rgba(0,0,0,.6); }}
    #s2-fg video {{ position: absolute; inset: 0; width: 1080px; height: {alto}px; object-fit: cover; }}""", f"""
    <div id="s2-bg">{vid("s2-vb", "assets/video/m02_MEMEcuriosidad.mp4", 0, d2)}</div>
    <div id="s2-fg">{vid("s2-vf", "assets/video/m02_MEMEcuriosidad.mp4", 0, d2)}</div>
    <div class="flash" id="s2-fl"></div>
    {rayas("s2-ra", False)}""", f"""
      tl.fromTo("#s2-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.2, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s2-fg", {{ scale: 1.35, rotate: -3 }}, {{ scale: 1, rotate: 0, duration: 0.22, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s2-fg", {{ x: "+=12", yoyo: true, repeat: 5, duration: 0.04, ease: "none" }}, 0.22);
      tl.to("#s2-fg", {{ scale: 1.08, duration: {round(d2 - 0.5, 3)}, ease: "none" }}, 0.5);
      // franjas con los 8 colores del logo cubren el meme
      tl.set("#s2-ra b", {{ transformOrigin: "0% 50%" }}, 0);
      tl.fromTo("#s2-ra b", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.24, ease: "power2.in", stagger: 0.02, immediateRender: false }}, {round(d2 - 0.38, 3)});""")
fx(2, 0.0, "muelle", -2)
fx(2, d2 - 0.38, "barrido_b", -2)

# ================================================================ S3 · T2V3_1 «Número 1. Profesores top con alto nivel académico.»
n, d3 = 3, D[3]
cams3 = '["#s3-cam"]'
U = {k: w(3, k) for k in ("número", "1", "profesores", "top", "con", "alto", "nivel", "académico")}
fin_h3 = round(U["profesores"] + 0.5, 3)
comp("s3", d3, f"""
    #s3-top .t {{ display: inline-block; }}
    #s3-top .eco {{ position: absolute; left: 0; top: 0; width: 1080px; text-align: center; color: transparent; opacity: 0;
      -webkit-text-stroke: 5px {MORADO_VINO}; text-shadow: none; }}""", f"""
    <div class="wh" id="s3-w">
    <div class="hh" id="s3-hh">
      <div class="cam" id="s3-cam">{vid("s3-v", "assets/video/m03_T2V3_1.mp4", 0, d3)}</div>
      <div class="tit" id="s3-top" style="top:200px;font-size:250px;color:{MORADO_VINO};z-index:2" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone data-layout-allow-overflow><span class="t">TOP</span><span class="eco" aria-hidden="true" data-layout-ignore>TOP</span><span class="eco" aria-hidden="true" data-layout-ignore>TOP</span></div>
    </div>
    <div class="hdr">{chip("s3-ch", "número")}{med("s3-m1", "1", AZUL)}</div>
    <div class="velo" id="s3-velo"></div>
    {fila("s3-a", [("Profesores", 1)], ("s3-t1", I_BIRRETE, "azul"))}
    {fila("s3-b", [("con", 0), ("alto", 1), ("nivel", 1), ("<br>", None), ("académico", 1)], ("s3-t2", I_NIVEL, "verde"))}
    </div>
    {rayas("s3-ra", True)}""", f"""
      // franjas que se abren
      tl.set("#s3-ra b", {{ transformOrigin: "100% 50%" }}, 0);
      tl.fromTo("#s3-ra b", {{ scaleX: 1 }}, {{ scaleX: 0, duration: 0.3, ease: "power2.out", stagger: 0.02, immediateRender: false }}, 0.02);
      tl.fromTo({cams3}, {{ scale: 1.1 }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      CHIP(tl, "#s3-ch", {U["número"]}, {fin_h3});
      MED(tl, "#s3-m1", {U["1"]}, {fin_h3});
      VELO(tl, "#s3-velo", {U["profesores"]}, {d3});
      {fila_js("#s3-a", [U["profesores"]], U["con"])}
      TILE(tl, "#s3-t1", {U["profesores"]});
      SLAM(tl, "#s3-top", {U["top"]}, {round(d3 - 0.2, 3)});
      PUNCH(tl, {cams3}, "540px 700px", {U["top"] + 0.22}, 1.0, 1.14, 0.4);
      {fila_js("#s3-b", [U["con"], U["alto"], U["nivel"], U["académico"]], d3)}
      TILE(tl, "#s3-t2", {U["con"]}, 12);
      tl.fromTo("#s3-t2 path", {{ scaleY: 0, svgOrigin: "50 88" }}, {{ scaleY: 1, svgOrigin: "50 88", duration: 0.45, ease: "back.out(1.6)", stagger: 0.06, immediateRender: false }}, {U["con"] + 0.1});
      // barrido rápido con desenfoque hacia la ventaja 2
      tl.to("#s3-w", {{ x: -110, scale: 1.2, filter: "blur(22px)", duration: 0.15, ease: "power3.in" }}, {round(d3 - 0.15, 3)});
      {mano("s3", 0.3, d3 - 0.12)}""")
fx(3, U["número"], "marimba_2", -5); fx(3, U["1"], "golpe", -1)
fx(3, 1.12, "aire", -6)                                        # la cámara de la toma se abre (zoom out real)
fx(3, U["profesores"] + 0.15, "campana", -5)
fx(3, U["top"] + 0.22, "punch", 0); fx(3, U["top"], "aire", -9)
fx(3, U["con"] + 0.1, "marimba_1", -5)
fx(3, d3 - 0.2, "barrido_a", -1)

# ================================================================ S4 · T3V3 «Número 2, fichas y boletines actualizados.»
n, d4 = 4, D[4]
V = {k: w(4, k) for k in ("número", "2", "fichas", "y", "boletines", "actualizados")}
# marcos de enfoque que siguen las fichas reales: cajas por fotograma de seguir_fichas.py (seguimiento_fichas.json),
# suavizadas en 3 fotogramas y con 14 px de margen
_SEG = json.loads((R / "seguimiento_fichas.json").read_text())
def caja(lado, t):
    v = _SEG["cajas"][lado]; ts = [r[0] for r in v]
    def at(i):
        j = [max(0, min(len(v) - 1, i + d)) for d in (-1, 0, 1)]
        return [sum(v[q][c] for q in j) / 3 for c in (1, 2, 3, 4)]
    i = max(0, min(len(v) - 2, int((t - ts[0]) * _SEG["fps"])))
    f = min(1, max(0, (t - ts[i]) / (ts[i + 1] - ts[i])))
    b0, b1 = at(i), at(i + 1)
    x0, y0, x1, y1 = [p + (q - p) * f for p, q in zip(b0, b1)]
    return (round(x0 - 14), round(y0 - 14), round(x1 + 14), round(y1 + 14))


# esquinas del marco: cada una se mueve con transformaciones (x/y), no con left/top (que saltan de píxel en píxel al renderizar)
ESQ = {"tl": (-1, -1), "tr": (1, -1), "bl": (-1, 1), "br": (1, 1)}
def _esq_xy(p, k):
    x0, y0, x1, y1 = k
    return (x0 - 6 if p[1] == "l" else x1 - 56), (y0 - 6 if p[0] == "t" else y1 - 56)


def marco(id_):
    esq = "".join(f'<i class="e {p}" id="{id_}-{p}"></i>' for p in ESQ)
    return f'<div class="marco" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>{esq}</div>'


ENT = 0.22   # entrada del marco: las esquinas llegan desde fuera
def marco_js(id_, keys, a, b):
    js = [f'tl.fromTo("#{id_}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, ease: "power2.out", immediateRender: false }}, {a});']
    for p, (sx, sy) in ESQ.items():
        x, y = _esq_xy(p, keys[0][1])
        js.append(f'tl.fromTo("#{id_}-{p}", {{ x: {x + 46 * sx}, y: {y + 46 * sy} }}, {{ x: {x}, y: {y}, duration: {ENT}, ease: "back.out(2)", immediateRender: true }}, {a});')
    prev = None
    for t, k in keys:
        if prev is not None and t > a:
            t0 = max(prev, a + ENT)
            if t > t0:
                for p in ESQ:
                    x, y = _esq_xy(p, k)
                    js.append(f'tl.to("#{id_}-{p}", {{ x: {x}, y: {y}, duration: {t - t0:.3f}, ease: "none" }}, {t0:.3f});')
        prev = t
    js.append(f'tl.to("#{id_}", {{ opacity: 0, duration: 0.18, ease: "power2.in" }}, {b - 0.18:.2f});')
    return "\n      ".join(js)


aL, aR = V["fichas"], V["boletines"]
fin_marcos = round(d4 - 0.3, 2)
def claves(lado, a, b):
    out, t = [], a + ENT
    while t < b + 0.001:
        out.append((round(t, 3), caja(lado, t))); t += 2 / 30
    return out
kl, kr = claves("izq", aL, fin_marcos), claves("der", aR, fin_marcos)
comp("s4", d4, f"""
    .marco {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0; z-index: 6; pointer-events: none; }}
    .marco .e {{ position: absolute; left: 0; top: 0; width: 62px; height: 62px; border: 0 solid #fff; filter: drop-shadow(0 3px 6px rgba(0,0,0,.55)); }}
    .marco .tl {{ border-left-width: 11px; border-top-width: 11px; border-top-left-radius: 18px; }}
    .marco .tr {{ border-right-width: 11px; border-top-width: 11px; border-top-right-radius: 18px; }}
    .marco .bl {{ border-left-width: 11px; border-bottom-width: 11px; border-bottom-left-radius: 18px; }}
    .marco .br {{ border-right-width: 11px; border-bottom-width: 11px; border-bottom-right-radius: 18px; }}
    #s4-act {{ position: absolute; width: 150px; height: 150px; border-radius: 50%; background: {AMARILLO}; opacity: 0; z-index: 7;
      box-shadow: inset 0 5px 0 rgba(255,255,255,.4), inset 0 -8px 0 rgba(0,0,0,.12), 0 0 0 8px #fff, 0 18px 36px rgba(0,0,0,.35); }}
    #s4-act svg {{ position: absolute; left: 25px; top: 25px; width: 100px; height: 100px; overflow: visible; }}
    #s4-act svg * {{ fill: none; stroke: #111; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}""", f"""
    <div class="wh" id="s4-w">
    <div class="hh" id="s4-hh">
      <div class="cam" id="s4-cam">{vid("s4-v", "assets/video/m04_T3V3.mp4", 0, d4)}</div>
      <div class="cam" id="s4-trk">
        {marco("s4-ml")}
        {marco("s4-mr")}
        <div id="s4-act" style="left:{caja("der", V["actualizados"])[2] - 100}px;top:{caja("der", V["actualizados"])[1] - 80}px" data-layout-allow-overlap data-layout-allow-occlusion><svg viewBox="0 0 100 100">{I_ACTUAL}</svg></div>
      </div>
    </div>
    <div class="hdr">{chip("s4-ch", "número")}{med("s4-m2", "2", MARRON)}</div>
    <div class="velo" id="s4-velo"></div>
    {fila("s4-a", [("fichas", 1), ("y", 0), ("boletines", 1), ("<br>", None), ("actualizados", 1)])}
    </div>""", f"""
      // barrido rápido de entrada (viene de la ventaja 1)
      tl.fromTo("#s4-w", {{ x: 110, scale: 1.2, filter: "blur(22px)" }}, {{ x: 0, scale: 1, filter: "blur(0px)", duration: 0.26, ease: "expo.out", immediateRender: false }}, 0);
      CHIP(tl, "#s4-ch", {V["número"]}, {fin_marcos});
      MED(tl, "#s4-m2", {V["2"]}, {fin_marcos});
      VELO(tl, "#s4-velo", {V["fichas"]}, {d4});
      {fila_js("#s4-a", [V["fichas"], V["y"], V["boletines"], V["actualizados"]], d4)}
      {marco_js("s4-ml", kl, aL, fin_marcos)}
      {marco_js("s4-mr", kr, aR, fin_marcos)}
      tl.fromTo("#s4-act", {{ opacity: 0, scale: 2.2, rotation: -90 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {V["actualizados"]});
      tl.fromTo("#s4-act svg", {{ rotation: 0 }}, {{ rotation: 360, duration: 0.6, ease: "power2.inOut", immediateRender: false }}, {V["actualizados"] + 0.2});
      tl.to("#s4-act", {{ opacity: 0, scale: 0.6, duration: 0.15, ease: "power2.in" }}, {fin_marcos});
      PUNCH(tl, ["#s4-cam", "#s4-trk"], "540px 640px", {V["actualizados"]}, 1.0, 1.1, 0.4);
      // barrido vertical con desenfoque hacia la ventaja 3
      tl.to("#s4-w", {{ y: -300, scale: 1.12, filter: "blur(24px)", duration: 0.16, ease: "power3.in" }}, {round(d4 - 0.16, 3)});
      {mano("s4", 0.3, d4 - 0.18)}""")
fx(4, V["número"], "marimba_2", -5); fx(4, V["2"], "golpe", -1)
fx(4, aL, "marimba_1", -6); fx(4, aR, "marimba_2", -6)
fx(4, V["actualizados"], "punch", -1); fx(4, V["actualizados"] + 0.2, "campana", -5)
fx(4, d4 - 0.22, "barrido_b", -1)

# ================================================================ S5 · T4V3 «Número 3, grupos reducidos, solo 35 alumnos por salón, y un ambiente motivador.»
n, d5 = 5, D[5]
cams5 = '["#s5-cam"]'
X = {k: w(5, k) for k in ("número", "3", "grupos", "reducidos", "solo", "35", "alumnos", "por", "salón", "y", "un", "ambiente", "motivador")}
fin_h5 = round(X["solo"] - 0.08, 3)
fin_35 = round(X["y"] - 0.02, 3)
H = 220   # alto de cada cifra del contador
c5_html, c5_js = confeti("s5-k", 540, 1245, n=16, dist=(280, 520), z=19)
comp("s5", d5, f"""
    #s5-35 {{ position: relative; flex: none; display: flex; opacity: 0; filter: drop-shadow(0 10px 0 rgba(0,0,0,.10)) drop-shadow(0 18px 34px rgba(0,0,0,.28)); }}
    #s5-35 .win {{ position: relative; width: 140px; height: {H}px; overflow: hidden; }}
    #s5-35 .col {{ position: absolute; left: 0; top: 0; width: 140px; }}
    #s5-35 .col i {{ display: block; height: {H}px; font-style: normal; font-weight: 900; font-size: {H}px; line-height: {H}px; text-align: center;
      color: #01683A; letter-spacing: -0.04em; }}   /* verde de la marca, tono oscuro de las baldosas (contraste) */
    #s5-ray {{ position: absolute; left: {640 - 290}px; top: {250 - 290}px; width: 580px; height: 580px; z-index: 17; }}""", f"""
    <div class="wh" id="s5-w">
    <div class="hh" id="s5-hh">
      <div class="cam" id="s5-cam">{vid("s5-v", "assets/video/m05_T4V3.mp4", 0, d5)}</div>
    </div>
    {rayos_svg(150, 250, "rayos", "s5-ray")}
    <div class="hdr">{chip("s5-ch", "número")}{med("s5-m3", "3", VERDE)}</div>
    <div class="hdr" style="gap:22px;top:120px;height:260px">{chip("s5-solo", "solo")}<div id="s5-35" role="img" aria-label="35" data-layout-allow-overlap data-layout-allow-safe-zone data-layout-allow-overflow>
      <div class="win" aria-hidden="true" data-layout-ignore><div class="col" id="s5-d1">{"".join(f"<i>{k}</i>" for k in range(4))}</div></div>
      <div class="win" aria-hidden="true" data-layout-ignore><div class="col" id="s5-d2">{"".join(f"<i>{k % 10}</i>" for k in range(16))}</div></div></div></div>
    {c5_html}
    <div class="velo" id="s5-velo"></div>
    <div class="fila" id="s5-g" data-layout-allow-overlap data-layout-allow-safe-zone><div class="tile verde" id="s5-t1"><svg viewBox="0 0 100 100">{I_GRUPO}</svg></div>
      <div class="txt big"><div id="s5-g1">{letras("GRUPOS")}</div><div id="s5-g2" style="color:{AMARILLO}">{letras("REDUCIDOS")}</div></div></div>
    {fila("s5-b", [("alumnos", 0), ("por", 0), ("salón", 1)])}
    {fila("s5-c", [("y", 0), ("un", 0), ("ambiente", 1), ("<br>", None), ("motivador", 1)], ("s5-t2", I_COHETE, "naranja"))}
    </div>""", f"""
      // barrido vertical de entrada (viene de la ventaja 2)
      tl.fromTo("#s5-w", {{ y: 300, scale: 1.12, filter: "blur(24px)" }}, {{ y: 0, scale: 1, filter: "blur(0px)", duration: 0.28, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo({cams5}, {{ scale: 1.0 }}, {{ scale: 1.05, duration: {round(X["35"], 3)}, ease: "none", immediateRender: false }}, 0);
      CHIP(tl, "#s5-ch", {X["número"]}, {fin_h5});
      MED(tl, "#s5-m3", {X["3"]}, {fin_h5});
      VELO(tl, "#s5-velo", {X["grupos"]}, {d5});
      // GRUPOS REDUCIDOS (titular de la ventaja, en la franja del subtítulo)
      tl.set("#s5-g", {{ opacity: 1, y: 0, filter: "blur(0px)" }}, {X["grupos"]});
      TILE(tl, "#s5-t1", {X["grupos"]});
      SUBE(tl, "#s5-g1", {X["grupos"]});
      JUNTA(tl, "#s5-g2", {X["reducidos"]});
      tl.to("#s5-g", {{ opacity: 0, y: -12, filter: "blur(6px)", duration: 0.12, ease: "power2.in" }}, {round(X["alumnos"] - 0.12, 3)});
      // solo 35: etiqueta y contador de rodillo 00 → 35
      CHIP(tl, "#s5-solo", {X["solo"]}, {fin_35});
      tl.fromTo("#s5-35", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", immediateRender: false }}, {round(X["35"] - 0.1, 3)});
      tl.fromTo("#s5-d1", {{ y: 0 }}, {{ y: {-3 * H}, duration: 0.6, ease: "power3.out", immediateRender: false }}, {X["35"]});
      tl.fromTo("#s5-d2", {{ y: 0 }}, {{ y: {-15 * H}, duration: 0.6, ease: "power3.out", immediateRender: false }}, {X["35"]});
      tl.fromTo("#s5-35", {{ scale: 1 }}, {{ scale: 1.14, duration: 0.1, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, {round(X["35"] + 0.6, 3)});
      tl.fromTo("#s5-ray", {{ opacity: 1, scale: 0.4, rotation: -10 }}, {{ opacity: 0, scale: 1.3, rotation: 12, duration: 0.6, ease: "power2.out", immediateRender: false }}, {round(X["35"] + 0.62, 3)});
      tl.to("#s5-35", {{ opacity: 0, y: -20, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }}, {round(fin_35 - 0.2, 3)});
      PUNCH(tl, {cams5}, "540px 620px", {round(X["35"] + 0.6, 3)}, 1.05, 1.12, 0.4);
      {fila_js("#s5-b", [X["alumnos"], X["por"], X["salón"]], X["y"])}
      // y un ambiente motivador: cohete y confeti de estrellas
      {fila_js("#s5-c", [X["y"], X["un"], X["ambiente"], X["motivador"]], d5)}
      TILE(tl, "#s5-t2", {X["y"]}, 12);
      tl.fromTo("#s5-t2 svg", {{ x: 0 }}, {{ x: 2, duration: 0.05, ease: "none", yoyo: true, repeat: 9, immediateRender: false }}, {X["motivador"]});
      {confeti_js(c5_js, X["motivador"] + 0.05)}
      tl.fromTo({cams5}, {{ scale: 1.05 }}, {{ scale: 1.1, duration: {round(d5 - X["y"], 3)}, ease: "sine.inOut", immediateRender: false }}, {X["y"]});""")
fx(5, X["número"], "marimba_2", -5); fx(5, X["3"], "golpe", -1)
fx(5, X["grupos"], "marimba_1", -5); fx(5, X["reducidos"], "barrido_b", -8)
fx(5, X["solo"], "marimba_2", -6); fx(5, X["35"], "rodillo", -3); fx(5, X["35"] + 0.6, "punch", -1)
fx(5, X["y"] + 0.05, "campana", -5); fx(5, X["motivador"] + 0.05, "destello", -5)
fx(5, d5 - 0.05, "punch", -3)

# ================================================================ S6 · T4V3 «No lo olvides, te espero en la academia más exclusiva del Cusco: High Academy.»
n, d6 = 6, D[6]
cams6 = '["#s6-cam"]'
Y = {k: w(6, k) for k in ("no", "lo", "olvides", "te", "espero", "en", "la", "academia", "más", "exclusiva", "del", "cusco", "high", "academy")}
LG = (405, 80, 270)   # logo: left, top, lado (por encima de la cabeza)
IRIS = (540, LG[1] + LG[2] // 2)
c6_html, c6_js = confeti("s6-k", 540, IRIS[1], n=18, dist=(300, 560))
fin_nlo = round(Y["en"] - 0.05, 3)
fin_exc = round(Y["high"] - 0.02, 3)
comp("s6", d6, f"""
    #s6-nlo {{ position: absolute; left: 0; top: 130px; width: 1080px; text-align: center; font-weight: 900; font-size: 112px; line-height: 1.12;
      letter-spacing: -0.04em; color: {ROJO}; white-space: nowrap; z-index: 18; text-shadow: 0 8px 0 rgba(0,0,0,.10), 0 16px 34px rgba(0,0,0,.25); }}
    #s6-nlo span {{ display: inline-block; opacity: 0; margin: 0 14px; }}
    #s6-exc {{ position: absolute; left: 0; top: 130px; width: 1080px; height: 260px; display: flex; flex-direction: column; align-items: center;
      gap: 8px; z-index: 18; }}
    #s6-exc .t {{ font-weight: 900; font-size: 116px; line-height: 1; letter-spacing: -0.04em; color: {AZUL}; white-space: nowrap;
      text-shadow: 0 8px 0 rgba(0,0,0,.10), 0 16px 34px rgba(0,0,0,.25); }}
    #s6-exc .t .c {{ opacity: 0; }}
    #s6-logo {{ position: absolute; left: {LG[0]}px; top: {LG[1]}px; width: {LG[2]}px; height: {LG[2]}px; object-fit: contain; opacity: 0; z-index: 17;
      filter: drop-shadow(0 14px 30px rgba(0,0,0,.25)); }}""", f"""
    <div class="wh" id="s6-w">
    <div class="hh" id="s6-hh">
      <div class="cam" id="s6-cam">{vid("s6-v", "assets/video/m06_T4V3.mp4", 0, d6)}</div>
    </div>
    <div id="s6-nlo" data-layout-allow-overlap data-layout-allow-safe-zone><span id="s6-n1">¡NO</span> <span id="s6-n2">LO</span><br><span id="s6-n3">OLVIDES!</span></div>
    <div id="s6-exc" data-layout-allow-overlap data-layout-allow-safe-zone>{chip("s6-mas", "más")}<div class="t" id="s6-ex">{letras("EXCLUSIVA")}</div></div>
    {c6_html}
    <img id="s6-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-overlap data-layout-allow-safe-zone>
    <div class="velo" id="s6-velo"></div>
    {fila("s6-a", [("te", 0), ("espero", 0), ("<br>", None), ("en", 0), ("la", 0), ("academia", 1)])}
    {fila("s6-b", [("más", 1), ("exclusiva", 1), ("<br>", None), ("del", 0), ("Cusco", 1)], ("s6-t1", I_PIN, "rojo"))}
    {fila("s6-c", [("High", 1), ("Academy", 1)])}
    </div>
    <div class="flash" id="s6-fl"></div>
    <svg class="iris" id="s6-iris" viewBox="0 0 1080 1920" data-layout-allow-overlap data-layout-allow-occlusion>
      <g id="s6-ia"><polygon points="{estrella8(IRIS[0], IRIS[1], 150, 92)}" fill="{AMARILLO}"/></g>
      <g id="s6-ib"><polygon points="{estrella8(IRIS[0], IRIS[1], 150, 92)}" fill="#fff"/></g>
    </svg>""", f"""
      // salto a plano corto (misma toma) con destello
      tl.fromTo("#s6-fl", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.22, ease: "power2.out", immediateRender: false }}, 0);
      tl.set({cams6}, {{ transformOrigin: "540px 400px" }}, 0);   // acercamiento anclado a lo alto de la cabeza: deja aire arriba
      tl.fromTo({cams6}, {{ scale: 1.26 }}, {{ scale: 1.14, duration: 0.35, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo({cams6}, {{ scale: 1.14 }}, {{ scale: 1.19, duration: {round(d6 - 0.35, 3)}, ease: "none", immediateRender: false }}, 0.35);
      // ¡NO / LO / OLVIDES!: tres sellos al ritmo de la voz
      SELLO(tl, "#s6-n1", {Y["no"]}, -4); SELLO(tl, "#s6-n2", {Y["lo"]}, 3); SELLO(tl, "#s6-n3", {Y["olvides"]}, -3);
      tl.to("#s6-nlo", {{ opacity: 0, y: -20, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }}, {round(fin_nlo - 0.2, 3)});
      VELO(tl, "#s6-velo", {Y["te"]}, {d6});
      {fila_js("#s6-a", [Y["te"], Y["espero"], Y["en"], Y["la"], Y["academia"]], Y["más"])}
      // MÁS EXCLUSIVA: etiqueta y letras que giran en 3D
      CHIP(tl, "#s6-mas", {Y["más"]}, {fin_exc});
      GIRA(tl, "#s6-ex", {Y["exclusiva"]});
      tl.to("#s6-ex", {{ opacity: 0, y: -20, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }}, {round(fin_exc - 0.2, 3)});
      {fila_js("#s6-b", [Y["más"], Y["exclusiva"], Y["del"], Y["cusco"]], Y["high"])}
      // el pin de ubicación cae sobre «Cusco»
      tl.fromTo("#s6-t1", {{ opacity: 0, y: -260, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "bounce.out", immediateRender: false }}, {round(Y["más"], 3)});
      tl.fromTo("#s6-t1 svg *", {{ strokeDasharray: 400, strokeDashoffset: 400 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.06, immediateRender: false }}, {round(Y["más"] + 0.15, 3)});
      tl.fromTo("#s6-t1", {{ scale: 1 }}, {{ scale: 1.15, duration: 0.1, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, {Y["cusco"]});
      {fila_js("#s6-c", [Y["high"], Y["academy"]], d6)}
      // logo: entra girando con confeti; de su centro nace el iris de la estrella de 8 puntas hacia el cierre
      tl.fromTo("#s6-logo", {{ opacity: 0, scale: 0.3, rotation: -140 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, {Y["high"]});
      {confeti_js(c6_js, Y["high"] + 0.12)}
      tl.set(["#s6-ia", "#s6-ib"], {{ scale: 0, svgOrigin: "{IRIS[0]} {IRIS[1]}" }}, 0);
      tl.fromTo("#s6-ia", {{ scale: 0, rotation: 0, svgOrigin: "{IRIS[0]} {IRIS[1]}" }}, {{ scale: 22, rotation: 60, svgOrigin: "{IRIS[0]} {IRIS[1]}", duration: 0.32, ease: "power2.in", immediateRender: false }}, {round(d6 - 0.34, 3)});
      tl.fromTo("#s6-ib", {{ scale: 0, rotation: 0, svgOrigin: "{IRIS[0]} {IRIS[1]}" }}, {{ scale: 22, rotation: 75, svgOrigin: "{IRIS[0]} {IRIS[1]}", duration: 0.27, ease: "power2.in", immediateRender: false }}, {round(d6 - 0.27, 3)});""")
fx(6, 0.0, "punch", -4)
fx(6, Y["no"], "sello", -1); fx(6, Y["lo"], "sello", -3); fx(6, Y["olvides"] + 0.02, "sello", 0)
fx(6, Y["más"], "plop", -4); fx(6, Y["más"] + 0.05, "marimba_1", -7); fx(6, Y["exclusiva"] + 0.1, "destello", -6)
fx(6, Y["cusco"], "marimba_2", -6)
fx(6, Y["high"], "arpegio", -3)
fx(0, FIN_VOZ - 0.95, "subida", -8); fx(0, FIN_VOZ - 0.32, "barrido_b", -2)

# ================================================================ S7 · cierre del cliente (8 s, acercamiento y logo animado; = vídeo 2 v014+)
LX, LY, LW, LH = 406, 405, 270, 269   # logo dentro de la imagen de cierre, a 1080×1920
comp("s7", CIERRE, f"""
    #s7-zoom {{ position: absolute; inset: 0; transform-origin: 540px 900px; }}
    #s7-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; filter: blur(18px); }}
    /* parche de papel (zona vacía a la izquierda del logo) que tapa el logo impreso */
    #s7-parche {{ position: absolute; left: {LX - 60}px; top: {LY - 60}px; width: {LW + 120}px; height: {LH + 120}px;
      background: url("assets/img/cierre-high-academy.png") no-repeat; background-size: 1080px 1920px;
      background-position: {-(LX - 60) + 400}px {-(LY - 60)}px;
      -webkit-mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); }}
    #s7-velo {{ position: absolute; inset: 0; background: #fff; opacity: .84; z-index: 3; }}
    #s7-logo {{ position: absolute; left: {LX}px; top: {LY}px; width: {LW}px; height: {LH}px; object-fit: contain; z-index: 4;
      filter: drop-shadow(0 10px 24px rgba(0,0,0,.18)); }}
    .brillo5 {{ position: absolute; top: -400px; left: -700px; width: 380px; height: 2800px; z-index: 5; pointer-events: none; opacity: .55;
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9), rgba(255,255,255,0)); transform: rotate(18deg); mix-blend-mode: soft-light; }}""", f"""
    <div id="s7-zoom">
      <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
      <div id="s7-parche" data-layout-ignore></div>
      <div id="s7-velo" data-layout-ignore></div>
      <img id="s7-logo" src="assets/img/logo-high-academy_transparente.png" alt="" data-layout-allow-overlap>
      <div class="brillo5" id="s7-b1" data-layout-ignore data-layout-allow-overflow></div>
      <div class="brillo5" id="s7-b2" data-layout-ignore data-layout-allow-overflow></div>
    </div>
    <div class="flash" id="s7-fl"></div>""", f"""
      tl.fromTo("#s7-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s7-img", {{ filter: "blur(18px)" }}, {{ filter: "blur(0px)", duration: 0.55, ease: "power2.out", immediateRender: false }}, 0.85);
      tl.fromTo("#s7-velo", {{ opacity: 0.84 }}, {{ opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, 0.85);
      tl.fromTo("#s7-logo", {{ x: {540 - LX - LW // 2}, y: {960 - LY - LH // 2}, scale: 0.2, rotation: -260, opacity: 0 }},
                {{ scale: 2.3, rotation: 0, opacity: 1, duration: 0.7, ease: "back.out(1.6)", immediateRender: false }}, 0.05);
      tl.to("#s7-logo", {{ scale: 2.45, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.62);
      tl.to("#s7-logo", {{ x: 0, y: 0, scale: 1, rotation: 360, duration: 0.55, ease: "power3.inOut" }}, 0.9);
      tl.to("#s7-logo", {{ scale: 1.14, duration: 0.1, ease: "power2.out" }}, 1.45);
      tl.to("#s7-logo", {{ scale: 1, duration: 0.45, ease: "elastic.out(1, 0.45)" }}, 1.55);
      tl.to("#s7-logo", {{ rotation: 368, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.0);
      tl.to("#s7-logo", {{ scale: 1.05, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.3);
      tl.fromTo("#s7-zoom", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {CIERRE}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s7-b1", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 1.6);
      tl.fromTo("#s7-b2", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 4.6);""")
fx(0, FIN_VOZ, "caida", -2)
fx(0, FIN_VOZ + 0.05, "arpegio", -5)
fx(0, FIN_VOZ + 0.9, "aire", -8); fx(0, FIN_VOZ + 1.45, "punch", -4)
fx(0, FIN_VOZ + 1.6, "destello", -9); fx(0, FIN_VOZ + 4.6, "destello", -10)

# ================================================================ index
TOTAL = round(FIN_VOZ + CIERRE, 3)
AUDIO = f"assets/audio/mezcla_{VER}.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in sorted(SEG))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Tres ventajas para matricularte (vídeo 3, {VER})</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_{VER}.py (EDL: ../../edl.json) -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <audio id="audio" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
(R / f"momentos_{VER}.json").write_text(json.dumps({"efectos": [{"t": t, "efecto": e, "ajuste_db": a} for t, e, a in sorted(SFX)],
                                                   "fin_voz": FIN_VOZ, "total": TOTAL}, indent=1, ensure_ascii=False))
print("ok", TOTAL, len(SFX), "efectos")
