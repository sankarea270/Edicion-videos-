"""High Academy · vídeo 3 «Te doy tres ventajas para matricularte» (profe Miguel Ugarte, «el zorro de física»), v001.

Pedido del cliente: «Este clip faltaba, únelo y ordénalo; mejora los diseños, transiciones, efectos y más; toma de referencia
Habita y Prestaclick: tienen estilos y animaciones, pero en la academia falta eso».
- De Habita y Prestaclick se toman SOLO las técnicas de animación. Identidad 100 % High Academy (HIGH-ACADEMY/CLAUDE.md:
  no mezclar logos, colores ni tipografía): Poppins, paleta del logo (estrella de 8 puntas), texto negro, logo y cierre de la marca.
- Sistema de diseño v001:
  · subtítulos del vídeo 1 (Poppins 800 blanco, palabra clave amarilla) que ahora aparecen PALABRA A PALABRA al ritmo de la voz
    (cada palabra sube con desenfoque), sobre un velo oscuro muy suave para que se lean sobre la camiseta blanca;
  · palabras grandes detrás de la cabeza (silueta recortada solo hasta el cuello): las letras suben con desenfoque y escala, una a una;
  · medallas de número (disco con el color de la marca, cifra blanca, órbita punteada que gira y 8 rayos con los 8 colores del logo)
    con etiqueta amarilla «número» (caja que se abre, como la de Prestaclick, en el amarillo de High Academy);
  · baldosas 3D con icono de línea que se dibuja (átomo, matrícula, birrete, niveles, actualizar) en colores de la marca;
  · marcos de enfoque que siguen las dos fichas reales que el profe muestra (posición medida fotograma a fotograma);
  · confeti de estrellas de 8 puntas con los colores del logo cuando aparece el logo;
  · transiciones con razón: golpe de zoom con destello (al meme), franjas diagonales con los 8 colores del logo (meme → ventaja 1),
    barrido rápido con desenfoque (ventaja 1 → ventaja 2), iris con la estrella de 8 puntas (→ cierre);
  · cámara en mano suave y golpes de zoom sobre la cara en las palabras fuertes.
- Cierre de 8 s con acercamiento y logo animado: el aprobado en el vídeo 2 (v014+), igual.
- Datos: solo lo que dice la voz y la imagen de cierre. Solo se grabaron las ventajas 1 y 2: no se muestra ninguna «3.ª ventaja»
  ni listas de tres filas.
Montaje: ../../edl.json (montar_edl.py). Palabras: ../../01_transcripcion/palabras_montaje.json.
Uso: python3 construir_v001.py (desde 03_escenas/reel). Escribe compositions/s1…s5.html, index.html y momentos_v001.json (efectos).
"""
import json, math, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)
VER = "v001"

AZUL, VERDE, ROJO, AMARILLO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E"
MORADO_VINO, VERDE_CLARO, NARANJA, MARRON, MORADO = "#822459", "#9AC63F", "#F57021", "#8F331E", "#610074"
LOGO8 = [AZUL, VERDE, ROJO, AMARILLO, MORADO, VERDE_CLARO, NARANJA, MARRON]   # colores de la estrella del logo

EDL = json.loads((R.parent.parent / "edl.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}
D = {n: SEG[n][2] for n in SEG}
PAL = json.loads((R.parent.parent / "01_transcripcion/palabras_montaje.json").read_text())
FIN_VOZ = EDL["fin_voz"]
CIERRE = 8.0
SFX = []   # (tiempo de montaje, efecto, ajuste dB) → momentos_v001.json para mezcla_v001.py


def w(n, texto, k=0):
    """Inicio local (en la escena n) de la k-ésima aparición de la palabra."""
    toma = {1: "T1V3", 3: "T2V3_1", 4: "T3V3"}[n]
    c = [p for p in PAL if p["toma"] == toma and p["text"].strip(",.").lower() == texto.lower()]
    return round(c[k]["start"] - SEG[n][1], 3)


def fx(n, t_local, efecto, adj=0):
    SFX.append((round(SEG[n][1] + t_local, 3) if n else round(t_local, 3), efecto, adj))


FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w_}-normal.woff2") format("woff2"); font-weight: {w_}; font-style: normal; font-display: block; }}'
    for w_ in (400, 600, 800, 900))

BASE = f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #f4f4f4; font-family: "Poppins", sans-serif; }}
    .wh {{ position: absolute; inset: 0; }}
    .hh {{ position: absolute; inset: 0; transform: scale(1.03); }}
    .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .cam video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    /* palabra grande detrás de la cabeza */
    .tras {{ position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; opacity: 0; text-shadow: 0 10px 30px rgba(0,0,0,.18); }}
    .tras .c {{ display: inline-block; }}
    /* subtítulo a la altura del ombligo, palabra a palabra */
    .sub {{ position: absolute; left: 60px; width: 960px; top: 1150px; text-align: center; color: #fff; font-weight: 800; font-size: 74px;
      line-height: 1.05; letter-spacing: -0.01em; opacity: 0;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55); }}
    .sub .w {{ display: inline-block; opacity: 0; }}
    .sub b {{ color: {AMARILLO}; font-weight: 900; }}
    .velo {{ position: absolute; left: 0; top: 1010px; width: 1080px; height: 380px; pointer-events: none; opacity: 0; z-index: 15;
      background: radial-gradient(80% 50% at 50% 50%, rgba(12,10,30,.60) 0%, rgba(12,10,30,.55) 40%, rgba(12,10,30,.24) 72%, rgba(12,10,30,0) 100%); }}
    .flash {{ position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }}
    /* etiqueta amarilla de la marca, texto negro */
    .chip {{ position: absolute; padding: 8px 30px 14px; border-radius: 20px; background: {AMARILLO}; color: #111; font-weight: 800;
      font-size: 70px; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; opacity: 0; z-index: 18;
      box-shadow: 0 6px 0 rgba(0,0,0,.12), 0 16px 36px rgba(0,0,0,.28); }}
    .chip .c {{ display: inline-block; }}
    /* medalla de número */
    .med {{ position: absolute; width: 300px; height: 300px; opacity: 0; z-index: 18; }}
    .med .dis {{ position: absolute; left: 30px; top: 30px; width: 240px; height: 240px; border-radius: 50%;
      display: flex; align-items: center; justify-content: center; color: #fff; font-weight: 900; font-size: 190px; line-height: 1;
      box-shadow: inset 0 8px 0 rgba(255,255,255,.28), inset 0 -12px 0 rgba(0,0,0,.22), 0 0 0 10px #fff, 0 24px 50px rgba(0,0,0,.35); }}
    .med .dis span {{ display: block; transform: translateY(8px); text-shadow: 0 6px 18px rgba(0,0,0,.3); }}
    .med svg {{ position: absolute; inset: 0; width: 300px; height: 300px; overflow: visible; }}
    .med .orb {{ fill: none; stroke: #fff; stroke-width: 7; stroke-dasharray: 3 21; stroke-linecap: round; filter: drop-shadow(0 2px 3px rgba(0,0,0,.45)); }}
    .rayos {{ position: absolute; overflow: visible; opacity: 0; z-index: 17; pointer-events: none; }}
    .rayos line {{ stroke-width: 18; stroke-linecap: round; }}
    /* baldosa 3D con icono de línea */
    .tile {{ position: absolute; width: 190px; height: 190px; border-radius: 46px; opacity: 0; z-index: 12;
      box-shadow: inset 0 6px 0 rgba(255,255,255,.30), inset 0 -10px 0 rgba(0,0,0,.20), 0 24px 46px rgba(0,0,0,.35); }}
    .tile svg {{ position: absolute; left: 28px; top: 28px; width: 134px; height: 134px; overflow: visible; }}
    .tile svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }}
    .tile.azul {{ background: linear-gradient(145deg, #5a8fd6 0%, {AZUL} 55%, #133f76 100%); }}
    .tile.verde {{ background: linear-gradient(145deg, #45c98a 0%, {VERDE} 55%, #01683a 100%); }}
    .tile.vino {{ background: linear-gradient(145deg, #b2548b 0%, {MORADO_VINO} 55%, #56163b 100%); }}
    .tile.naranja {{ background: linear-gradient(145deg, #ffa064 0%, {NARANJA} 55%, #b94c0f 100%); }}
    /* confeti de estrellas de 8 puntas */
    .conf {{ position: absolute; width: 56px; height: 56px; opacity: 0; z-index: 3; overflow: visible; }}
    /* transiciones */
    .rayas {{ position: absolute; left: -760px; top: -540px; width: 2600px; height: 3000px; display: flex; transform: rotate(-16deg); z-index: 45; pointer-events: none; }}
    .rayas b {{ display: block; flex: 1; height: 100%; }}
    .iris {{ position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 45; pointer-events: none; overflow: visible; }}"""

JS = """
      // entrada de cada toma: zoom que se asienta con desenfoque y destello corto
      const ENTER = (tl, cams, fl, s0) => {
        tl.fromTo(cams, { scale: s0 + 0.08, filter: "blur(8px)" }, { scale: s0, filter: "blur(0px)", duration: 0.32, ease: "expo.out", immediateRender: false }, 0);
        if (fl) tl.fromTo(fl, { opacity: 0.5 }, { opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }, 0); };
      // palabra grande detrás de la cabeza: las letras suben con desenfoque y escala, una a una
      const TRAS = (tl, sel, a, b, st = 0.035) => {
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: 130, scale: 1.25, filter: "blur(14px)" }, { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "back.out(1.5)", stagger: st, immediateRender: false }, a);
        tl.fromTo(sel, { scale: 1 }, { scale: 1.04, duration: Math.max(0.3, b - a - 0.25), ease: "none", immediateRender: false }, a + 0.05);
        tl.to(sel, { opacity: 0, y: -24, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }, b - 0.2); };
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
      const MED = (tl, sel, ray, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.2, rotation: -200 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.7)", immediateRender: false }, a);
        tl.fromTo(sel + " .orb", { rotation: 0, svgOrigin: "150 150" }, { rotation: 140, svgOrigin: "150 150", duration: b - a, ease: "none", immediateRender: false }, a);
        tl.fromTo(ray, { opacity: 1, scale: 0.35, rotation: -10 }, { opacity: 0, scale: 1.25, rotation: 12, duration: 0.6, ease: "power2.out", immediateRender: false }, a + 0.08);
        tl.to(sel, { opacity: 0, scale: 0.7, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, b - 0.22); };
      // baldosa 3D: entra girando con rebote, el icono se dibuja y flota
      const TILE = (tl, sel, t, rot = -12) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.5, rotate: rot, y: 40 }, { opacity: 1, scale: 1, rotate: rot / 4, y: 0, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", stagger: 0.05, immediateRender: false }, t + 0.1);
        tl.to(sel, { y: -10, duration: 1.2, ease: "sine.inOut" }, t + 0.5); };
      const TOUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.75, filter: "blur(6px)", duration: 0.22, ease: "power2.in" }, t);
      const VELO = (tl, sel, a, b) => { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power2.out", immediateRender: false }, a);
        tl.to(sel, { opacity: 0, duration: 0.25, ease: "power2.in" }, b - 0.25); };"""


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


def mano(cid, t0, t1):
    """Cámara en mano suave (vídeo 2): deriva lenta determinista, un punto cada 0,3 s."""
    out, t, n = [], t0, int(cid[1:])
    while t + 0.3 <= t1:
        u = t + 0.3
        x = 6 * math.sin(2 * math.pi * 0.37 * u + n) + 3 * math.sin(2 * math.pi * 0.91 * u + 2 * n)
        y = 4 * math.sin(2 * math.pi * 0.29 * u + 1.7 * n) + 2 * math.sin(2 * math.pi * 1.13 * u + 0.4)
        r = 0.18 * math.sin(2 * math.pi * 0.23 * u + 0.9 * n)
        out.append(f'tl.to("#{cid}-hh", {{ x: {x:.2f}, y: {y:.2f}, rotation: {r:.3f}, duration: 0.3, ease: "sine.inOut" }}, {t:.2f});')
        t = u
    return "\n      ".join(out)


def letras(s):
    return "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.3em">&nbsp;</span>' for c in s)


def tras(id_, text, top, size, color, z=2):
    return (f'<div class="tras" id="{id_}" style="top:{top}px;font-size:{size}px;color:{color};z-index:{z}" '
            f'data-layout-allow-overlap data-layout-allow-occlusion>{letras(text)}</div>')


def sub(id_, palabras, top=None):
    """palabras: lista de (texto, clave). Cada palabra es un span .w animado a su tiempo."""
    h, i = [], 0
    for p, k in palabras:
        if p == "<br>":
            h.append("<br>"); continue
        h.append(f'<span class="w w{i}">{"<b>" + p + "</b>" if k else p}</span>'); i += 1
    h = " ".join(h)
    st = "z-index:20" + (f";top:{top}px" if top else "")
    return f'<div class="sub" id="{id_}" style="{st}" data-layout-allow-overlap data-layout-allow-safe-zone>{h}</div>'


def sub_js(sel, tiempos, b):
    """Las palabras suben con desenfoque una a una, en el instante en que se dicen; el bloque sale antes del siguiente."""
    js = [f'tl.set("{sel}", {{ opacity: 1, y: 0, filter: "blur(0px)" }}, {tiempos[0]});']
    for i, t in enumerate(tiempos):
        js.append(f'tl.fromTo("{sel} .w{i}", {{ opacity: 0, y: 28, scale: 0.9, filter: "blur(6px)" }}, '
                  f'{{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.2, ease: "back.out(1.8)", immediateRender: false }}, {t});')
    js.append(f'tl.to("{sel}", {{ opacity: 0, y: -12, filter: "blur(6px)", duration: 0.1, ease: "power2.in" }}, {round(b - 0.1, 3)});')
    return "\n      ".join(js)


def chip(id_, text, x, y):
    return f'<div class="chip" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap data-layout-allow-safe-zone>{letras(text)}</div>'


def med(id_, cifra, color, x, y):
    return (f'<div class="med" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap data-layout-allow-safe-zone data-layout-allow-occlusion>'
            f'<div class="dis" style="background:radial-gradient(circle at 35% 28%, rgba(255,255,255,.35), rgba(255,255,255,0) 45%), {color}"><span>{cifra}</span></div>'
            f'<svg viewBox="0 0 300 300"><circle class="orb" cx="150" cy="150" r="146"/></svg></div>')


def rayos(id_, cx, cy, r0=175, r1=270):
    s = 2 * r1 + 40
    ls = "".join(f'<line x1="{s / 2 + r0 * math.cos(math.radians(22.5 + 45 * k)):.1f}" y1="{s / 2 + r0 * math.sin(math.radians(22.5 + 45 * k)):.1f}" '
                 f'x2="{s / 2 + r1 * math.cos(math.radians(22.5 + 45 * k)):.1f}" y2="{s / 2 + r1 * math.sin(math.radians(22.5 + 45 * k)):.1f}" stroke="{c}"/>'
                 for k, c in enumerate(LOGO8))
    return (f'<svg class="rayos" id="{id_}" viewBox="0 0 {s} {s}" style="left:{cx - s / 2:.0f}px;top:{cy - s / 2:.0f}px;width:{s}px;height:{s}px" '
            f'data-layout-allow-overlap data-layout-allow-occlusion>{ls}</svg>')


def tile(id_, icon, cls, x, y):
    return f'<div class="tile {cls}" id="{id_}" style="left:{x}px;top:{y}px" data-layout-allow-overlap><svg viewBox="0 0 100 100">{icon}</svg></div>'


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
I_ACTUAL = ('<path d="M82 42 A33 33 0 0 0 22 34"/><polyline points="18,16 22,34 40,30"/>'
            '<path d="M18 58 A33 33 0 0 0 78 66"/><polyline points="82,84 78,66 60,70"/>')

FL_OUT = lambda n, t: f'tl.to("#s{n}-fl", {{ opacity: 0.75, duration: 0.1, ease: "power2.in" }}, {t});'

# ================================================================ S1 · T1
# «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.»
n, d1 = 1, D[1]
cams1 = '["#s1-cam", "#s1-cam2"]'
c1_html, c1_js = confeti("s1-k", 540, 280, n=18, dist=(300, 560))
T = {k: w(1, k) for k in ("yo", "miguel", "ugarte", "el", "zorro", "de", "física", "te", "doy", "tres", "ventajas", "para", "matricularte", "en", "high", "academy")}
comp("s1", d1, """
    #s1-logo { position: absolute; left: 260px; top: 0px; width: 560px; height: 555px; object-fit: contain; opacity: 0; z-index: 2;
      filter: drop-shadow(0 14px 30px rgba(0,0,0,.18)); }""", f"""
    <div class="wh" id="s1-w">
    <div class="hh" id="s1-hh">
      <div class="cam" id="s1-cam">{vid("s1-v", "assets/video/m01_T1V3.mp4", 0, d1)}</div>
      {tras("s1-zorro", "ZORRO", 170, 280, MARRON)}
      <div class="tras" id="s1-vent" style="left:345px;width:auto;text-align:left;top:152px;font-size:134px;color:{AZUL};z-index:2" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone>{letras("VENTAJAS")}</div>
      <img id="s1-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-occlusion>
      {c1_html}
      <div class="cam" id="s1-cam2" style="z-index:5">{vid("s1-sil", "assets/video/m01_T1V3_silueta.webm", 0, d1, "data-layout-allow-occlusion")}</div>
    </div>
    {rayos("s1-ray", 180, 210)}
    {med("s1-m3", "3", MORADO, 30, 60)}
    {tile("s1-t1", I_ATOMO, "azul", 840, 985)}
    {tile("s1-t2", I_MATRICULA, "verde", 845, 760)}
    <div class="velo" id="s1-velo"></div>
    {sub("s1-a", [("Yo,", 0), ("Miguel", 1), ("Ugarte", 1)])}
    {chip("s1-el", "el", 70, 120)}
    {sub("s1-c", [("de", 0), ("física", 1)])}
    {sub("s1-d", [("te", 0), ("doy", 0)])}
    {sub("s1-e", [("para", 0), ("matricularte", 1)])}
    {sub("s1-f", [("en", 0), ("High", 1), ("Academy", 1)])}
    </div>
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo({cams1}, {{ scale: 1.06 }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.to({cams1}, {{ scale: 1.04, duration: 2.4, ease: "none" }}, 0.5);
      VELO(tl, "#s1-velo", 0.1, {d1});
      {sub_js("#s1-a", [0.1, T["miguel"], T["ugarte"]], T["zorro"])}
      CHIP(tl, "#s1-el", {T["el"]}, {T["te"]});
      TRAS(tl, "#s1-zorro", {T["zorro"]}, {T["te"]});
      {sub_js("#s1-c", [T["de"], T["física"]], T["te"])}
      TILE(tl, "#s1-t1", {T["física"] + 0.05}); TOUT(tl, "#s1-t1", {T["te"] - 0.1});
      tl.fromTo("#s1-t1 ellipse", {{ rotation: 0, svgOrigin: "50 50" }}, {{ rotation: 90, svgOrigin: "50 50", duration: 0.8, ease: "none", immediateRender: false }}, {T["física"] + 0.55});
      {sub_js("#s1-d", [T["te"], T["doy"]], T["para"])}
      MED(tl, "#s1-m3", "#s1-ray", {T["tres"]}, {T["matricularte"] + 0.3});
      TRAS(tl, "#s1-vent", {T["ventajas"]}, {T["matricularte"] + 0.3}, 0.02);
      PUNCH(tl, {cams1}, "540px 560px", {T["ventajas"] + 0.02}, 1.04, 1.2, 0.42);
      {sub_js("#s1-e", [T["para"], T["matricularte"]], T["en"])}
      TILE(tl, "#s1-t2", {T["matricularte"] + 0.05}, 12); TOUT(tl, "#s1-t2", {T["en"] - 0.05});
      {sub_js("#s1-f", [T["en"], T["high"], T["academy"]], d1)}
      tl.fromTo("#s1-logo", {{ opacity: 0, scale: 0.3, rotation: -120 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, {T["high"]});
      tl.to("#s1-logo", {{ rotation: 10, duration: 0.6, ease: "none" }}, {T["high"] + 0.5});
      {confeti_js(c1_js, T["high"] + 0.12)}
      tl.to({cams1}, {{ scale: 1.12, transformOrigin: "540px 600px", duration: 0.45, ease: "power2.in" }}, {round(d1 - 0.45, 3)});
      {FL_OUT(1, round(d1 - 0.1, 3))}
      {mano("s1", 0.3, d1 - 0.12)}""")
fx(1, T["zorro"], "golpe", 0); fx(1, T["física"] + 0.1, "campana", -4)
fx(1, T["tres"], "golpe", -1); fx(1, T["ventajas"] + 0.02, "punch", 0); fx(1, T["tres"] + 0.05, "marimba_2", -6)
fx(1, T["matricularte"] + 0.1, "marimba_1", -4)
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
comp("s3", d3, "", f"""
    <div class="wh" id="s3-w">
    <div class="hh" id="s3-hh">
      <div class="cam" id="s3-cam">{vid("s3-v", "assets/video/m03_T2V3_1.mp4", 0, d3)}</div>
      {tras("s3-top", "TOP", 150, 300, MORADO_VINO)}
    </div>
    {chip("s3-ch", "número", 150, 260)}
    {rayos("s3-ray", 760, 300)}
    {med("s3-m1", "1", AZUL, 610, 150)}
    {tile("s3-t1", I_BIRRETE, "azul", 850, 1300)}
    {tile("s3-t2", I_NIVEL, "verde", 850, 1300)}
    <div class="velo" id="s3-velo"></div>
    {sub("s3-a", [("Profesores", 1)])}
    {sub("s3-b", [("con", 0), ("alto", 1), ("nivel", 1), ("<br>", None), ("académico", 1)])}
    </div>
    {rayas("s3-ra", True)}""", f"""
      // franjas que se abren
      tl.set("#s3-ra b", {{ transformOrigin: "100% 50%" }}, 0);
      tl.fromTo("#s3-ra b", {{ scaleX: 1 }}, {{ scaleX: 0, duration: 0.3, ease: "power2.out", stagger: 0.02, immediateRender: false }}, 0.02);
      tl.fromTo({cams3}, {{ scale: 1.1 }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      CHIP(tl, "#s3-ch", {U["número"]}, {U["profesores"] + 0.45});
      MED(tl, "#s3-m1", "#s3-ray", {U["1"]}, {U["profesores"] + 0.5});
      VELO(tl, "#s3-velo", {U["profesores"]}, {d3});
      {sub_js("#s3-a", [U["profesores"]], U["con"])}
      TILE(tl, "#s3-t1", {U["profesores"] + 0.25}); TOUT(tl, "#s3-t1", {U["alto"] - 0.12});
      TRAS(tl, "#s3-top", {U["top"]}, {d3 - 0.2}, 0.05);
      PUNCH(tl, {cams3}, "540px 700px", {U["top"]}, 1.0, 1.14, 0.4);
      {sub_js("#s3-b", [U["con"], U["alto"], U["nivel"], U["académico"]], d3)}
      TILE(tl, "#s3-t2", {U["alto"]}, 12); TOUT(tl, "#s3-t2", {d3 - 0.35});
      tl.fromTo("#s3-t2 path", {{ scaleY: 0, svgOrigin: "50 88" }}, {{ scaleY: 1, svgOrigin: "50 88", duration: 0.45, ease: "back.out(1.6)", stagger: 0.06, immediateRender: false }}, {U["alto"] + 0.1});
      // barrido rápido con desenfoque hacia la ventaja 2
      tl.to("#s3-w", {{ x: -110, scale: 1.2, filter: "blur(22px)", duration: 0.15, ease: "power3.in" }}, {round(d3 - 0.15, 3)});
      {mano("s3", 0.3, d3 - 0.12)}""")
fx(3, U["número"], "marimba_2", -5); fx(3, U["1"], "golpe", -1)
fx(3, 1.12, "aire", -6)                                        # la cámara de la toma se abre (zoom out real)
fx(3, U["profesores"] + 0.35, "campana", -5)
fx(3, U["top"], "punch", 0)
fx(3, U["alto"] + 0.1, "marimba_1", -5)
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


def marco(id_, k0):
    esq = "".join(f'<i class="e {p}" id="{id_}-{p}"></i>' for p in ESQ)
    return f'<div class="marco" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion>{esq}</div>'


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
ENT = 0.22   # entrada del marco: las esquinas llegan desde fuera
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
        {marco("s4-ml", kl[0][1])}
        {marco("s4-mr", kr[0][1])}
        <div id="s4-act" style="left:{caja("der", V["actualizados"])[2] - 100}px;top:{caja("der", V["actualizados"])[1] - 80}px" data-layout-allow-overlap data-layout-allow-occlusion><svg viewBox="0 0 100 100">{I_ACTUAL}</svg></div>
      </div>
    </div>
    {chip("s4-ch", "número", 150, 260)}
    {rayos("s4-ray", 760, 300)}
    {med("s4-m2", "2", MARRON, 610, 150)}
    <div class="velo" id="s4-velo"></div>
    {sub("s4-a", [("fichas", 1), ("y", 0), ("boletines", 1), ("<br>", None), ("actualizados", 1)])}
    </div>
    <svg class="iris" id="s4-iris" viewBox="0 0 1080 1920" data-layout-allow-overlap data-layout-allow-occlusion>
      <g id="s4-ia"><polygon points="{estrella8(540, 760, 150, 92)}" fill="{AMARILLO}"/></g>
      <g id="s4-ib"><polygon points="{estrella8(540, 760, 150, 92)}" fill="#fff"/></g>
    </svg>""", f"""
      // barrido rápido de entrada (viene de la ventaja 1)
      tl.fromTo("#s4-w", {{ x: 110, scale: 1.2, filter: "blur(22px)" }}, {{ x: 0, scale: 1, filter: "blur(0px)", duration: 0.26, ease: "expo.out", immediateRender: false }}, 0);
      CHIP(tl, "#s4-ch", {V["número"]}, {fin_marcos});
      MED(tl, "#s4-m2", "#s4-ray", {V["2"]}, {fin_marcos});
      VELO(tl, "#s4-velo", {V["fichas"]}, {d4});
      {sub_js("#s4-a", [V["fichas"], V["y"], V["boletines"], V["actualizados"]], d4)}
      {marco_js("s4-ml", kl, aL, fin_marcos)}
      {marco_js("s4-mr", kr, aR, fin_marcos)}
      tl.fromTo("#s4-act", {{ opacity: 0, scale: 2.2, rotation: -90 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, {V["actualizados"]});
      tl.fromTo("#s4-act svg", {{ rotation: 0 }}, {{ rotation: 360, duration: 0.6, ease: "power2.inOut", immediateRender: false }}, {V["actualizados"] + 0.2});
      tl.to("#s4-act", {{ opacity: 0, scale: 0.6, duration: 0.15, ease: "power2.in" }}, {fin_marcos});
      PUNCH(tl, ["#s4-cam", "#s4-trk"], "540px 640px", {V["actualizados"]}, 1.0, 1.1, 0.5);
      // iris con la estrella de 8 puntas de la marca: amarilla y luego blanca, hacia el cierre
      tl.set(["#s4-ia", "#s4-ib"], {{ scale: 0, svgOrigin: "540 760" }}, 0);
      tl.fromTo("#s4-ia", {{ scale: 0, rotation: 0, svgOrigin: "540 760" }}, {{ scale: 16, rotation: 60, svgOrigin: "540 760", duration: 0.3, ease: "power2.in", immediateRender: false }}, {round(d4 - 0.32, 3)});
      tl.fromTo("#s4-ib", {{ scale: 0, rotation: 0, svgOrigin: "540 760" }}, {{ scale: 16, rotation: 75, svgOrigin: "540 760", duration: 0.26, ease: "power2.in", immediateRender: false }}, {round(d4 - 0.26, 3)});
      {mano("s4", 0.3, d4 - 0.12)}""")
fx(4, V["número"], "marimba_2", -5); fx(4, V["2"], "golpe", -1)
fx(4, aL, "marimba_1", -6); fx(4, aR, "marimba_2", -6)
fx(4, V["actualizados"], "punch", -1); fx(4, V["actualizados"] + 0.2, "campana", -5)
fx(0, FIN_VOZ - 0.95, "subida", -8); fx(0, FIN_VOZ - 0.32, "barrido_b", -2)

# ================================================================ S5 · cierre del cliente (8 s, acercamiento y logo animado; = vídeo 2 v014+)
LX, LY, LW, LH = 406, 405, 270, 269   # logo dentro de la imagen de cierre, a 1080×1920
comp("s5", CIERRE, f"""
    #s5-zoom {{ position: absolute; inset: 0; transform-origin: 540px 900px; }}
    #s5-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; filter: blur(18px); }}
    /* parche de papel (zona vacía a la izquierda del logo) que tapa el logo impreso */
    #s5-parche {{ position: absolute; left: {LX - 60}px; top: {LY - 60}px; width: {LW + 120}px; height: {LH + 120}px;
      background: url("assets/img/cierre-high-academy.png") no-repeat; background-size: 1080px 1920px;
      background-position: {-(LX - 60) + 400}px {-(LY - 60)}px;
      -webkit-mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); }}
    #s5-velo {{ position: absolute; inset: 0; background: #fff; opacity: .84; z-index: 3; }}
    #s5-logo {{ position: absolute; left: {LX}px; top: {LY}px; width: {LW}px; height: {LH}px; object-fit: contain; z-index: 4;
      filter: drop-shadow(0 10px 24px rgba(0,0,0,.18)); }}
    .brillo5 {{ position: absolute; top: -400px; left: -700px; width: 380px; height: 2800px; z-index: 5; pointer-events: none; opacity: .55;
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9), rgba(255,255,255,0)); transform: rotate(18deg); mix-blend-mode: soft-light; }}""", f"""
    <div id="s5-zoom">
      <img id="s5-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
      <div id="s5-parche" data-layout-ignore></div>
      <div id="s5-velo" data-layout-ignore></div>
      <img id="s5-logo" src="assets/img/logo-high-academy_transparente.png" alt="" data-layout-allow-overlap>
      <div class="brillo5" id="s5-b1" data-layout-ignore data-layout-allow-overflow></div>
      <div class="brillo5" id="s5-b2" data-layout-ignore data-layout-allow-overflow></div>
    </div>
    <div class="flash" id="s5-fl"></div>""", f"""
      tl.fromTo("#s5-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s5-img", {{ filter: "blur(18px)" }}, {{ filter: "blur(0px)", duration: 0.55, ease: "power2.out", immediateRender: false }}, 0.85);
      tl.fromTo("#s5-velo", {{ opacity: 0.84 }}, {{ opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, 0.85);
      tl.fromTo("#s5-logo", {{ x: {540 - LX - LW // 2}, y: {960 - LY - LH // 2}, scale: 0.2, rotation: -260, opacity: 0 }},
                {{ scale: 2.3, rotation: 0, opacity: 1, duration: 0.7, ease: "back.out(1.6)", immediateRender: false }}, 0.05);
      tl.to("#s5-logo", {{ scale: 2.45, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.62);
      tl.to("#s5-logo", {{ x: 0, y: 0, scale: 1, rotation: 360, duration: 0.55, ease: "power3.inOut" }}, 0.9);
      tl.to("#s5-logo", {{ scale: 1.14, duration: 0.1, ease: "power2.out" }}, 1.45);
      tl.to("#s5-logo", {{ scale: 1, duration: 0.45, ease: "elastic.out(1, 0.45)" }}, 1.55);
      tl.to("#s5-logo", {{ rotation: 368, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.0);
      tl.to("#s5-logo", {{ scale: 1.05, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.3);
      tl.fromTo("#s5-zoom", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {CIERRE}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s5-b1", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 1.6);
      tl.fromTo("#s5-b2", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 4.6);""")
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
      <div id="s5" data-composition-id="s5" data-composition-src="compositions/s5.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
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
