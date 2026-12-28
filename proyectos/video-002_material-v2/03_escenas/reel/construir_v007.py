"""Genera las composiciones HyperFrames del vídeo 2 (material V2), versión v007.

v007 (28-12-2026), sobre la v005 aprobada: imagen de cierre oficial con los dos números y 2 s más; audio mezcla_v007 (voz más alta, música y efectos más bajos). Nada más cambia.
v005 (18-12-2026): sin las estrellas decorativas de S2 y S4; portátil y nodos más grandes.
v004 (pedido del usuario, 18-12-2026): 0:01 «agente» ya no se monta sobre la cara (va arriba, sobre la cabeza);
0:16 portátil en escritorio con el panel CRM «Habby» de Habita en pantalla; 0:19–0:22 chat con mensaje de un cliente y
respuesta de Habita; 0:27 las 3 imágenes que indicó el usuario (dron, fotógrafo con cámara 360, lotes en 3D); 0:36 solo el
isotipo de Habita, simétrico, a la altura del ombligo; audio mezcla_v003 (efectos y música más bajos, voz más alta).
v003 (S2: toma real en tarjeta, sin recorte).

Mismo método que el vídeo 3: EDL por transcripción palabra a palabra (../../edl.json, 01_transcripcion/palabras_montaje.json),
siluetas con rembg para los titulares que van detrás de la persona, música del usuario y efectos de su carpeta «SFX 1».

Estilo (el usuario pidió las referencias 6 y 2 de Pinterest):
- Referencia 6 (tomas en exteriores): titulares gigantes con halo de luz detrás de la persona, iconos de línea que se dibujan,
  burbujas tipo mensaje, palabra clave en verde Habita.
- Referencia 2 (tramos sin imagen útil y el ecosistema): fondo blanco limpio con la persona recortada, una línea pequeña que se
  escribe letra a letra, una palabra grande que entra con desenfoque y se monta con la persona, y corte a negro con un
  resplandor de color en la esquina (aquí verde Habita) para la frase de remate.
- Tipografía: la del vídeo 3 (Poppins, pesos mezclados, minúsculas) con el verde de Habita como único acento.
Datos: solo lo que dice el guion. Imágenes de apoyo: material oficial de habita.pe (assets/img/FUENTES.txt).
"""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

GREEN = "#23A74F"  # verde Habita (logo oficial)
INK = "#10241a"     # tinta sobre blanco

FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w}-normal.woff2") format("woff2"); font-weight: {w}; font-style: normal; font-display: block; }}'
    for w in (300, 400, 600, 800, 900))

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #0c1510; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .t { position: absolute; left: 120px; width: 840px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 800;
      text-transform: lowercase; color: #fff; line-height: .92; letter-spacing: -0.035em; white-space: nowrap;
      text-shadow: 0 6px 30px rgba(0,0,0,.35), 0 2px 6px rgba(0,0,0,.25); opacity: 0; }
    .l { position: absolute; left: 120px; width: 840px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 300; color: #fff;
      text-transform: lowercase; line-height: 1; letter-spacing: -0.01em; white-space: nowrap;
      text-shadow: 0 0 28px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.6), 0 1px 3px rgba(0,0,0,.5); opacity: 0; }
    .g { color: transparent; background: linear-gradient(180deg, #8ff5b4 0%, #3fd277 42%, #1f9a49 100%); -webkit-background-clip: text;
      background-clip: text; -webkit-text-fill-color: transparent; text-shadow: none;
      filter: drop-shadow(0 0 22px rgba(63,210,119,.55)) drop-shadow(0 8px 18px rgba(0,0,0,.35)); }
    .glow { position: absolute; width: 900px; height: 420px; left: 90px; border-radius: 50%; opacity: 0; pointer-events: none;
      background: radial-gradient(closest-side, rgba(255,255,255,.55), rgba(143,245,180,.28) 45%, rgba(63,210,119,0) 100%); filter: blur(10px); }
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0;
      background: radial-gradient(70% 55% at 50% 42%, rgba(255,255,255,.95), rgba(190,255,215,.45) 45%, rgba(35,167,79,0) 80%); }
    .wipe { position: absolute; inset: 0; z-index: 31; pointer-events: none; opacity: 0; background: #fbfbf8; }
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 14px rgba(0,0,0,.45)); }
    .ico path, .ico circle, .ico rect, .ico line, .ico polyline { fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
    .ico .acc { stroke: #3fd277; }
    /* Referencia 2: papel blanco con forma negra en la esquina, tinta oscura y verde liso */
    .papel { position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 30%, #ffffff 0%, #f6f7f3 60%, #e9ece6 100%); }
    .estrella { position: absolute; width: 760px; height: 760px; opacity: 0; }
    .estrella path { fill: #0d1a12; }
    .tinta { color: """ + INK + """; text-shadow: none; }
    .verde { color: """ + GREEN + """; text-shadow: none; }
    .papel-ico { filter: none; }
    .papel-ico path, .papel-ico circle, .papel-ico rect, .papel-ico line, .papel-ico polyline { stroke: """ + INK + """; }
    .papel-ico .acc { stroke: """ + GREEN + """; }
    .linea { position: absolute; left: 120px; width: 840px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 400;
      font-size: 44px; letter-spacing: -0.01em; white-space: nowrap; color: """ + INK + """; }
    .linea .ch { opacity: 0; }
    .linea.blanca { color: #fff; }
    /* Negro con resplandor verde en las esquinas (corte de la referencia 2) */
    .negro { position: absolute; inset: 0; background:
      radial-gradient(55% 32% at 100% 0%, rgba(35,167,79,.55), rgba(35,167,79,0) 70%),
      radial-gradient(55% 32% at 0% 100%, rgba(35,167,79,.45), rgba(35,167,79,0) 70%), #060907; }
    .card { position: absolute; border-radius: 30px; overflow: hidden; opacity: 0;
      box-shadow: 0 30px 80px rgba(0,0,0,.35), 0 0 0 2px rgba(255,255,255,.5); }
    .card img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }"""

JS_HELPERS = """
      const IN = (tl, sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, scale: 1.35, y: 24, filter: "blur(14px)" },
        { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.42, ease: "back.out(1.6)", immediateRender: false, ...extra }, t);
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.92, filter: "blur(10px)", duration: 0.2, ease: "power3.in" }, t);
      const LT = (tl, sel, t) => tl.fromTo(sel, { opacity: 0, y: 16, scaleX: 1.14 },
        { opacity: 1, y: 0, scaleX: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, t);
      const GLOW = (tl, sel, t, d = 1.2) => { tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "expo.out", immediateRender: false }, t);
        tl.to(sel, { opacity: 0, duration: 0.3 }, t + d); };
      const DRAW = (tl, sel, t, d = 0.55) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 1200, strokeDashoffset: 1200 }, { strokeDashoffset: 0, duration: d, ease: "power2.inOut", stagger: 0.08, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.85, rotate: -8 }, { scale: 1, rotate: 0, duration: 0.5, ease: "back.out(1.7)", immediateRender: false }, t); };
      const ENTER = (tl, cams, flash, o = "540px 700px", s0 = 1.0) => {
        tl.fromTo(cams, { scale: s0 + 0.14, filter: "blur(16px)", transformOrigin: o }, { scale: s0, filter: "blur(0px)", duration: 0.34, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.85 }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0); };
      // Línea que se escribe letra a letra (referencia 2): las letras aparecen repartidas entre a y b
      const TYPE = (tl, sel, a, b) => { tl.set(sel, { opacity: 1 }, a); const cs = document.querySelectorAll(sel + " .ch");
        cs.forEach((c, i) => tl.set(c, { opacity: 1 }, +(a + (b - a) * i / cs.length).toFixed(3))); };
      // Forma negra de la esquina: entra girando y respira despacio
      const STAR = (tl, sel, t, d) => { tl.fromTo(sel, { opacity: 0, scale: 0.6, rotate: -40 }, { opacity: 1, scale: 1, rotate: 0, duration: 0.6, ease: "expo.out", immediateRender: false }, t);
        tl.to(sel, { rotate: 12, duration: d, ease: "none" }, t + 0.6); };"""


def comp(cid, dur, css, body, js):
    html = f"""<template>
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
"""
    (C / f"{cid}.html").write_text(html)


def vid(id_, src, start, dur, extra=""):
    return (f'<video id="{id_}" class="clip" data-start="{start}" data-duration="{dur}" src="{src}" '
            f'data-hf-media-start-basis="local" muted playsinline {extra}></video>')


def typed(id_, text, top, extra_cls="", size=44):
    chars = "".join(f'<span class="ch">{c if c != " " else "&nbsp;"}</span>' for c in text)
    return f'<div class="linea {extra_cls}" id="{id_}" style="top:{top}px;font-size:{size}px" data-layout-allow-overlap>{chars}</div>'


STAR_SVG = """<svg class="estrella" id="{id}" viewBox="0 0 200 200" style="{st}"><path d="M100 0 C108 70 130 92 200 100 C130 108 108 130 100 200 C92 130 70 108 0 100 C70 92 92 70 100 0 Z"/></svg>"""

# Iconos de línea (viewBox 0 0 200 200); las piezas con clase dr se dibujan
def ico(id_, paths, st, cls="ico"):
    return f'<svg class="{cls}" id="{id_}" viewBox="0 0 200 200" style="{st}">{paths}</svg>'

P_FLECHA = '<path class="dr" d="M40 160 L160 40"/><path class="dr acc" d="M88 40 L160 40 L160 112"/>'
P_TASA = ('<path class="dr" d="M24 96 L100 30 L176 96"/><path class="dr" d="M44 80 L44 172 L156 172 L156 80"/>'
          '<path class="dr acc" d="M72 128 L94 150 L132 106"/>')
P_GRAFICO = ('<path class="dr" d="M30 30 L30 170 L176 170"/><polyline class="dr acc" points="48,140 88,100 118,122 168,58"/>'
             '<path class="dr acc" d="M138 58 L168 58 L168 88"/>')
P_CHIP = ('<rect class="dr" x="56" y="56" width="88" height="88" rx="14"/><path class="dr acc" d="M100 78 L106 94 L122 100 L106 106 L100 122 L94 106 L78 100 L94 94 Z"/>'
          '<path class="dr" d="M80 56 L80 30 M120 56 L120 30 M80 144 L80 170 M120 144 L120 170 M56 80 L30 80 M56 120 L30 120 M144 80 L170 80 M144 120 L170 120"/>')
P_NODOS = ('<circle class="dr" cx="40" cy="100" r="22"/><circle class="dr acc" cx="100" cy="100" r="22"/><circle class="dr" cx="160" cy="100" r="22"/>'
           '<path class="dr acc" d="M62 100 L78 100 M122 100 L138 100"/>')
P_RELOJ = '<circle class="dr" cx="100" cy="100" r="76"/><path class="dr acc" d="M100 56 L100 100 L134 120"/>'
P_LIBRO = ('<path class="dr" d="M100 52 C80 40 50 38 26 44 L26 158 C50 152 80 154 100 166 C120 154 150 152 174 158 L174 44 C150 38 120 40 100 52 Z"/>'
           '<path class="dr acc" d="M100 52 L100 166"/>')
P_ESCUDO = ('<path class="dr" d="M100 24 L164 48 L164 100 C164 140 136 166 100 178 C64 166 36 140 36 100 L36 48 Z"/>'
            '<path class="dr acc" d="M72 102 L94 124 L130 82"/>')
P_EQUIPO = ('<circle class="dr" cx="72" cy="72" r="26"/><circle class="dr acc" cx="134" cy="78" r="22"/>'
            '<path class="dr" d="M24 168 C24 128 46 110 72 110 C98 110 120 128 120 168"/><path class="dr acc" d="M112 120 C120 114 128 112 134 112 C156 112 176 128 176 162"/>')

E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}
CIERRE = 5.5
V = lambda n: f"assets/video/seg{n:02d}_T{n}.mp4"
SIL = lambda n: f"assets/video/seg{n:02d}_T{n}_silueta.webm"

# ---------------------------------------------------------------- S1 · gancho (T1)
# Voz (local): ¿Eres[0.00] agente[0.39] inmobiliario[0.79] y quieres[1.65] llevar[2.13] tu carrera[2.52] al[3.02] siguiente[3.15] nivel?[3.51]
comp("s1", D[1], """
    #s1-cam, #s1-cam2 { transform-origin: 540px 450px; }
    #s1-eres { top: 130px; font-size: 60px; font-weight: 600; }
    #s1-glow { top: 90px; }
    #s1-agente { top: 190px; font-size: 150px; }
    #s1-inmo { top: 860px; font-size: 118px; z-index: 8; }
    #s1-llevar { top: 1090px; font-size: 64px; z-index: 8; }
    #s1-carrera { top: 1160px; font-size: 170px; z-index: 8; }
    #s1-al { top: 1090px; font-size: 64px; z-index: 8; }
    #s1-nivel { top: 1160px; font-size: 180px; z-index: 8; }
    #s1-flecha { left: 800px; top: 1000px; width: 150px; height: 150px; z-index: 8; }""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), 0, D[1], 'data-track-index="0"')}</div>
    <div class="layer" id="s1-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s1-glow"></div>
      <div class="t" id="s1-agente">agente</div>
    </div>
    <div class="cam" id="s1-cam2">{vid("s1-cut", SIL(1), 0.30, 1.30, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="l" id="s1-eres" data-layout-allow-overlap>¿eres</div>
    <div class="t g" id="s1-inmo" data-layout-allow-overlap>inmobiliario</div>
    <div class="l" id="s1-llevar" data-layout-allow-overlap>quieres llevar tu</div>
    <div class="t" id="s1-carrera" data-layout-allow-overlap>carrera</div>
    <div class="l" id="s1-al" data-layout-allow-overlap>al siguiente</div>
    <div class="t g" id="s1-nivel" data-layout-allow-overlap>nivel?</div>
    {ico("s1-flecha", P_FLECHA, "")}
    <div class="wipe" id="s1-wipe"></div>""", f"""
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.22, y: 90 }}, {{ scale: 1.3, y: 90, duration: 2.5, ease: "none" }}, 0);
      LT(tl, "#s1-eres", 0.0);
      GLOW(tl, "#s1-glow", 0.39, 1.1);
      IN(tl, "#s1-agente", 0.39);
      IN(tl, "#s1-inmo", 0.79);
      OUT(tl, ["#s1-eres", "#s1-agente", "#s1-inmo"], 1.50);
      // «carrera»: golpe de zoom
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.42, y: 170, duration: 0.28, ease: "expo.out" }}, 2.50);
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.46, y: 175, duration: 1.4, ease: "none" }}, 2.78);
      LT(tl, "#s1-llevar", 2.13);
      IN(tl, "#s1-carrera", 2.52);
      OUT(tl, ["#s1-llevar", "#s1-carrera"], 2.96);
      LT(tl, "#s1-al", 3.02);
      IN(tl, "#s1-nivel", 3.51);
      DRAW(tl, "#s1-flecha", 3.45, 0.5);
      // salida: el blanco del papel lo cubre todo (entrada a la referencia 2)
      tl.fromTo("#s1-wipe", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.22, ease: "power2.in" }}, {round(D[1] - 0.22, 3)});""")

# ---------------------------------------------------------------- S2 · Habita.pe y el ecosistema (T2 recortado sobre papel)
# Voz (local): En[0.22] Habita.pe[0.31] ponemos[0.89] a tu disposición[1.87] todo[2.75] un ecosistema[3.16] tecnológico[3.56]
#              para[4.36] potenciar[4.66] tu trabajo[5.61]
comp("s2", D[2], """
    #root { background: #f6f7f3; }
    /* v003: la toma real dentro de una tarjeta redondeada (sin recorte: la persona y el fondo quedan intactos) */
    #s2-per { position: absolute; left: 110px; top: 760px; width: 860px; height: 1060px; border-radius: 34px; overflow: hidden;
              box-shadow: 0 30px 70px rgba(16,36,26,0.28), 0 0 0 1px rgba(16,36,26,0.08); transform-origin: 430px 530px; opacity: 0; }
    #s2-per #s2-cut { left: -100px; top: -400px; width: 1060px; height: 1884px; object-fit: cover; }
    #s2-logo { position: absolute; left: 250px; top: 380px; width: 580px; height: 188px; object-fit: contain; opacity: 0; }
    #s2-eco { top: 420px; font-size: 138px; }
    #s2-tec { top: 548px; font-size: 138px; }
    #s2-pot { top: 420px; font-size: 166px; }
    #s2-trab { top: 575px; font-size: 118px; }""", f"""
    <div class="papel"></div>
    <div class="layer" id="s2-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="t tinta" id="s2-eco">ecosistema</div>
      <div class="t verde" id="s2-tec">tecnológico</div>
      <div class="t verde" id="s2-pot">potenciar</div>
      <div class="t tinta" id="s2-trab">tu trabajo</div>
    </div>
    <img id="s2-logo" src="assets/img/logo-habita-recorte.png" alt="Habita.pe">
    <div id="s2-per">{vid("s2-cut", f"assets/video/seg02_T2.mp4", 0, D[2], 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {typed("s2-l1", "en habita.pe ponemos a tu disposición", 300)}
    {typed("s2-l2", "todo un ecosistema tecnológico", 300)}
    {typed("s2-l3", "para potenciar tu trabajo", 300)}""", f"""
      // la tarjeta con la toma sube sobre el papel y la cámara se acerca despacio dentro de ella
      tl.fromTo("#s2-per", {{ y: 120, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s2-cut", {{ scale: 1.0 }}, {{ scale: 1.06, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      TYPE(tl, "#s2-l1", 0.22, 2.40);
      tl.fromTo("#s2-logo", {{ opacity: 0, scale: 1.3, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, 0.31);
      OUT(tl, ["#s2-logo", "#s2-l1"], 2.55);
      TYPE(tl, "#s2-l2", 2.75, 4.0);
      IN(tl, "#s2-eco", 3.16);
      IN(tl, "#s2-tec", 3.56);
      OUT(tl, ["#s2-eco", "#s2-tec", "#s2-l2"], 4.20);
      TYPE(tl, "#s2-l3", 4.36, 5.9);
      IN(tl, "#s2-pot", 4.66);
      IN(tl, "#s2-trab", 5.61);
      tl.to(["#s2-per", "#s2-behind", "#s2-l3"], {{ opacity: 0, scale: 1.12, filter: "blur(14px)", duration: 0.25, ease: "power3.in" }}, {round(D[2] - 0.25, 3)});""")

# ---------------------------------------------------------------- S3 · herramientas (T3)
# Voz (local): Con tasaciones[0.13] automáticas[1.06] análisis[2.43] de mercado[3.21] y herramientas[3.60] de inteligencia[4.40] artificial[5.05]
comp("s3", D[3], """
    .s3-row { position: absolute; left: 120px; width: 840px; height: 190px; }
    .s3-row .ico { left: 0; top: 0; width: 170px; height: 170px; }
    .s3-row .t { left: 196px; width: auto; text-align: left; top: 6px; font-size: 118px; }
    .s3-row .l { left: 200px; width: auto; text-align: left; top: 124px; font-size: 56px; font-weight: 400; }
    #s3-r1, #s3-r2 { top: 300px; }
    #s3-r2 .l { top: 0px; } #s3-r2 .t { top: 66px; }
    #s3-glow { top: 340px; }
    #s3-ia-l { top: 300px; font-size: 60px; }
    #s3-int { top: 365px; font-size: 156px; }
    #s3-art { top: 1180px; font-size: 140px; z-index: 8; }
    #s3-chip { left: 465px; top: 1000px; width: 150px; height: 150px; z-index: 8; }""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), 0, D[3], 'data-track-index="0"')}</div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s3-glow"></div>
      <div class="t" id="s3-int">inteligencia</div>
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", SIL(3), 4.30, round(D[3] - 4.30, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="s3-row" id="s3-r1" data-layout-allow-overlap>{ico("s3-tasa", P_TASA, "")}<div class="t">tasaciones</div><div class="l">automáticas</div></div>
    <div class="s3-row" id="s3-r2" data-layout-allow-overlap>{ico("s3-graf", P_GRAFICO, "")}<div class="t g">mercado</div><div class="l">análisis de</div></div>
    <div class="l" id="s3-ia-l" data-layout-allow-overlap>herramientas de</div>
    <div class="t g" id="s3-art" data-layout-allow-overlap>artificial</div>
    {ico("s3-chip", P_CHIP, "")}
    <div class="flash" id="s3-fl"></div>""", """
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", "540px 640px", 1.04);
      tl.to(["#s3-cam", "#s3-cam2"], { scale: 1.1, duration: 4.0, ease: "none" }, 0.34);
      // con tasaciones automáticas: casa con check que se dibuja
      DRAW(tl, "#s3-tasa", 0.13); IN(tl, "#s3-r1 .t", 0.13); LT(tl, "#s3-r1 .l", 1.06);
      OUT(tl, ["#s3-tasa", "#s3-r1 .t", "#s3-r1 .l"], 2.30);
      // análisis de mercado: gráfico de línea (sin cifras)
      DRAW(tl, "#s3-graf", 2.43); LT(tl, "#s3-r2 .l", 2.43); IN(tl, "#s3-r2 .t", 3.21);
      OUT(tl, ["#s3-graf", "#s3-r2 .t", "#s3-r2 .l"], 3.50);
      // herramientas de inteligencia artificial: titular detrás de él, golpe de zoom y chip
      LT(tl, "#s3-ia-l", 3.60);
      tl.to(["#s3-cam", "#s3-cam2"], { scale: 1.2, duration: 0.3, ease: "expo.out", overwrite: "auto" }, 4.36);
      tl.to(["#s3-cam", "#s3-cam2"], { scale: 1.24, duration: 1.1, ease: "none" }, 4.66);
      GLOW(tl, "#s3-glow", 4.40, 1.2); IN(tl, "#s3-int", 4.40);
      IN(tl, "#s3-art", 5.05); DRAW(tl, "#s3-chip", 4.95, 0.5);
      tl.to("#s3-cam", { opacity: 1, duration: 0.01 }, 0);""")

# ---------------------------------------------------------------- S4 · CRM, procesos y chatbots (solo voz T4: papel y negro)
# Voz (local): Un CRM[0.23] para gestionar[0.55] clientes[1.50] automatizar[2.26] procesos[3.12] y chatbots[3.81]
#              que atienden[4.51] las 24[5.28] horas[5.78] por ti[6.34]
comp("s4", D[4], """
    #root { background: #f6f7f3; }
    #s4-crm { top: 380px; font-size: 300px; }
    #s4-cli { top: 690px; font-size: 90px; }
    #s4-lap { left: 70px; top: 880px; width: 940px; height: 626px; }
    #s4-aut { top: 400px; font-size: 150px; }
    #s4-proc { top: 560px; font-size: 150px; }
    #s4-nodos { left: 250px; top: 780px; width: 580px; height: 580px; }
    #s4-black { position: absolute; inset: 0; opacity: 0; }
    .burb { position: absolute; display: flex; align-items: center; gap: 22px; padding: 28px 34px; border-radius: 40px; opacity: 0; }
    .burb i { width: 22px; height: 22px; border-radius: 50%; background: currentColor; display: block; }
    .burb .tx { position: absolute; left: 34px; right: 34px; top: 24px; font-family: "Poppins", sans-serif; font-size: 44px; line-height: 1.2;
      font-weight: 400; opacity: 0; }
    .burb .tx b { font-weight: 600; }
    .burb .dots { display: flex; gap: 22px; }
    #s4-b1 { left: 90px; top: 650px; width: 640px; height: 170px; background: rgba(255,255,255,.14); color: #fff; border-bottom-left-radius: 10px; }
    #s4-b1 .nm { position: absolute; left: 34px; top: -46px; font-family: "Poppins", sans-serif; font-size: 30px; color: rgba(255,255,255,.6); }
    #s4-b2 { left: 250px; top: 870px; width: 740px; height: 170px; padding-left: 120px; background: """ + GREEN + """; color: #fff; border-bottom-right-radius: 10px; box-shadow: 0 0 40px rgba(35,167,79,.5); }
    #s4-b2 .av { position: absolute; left: 26px; top: 26px; width: 72px; height: 72px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; }
    #s4-b2 .tx { left: 120px; }
    #s4-b2 .av img { width: 42px; height: 42px; }
    #s4-24 { top: 1080px; font-size: 300px; }
    #s4-horas { top: 1380px; font-size: 110px; }
    #s4-reloj { left: 440px; top: 640px; width: 200px; height: 200px; }""", f"""
    <div class="papel"></div>
    {typed("s4-l1", "un crm para gestionar clientes", 300)}
    <div class="t tinta" id="s4-crm">crm</div>
    <div class="t verde" id="s4-cli">gestionar clientes</div>
    <div class="card" id="s4-lap"><img src="assets/img/crm-portatil-habita.jpg" alt="Portátil con el panel CRM Habby de Habita.pe"></div>
    {typed("s4-l2", "automatizar procesos", 300)}
    <div class="t tinta" id="s4-aut">automatizar</div>
    <div class="t verde" id="s4-proc">procesos</div>
    {ico("s4-nodos", P_NODOS, "", "ico papel-ico")}
    <div id="s4-black"><div class="negro"></div>
      {typed("s4-l3", "y chatbots que atienden", 300, "blanca", 48)}
      <div class="burb" id="s4-b1"><div class="nm">cliente</div><div class="dots"><i></i><i></i><i></i></div><div class="tx">Hola, ¿el departamento sigue disponible?</div></div>
      <div class="burb" id="s4-b2"><div class="av"><img src="assets/img/iso-habita.svg" alt=""></div><div class="dots"><i></i><i></i><i></i></div><div class="tx"><b>¡Hola!</b> Sí, sigue disponible. ¿Te agendo una visita?</div></div>
      <div class="t g" id="s4-24">00</div>
      <div class="t" id="s4-horas">horas por ti</div>
    </div>
    <div class="flash" id="s4-fl"></div>""", f"""
      tl.fromTo("#root", {{ opacity: 1 }}, {{ opacity: 1, duration: 0.01 }}, 0);
      TYPE(tl, "#s4-l1", 0.13, 1.9);
      IN(tl, "#s4-crm", 0.23);
      IN(tl, "#s4-cli", 0.55);
      tl.fromTo("#s4-lap", {{ opacity: 0, y: 160, rotateX: 22, transformPerspective: 1400 }}, {{ opacity: 1, y: 0, rotateX: 0, duration: 0.6, ease: "expo.out", immediateRender: false }}, 0.55);
      tl.fromTo("#s4-lap img", {{ scale: 1.12 }}, {{ scale: 1.0, duration: 1.8, ease: "none", immediateRender: false }}, 0.55);
      tl.to(["#s4-crm", "#s4-cli", "#s4-l1", "#s4-lap"], {{ opacity: 0, y: -40, filter: "blur(10px)", duration: 0.22, ease: "power3.in" }}, 2.05);
      // automatizar procesos: tres nodos que se conectan
      TYPE(tl, "#s4-l2", 2.26, 3.3);
      IN(tl, "#s4-aut", 2.26);
      IN(tl, "#s4-proc", 3.12);
      DRAW(tl, "#s4-nodos", 2.40, 0.9);
      // corte a negro con resplandor verde (referencia 2): chatbots que atienden las 24 horas
      tl.to(["#s4-aut", "#s4-proc", "#s4-l2", "#s4-nodos"], {{ opacity: 0, duration: 0.05 }}, 3.62);
      tl.set("#s4-black", {{ opacity: 1 }}, 3.67);
      tl.fromTo("#s4-fl", {{ opacity: 0.8 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 3.67);
      TYPE(tl, "#s4-l3", 3.70, 5.1);
      tl.fromTo("#s4-b1", {{ opacity: 0, scale: 0.6, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, 3.81);
      tl.fromTo("#s4-b2", {{ opacity: 0, scale: 0.6, y: 30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(1.8)", immediateRender: false }}, 4.51);
      // primero «escribiendo…» y luego el mensaje: el cliente pregunta y Habita responde
      tl.fromTo("#s4-b1 .dots i", {{ y: 0 }}, {{ y: -10, duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 1, stagger: 0.06, immediateRender: false }}, 3.9);
      tl.to("#s4-b1 .dots", {{ opacity: 0, duration: 0.1 }}, 4.18);
      tl.fromTo("#s4-b1 .tx", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out", immediateRender: false }}, 4.2);
      tl.fromTo("#s4-b2 .dots i", {{ y: 0 }}, {{ y: -10, duration: 0.12, ease: "sine.inOut", yoyo: true, repeat: 1, stagger: 0.06, immediateRender: false }}, 4.6);
      tl.to("#s4-b2 .dots", {{ opacity: 0, duration: 0.1 }}, 4.88);
      tl.fromTo("#s4-b2 .tx", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out", immediateRender: false }}, 4.9);
      tl.to("#s4-l3", {{ opacity: 0, duration: 0.2 }}, 5.15);
      IN(tl, "#s4-24", 5.28);
      const n = {{ v: 0 }}; const el = document.querySelector("#s4-24");
      tl.fromTo(n, {{ v: 0 }}, {{ v: 24, duration: 0.5, ease: "power2.out", immediateRender: false,
        onUpdate: () => {{ el.textContent = String(Math.round(n.v)).padStart(2, "0"); }} }}, 5.28);
      IN(tl, "#s4-horas", 5.78);""")

# ---------------------------------------------------------------- S5 · agencia de marketing (T5)
# Voz (local): Además[0.15] tendrás[0.61] a tu disposición[1.38] total[2.51] una[3.01] agencia de[3.33] marketing[3.76]
#              para promocionar[4.44] tus[5.12] propiedades[5.44]
comp("s5", D[5], """
    #s5-ad { top: 330px; font-size: 64px; }
    #s5-total { top: 392px; font-size: 120px; }
    #s5-glow { top: 340px; }
    #s5-una { top: 300px; font-size: 60px; }
    #s5-mkt { top: 362px; font-size: 150px; }
    #s5-prom { top: 300px; font-size: 60px; z-index: 8; }
    #s5-prop { top: 362px; font-size: 112px; z-index: 8; }
    .s5-f { width: 440px; height: 300px; z-index: 7; }
    #s5-f1 { left: 70px; top: 1020px; } #s5-f2 { left: 320px; top: 1080px; z-index: 8; } #s5-f3 { left: 570px; top: 1020px; }""", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", V(5), 0, D[5], 'data-track-index="0"')}</div>
    <div class="layer" id="s5-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s5-glow"></div>
      <div class="l" id="s5-una">una agencia de</div>
      <div class="t g" id="s5-mkt">marketing</div>
    </div>
    <div class="cam" id="s5-cam2">{vid("s5-cut", SIL(5), 2.90, 1.70, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="l" id="s5-ad" data-layout-allow-overlap>además, a tu disposición</div>
    <div class="t" id="s5-total" data-layout-allow-overlap>total</div>
    <div class="card s5-f" id="s5-f1"><img src="assets/img/m1-dron.jpg" alt="Dron grabando una casa"></div>
    <div class="card s5-f" id="s5-f3"><img src="assets/img/m3-lotes-3d.jpg" alt="Lotes en plano interactivo 3D"></div>
    <div class="card s5-f" id="s5-f2"><img src="assets/img/m2-fotografo.jpg" alt="Fotógrafo con cámara 360 en un departamento"></div>
    <div class="l" id="s5-prom" data-layout-allow-overlap>para promocionar tus</div>
    <div class="t g" id="s5-prop" data-layout-allow-overlap>propiedades</div>
    <div class="flash" id="s5-fl"></div>""", """
      ENTER(tl, ["#s5-cam", "#s5-cam2"], "#s5-fl", "540px 640px", 1.04);
      tl.to(["#s5-cam", "#s5-cam2"], { scale: 1.08, duration: 2.5, ease: "none" }, 0.34);
      LT(tl, "#s5-ad", 0.15);
      IN(tl, "#s5-total", 2.51);
      OUT(tl, ["#s5-ad", "#s5-total"], 2.88);
      // una agencia de marketing: corte a plano más cerrado y titular detrás de él
      tl.fromTo(["#s5-cam", "#s5-cam2"], { scale: 1.26, filter: "blur(12px)", transformOrigin: "540px 560px" },
        { scale: 1.16, filter: "blur(0px)", duration: 0.32, ease: "expo.out", immediateRender: false }, 2.96);
      tl.to(["#s5-cam", "#s5-cam2"], { scale: 1.2, duration: 1.5, ease: "none" }, 3.28);
      tl.fromTo("#s5-fl", { opacity: 0.7 }, { opacity: 0, duration: 0.3, immediateRender: false }, 2.96);
      LT(tl, "#s5-una", 3.01);
      GLOW(tl, "#s5-glow", 3.76, 1.1); IN(tl, "#s5-mkt", 3.76);
      tl.to(["#s5-una", "#s5-mkt"], { opacity: 0, filter: "blur(10px)", duration: 0.2, ease: "power3.in" }, 4.38);
      // promocionar tus propiedades: fotos reales de habita.pe en abanico sobre el pecho (la cara queda libre)
      LT(tl, "#s5-prom", 4.44);
      [["#s5-f1", -10, 4.50], ["#s5-f3", 10, 4.62], ["#s5-f2", 0, 4.74]].forEach(([id, r, t]) =>
        tl.fromTo(id, { opacity: 0, y: 240, rotate: 0, scale: 0.7 }, { opacity: 1, y: 0, rotate: r, scale: 1, duration: 0.55, ease: "expo.out", immediateRender: false }, t));
      IN(tl, "#s5-prop", 5.44);""")

# ---------------------------------------------------------------- S6 · capacitación, respaldo legal, equipo (solo voz T6: negro)
# Voz (local): Con capacitación[0.21] respaldo[1.30] legal[1.80] y un equipo[2.58] que te acompaña[3.16] para seguir[3.76] creciendo[4.23]
comp("s6", D[6], """
    .s6-row { position: absolute; left: 120px; width: 840px; height: 170px; opacity: 0; }
    .s6-row .ico { left: 0; top: 0; width: 150px; height: 150px; }
    .s6-row .tx { position: absolute; left: 190px; top: 18px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 84px;
      letter-spacing: -0.03em; text-transform: lowercase; color: #fff; white-space: nowrap; line-height: 1; }
    .s6-row .sub2 { position: absolute; left: 192px; top: 106px; font-family: "Poppins", sans-serif; font-weight: 300; font-size: 44px;
      color: rgba(255,255,255,.8); white-space: nowrap; text-transform: lowercase; }
    #s6-r1 { top: 520px; } #s6-r2 { top: 760px; } #s6-r3 { top: 1000px; }
    #s6-seg { top: 640px; font-size: 64px; }
    #s6-crec { top: 720px; font-size: 165px; }
    #s6-flecha { left: 465px; top: 990px; width: 150px; height: 150px; }""", f"""
    <div class="negro"></div>
    <div class="s6-row" id="s6-r1">{ico("s6-i1", P_LIBRO, "")}<div class="tx">capacitación</div></div>
    <div class="s6-row" id="s6-r2">{ico("s6-i2", P_ESCUDO, "")}<div class="tx">respaldo legal</div></div>
    <div class="s6-row" id="s6-r3">{ico("s6-i3", P_EQUIPO, "")}<div class="tx">un equipo</div><div class="sub2">que te acompaña</div></div>
    <div class="l" id="s6-seg">para seguir</div>
    <div class="t g" id="s6-crec">creciendo</div>
    {ico("s6-flecha", P_FLECHA, "")}
    <div class="flash" id="s6-fl"></div>""", """
      tl.fromTo("#s6-fl", { opacity: 0.5 }, { opacity: 0, duration: 0.3, immediateRender: false }, 0);
      [["#s6-r1", "#s6-i1", 0.21], ["#s6-r2", "#s6-i2", 1.30], ["#s6-r3", "#s6-i3", 2.58]].forEach(([r, i, t], k, a) => {
        tl.fromTo(r, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.4, ease: "expo.out", immediateRender: false }, t);
        DRAW(tl, i, t, 0.5);
        if (k > 0) tl.to(a[k - 1][0], { opacity: 0.35, duration: 0.25 }, t); });
      tl.fromTo("#s6-r3 .sub2", { opacity: 0 }, { opacity: 1, duration: 0.3, immediateRender: false }, 3.16);
      tl.to(["#s6-r1", "#s6-r2", "#s6-r3"], { opacity: 0, y: -40, filter: "blur(8px)", duration: 0.18, ease: "power3.in", stagger: 0.02 }, 3.54);
      LT(tl, "#s6-seg", 3.76);
      IN(tl, "#s6-crec", 4.23);
      DRAW(tl, "#s6-flecha", 4.15, 0.5);""")

# ---------------------------------------------------------------- S7 · únete (T7)
# Voz (local): Ya sabes[0.47] únete[0.95] al equipo[1.54] de Habita.pe[2.18] completa[3.28] nuestro formulario[4.19]
#              y empieza[4.91] a crecer[5.37] con nosotros[5.96]
comp("s7", D[7], """
    #s7-cam, #s7-cam2 { transform-origin: 540px 480px; }
    #s7-ya { top: 300px; font-size: 64px; }
    #s7-glow { top: 360px; }
    #s7-unete { top: 372px; font-size: 230px; }
    #s7-logo { position: absolute; left: 400px; top: 1290px; width: 280px; height: 280px; border-radius: 50%; background: #fff;
      box-shadow: 0 20px 60px rgba(0,0,0,.35), 0 0 0 6px rgba(35,167,79,.35); opacity: 0; z-index: 8; }
    #s7-logo img { position: absolute; left: 73px; top: 62px; width: 134px; height: 155px; object-fit: contain; }
    #s7-aro { position: absolute; left: 380px; top: 1270px; width: 320px; height: 320px; border-radius: 50%; border: 5px solid """ + GREEN + """;
      opacity: 0; z-index: 7; }
    #s7-form { position: absolute; left: 160px; top: 930px; width: 760px; padding: 30px 36px 34px; border-radius: 34px; opacity: 0; z-index: 9;
      background: rgba(255,255,255,.94); box-shadow: 0 24px 70px rgba(0,0,0,.3); font-family: "Poppins", sans-serif; }
    #s7-form .hd { display: flex; align-items: center; gap: 22px; }
    #s7-form .av { flex: none; width: 84px; height: 84px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 3px """ + GREEN + """;
      display: flex; align-items: center; justify-content: center; }
    #s7-form .av img { width: 54px; height: 54px; }
    #s7-form .u { font-weight: 400; font-size: 34px; color: #5c6b62; text-transform: lowercase; }
    #s7-form .m { font-weight: 800; font-size: 58px; color: #12301f; letter-spacing: -0.02em; line-height: 1.05; text-transform: lowercase; }
    #s7-form .in { height: 54px; border-radius: 14px; background: #eef2ee; margin-top: 22px; }
    #s7-form .bt { width: 120px; height: 64px; border-radius: 32px; background: """ + GREEN + """; margin: 24px 0 0 auto; display: flex;
      align-items: center; justify-content: center; }
    #s7-form .bt svg { width: 36px; height: 36px; }
    #s7-emp { top: 300px; font-size: 64px; }
    #s7-crecer { top: 362px; font-size: 190px; }
    #s7-con { top: 300px; font-size: 64px; }""", f"""
    <div class="cam" id="s7-cam">{vid("s7-v", V(7), 0, D[7], 'data-track-index="0"')}</div>
    <div class="layer" id="s7-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s7-glow"></div>
      <div class="t g" id="s7-unete">únete</div>
    </div>
    <div class="cam" id="s7-cam2">{vid("s7-cut", SIL(7), 0.85, 1.45, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="l" id="s7-ya" data-layout-allow-overlap>ya sabes,</div>
    <div id="s7-aro"></div>
    <div id="s7-logo"><img src="assets/img/iso-habita.svg" alt="Habita.pe"></div>
    <div id="s7-form">
      <div class="hd"><div class="av"><img src="assets/img/iso-habita.svg" alt=""></div>
        <div><div class="u">completa nuestro</div><div class="m">formulario</div></div></div>
      <div class="in"></div><div class="in"></div>
      <div class="bt"><svg viewBox="0 0 40 40"><path d="M8 20 L30 20 M20 10 L30 20 L20 30" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    </div>
    <div class="l" id="s7-emp" data-layout-allow-overlap>y empieza a</div>
    <div class="t g" id="s7-crecer" data-layout-allow-overlap>crecer</div>
    <div class="l" id="s7-con" data-layout-allow-overlap>con nosotros</div>
    <div class="flash" id="s7-fl"></div>
    <div class="wipe" id="s7-wipe"></div>""", f"""
      ENTER(tl, ["#s7-cam", "#s7-cam2"], "#s7-fl", "540px 480px", 1.22);
      tl.set(["#s7-cam", "#s7-cam2"], {{ y: 130 }}, 0);
      tl.to(["#s7-cam", "#s7-cam2"], {{ scale: 1.3, duration: 4.5, ease: "none" }}, 0.34);
      LT(tl, "#s7-ya", 0.01);
      OUT(tl, "#s7-ya", 0.88);
      GLOW(tl, "#s7-glow", 0.95, 1.1); IN(tl, "#s7-unete", 0.95);
      OUT(tl, "#s7-unete", 2.10);
      // «de Habita.pe»: tarjeta con el logo oficial
      // «de Habita.pe»: solo el isotipo, centrado y simétrico, a la altura del ombligo (la cara queda libre)
      tl.fromTo("#s7-logo", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.8)", immediateRender: false }}, 2.18);
      tl.fromTo("#s7-logo img", {{ scale: 0.6, rotate: -20 }}, {{ scale: 1, rotate: 0, duration: 0.5, ease: "back.out(2)", immediateRender: false }}, 2.24);
      tl.fromTo("#s7-aro", {{ opacity: 0.9, scale: 0.8 }}, {{ opacity: 0, scale: 1.4, duration: 0.6, ease: "expo.out", immediateRender: false }}, 2.4);
      tl.to("#s7-logo", {{ opacity: 0, scale: 0.9, filter: "blur(6px)", duration: 0.2, ease: "power3.in" }}, 3.20);
      // «completa nuestro formulario»: tarjeta tipo mensaje (sin datos)
      tl.fromTo("#s7-form", {{ opacity: 0, y: 140, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, 3.28);
      tl.fromTo("#s7-form .m", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 4.19);
      tl.fromTo("#s7-form .in", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.4, ease: "power3.out", stagger: 0.12, immediateRender: false }}, 3.55);
      tl.to("#s7-form", {{ opacity: 0, y: 80, filter: "blur(6px)", duration: 0.25, ease: "power3.in" }}, 4.80);
      LT(tl, "#s7-emp", 4.91);
      tl.to(["#s7-cam", "#s7-cam2"], {{ scale: 1.42, duration: 0.3, ease: "expo.out", overwrite: "auto" }}, 5.35);
      tl.to(["#s7-cam", "#s7-cam2"], {{ scale: 1.46, duration: 1.1, ease: "none" }}, 5.65);
      IN(tl, "#s7-crecer", 5.37);
      tl.to("#s7-emp", {{ opacity: 0, duration: 0.15 }}, 5.90);
      LT(tl, "#s7-con", 5.96);
      tl.fromTo("#s7-wipe", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.22, ease: "power2.in" }}, {round(D[7] - 0.22, 3)});""")

# ---------------------------------------------------------------- S8 · cierre en papel
comp("s8", CIERRE, """
    #root { background: #5cc3b5; }
    #s8-img { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; opacity: 0; }""", """
    <img id="s8-img" data-layout-allow-overflow src="assets/img/cierre-habita-oficial.png" alt="Habita.pe · Vende rápido, compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe">""", f"""
      tl.fromTo("#s8-img", {{ opacity: 0, scale: 1.06, filter: "blur(10px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "power3.out", immediateRender: false }}, 0.0);
      tl.to("#s8-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);""")

# ---------------------------------------------------------------- subtítulos (solo en las tomas con imagen y sin titular con las mismas palabras)
CHUNKS = [  # (texto exacto de la voz, inicio, fin) en tiempo de montaje
    ("y quieres", 1.53, 2.10),
    ("de", 13.22, 13.55),
    ("tendrás", 23.54, 24.10), ("para", 27.02, 27.36), ("tus", 28.05, 28.36),
]
assert all(b - a >= 0.3 for _, a, b in CHUNKS), "subtítulo demasiado corto"
body = "\n".join(f'    <div class="sub" data-t="{a},{b}">{t}</div>' for t, a, b in CHUNKS)
(C / "subtitulos.html").write_text(f"""<template>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .sub {{ position: absolute; left: 120px; width: 660px; top: 1110px; text-align: center; font-family: "Poppins", sans-serif;
      font-weight: 600; font-size: 58px; line-height: 1.12; color: #fff; letter-spacing: -0.015em;
      text-shadow: 0 2px 14px rgba(0,0,0,.6), 0 1px 3px rgba(0,0,0,.45); opacity: 0; }}
  </style>
  <div id="root" data-composition-id="subs" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      document.querySelectorAll(".sub").forEach((g) => {{
        const [a, b] = g.dataset.t.split(",").map(Number);
        tl.fromTo(g, {{ opacity: 0, y: 14, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.18, ease: "back.out(2)", immediateRender: false }}, a);
        tl.to(g, {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, b - 0.1);
      }});
      window.__timelines["subs"] = tl;
    }})();
  </script>
</template>
""")

# ---------------------------------------------------------------- index
FIN_VOZ = round(START[7] + D[7], 4)
TOTAL = round(FIN_VOZ + CIERRE, 4)
AUDIO = "assets/audio/mezcla_v007.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 8))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — Únete al equipo (material V2, v007)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0c1510; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v007.py -->
{scenes}
      <div id="s8" data-composition-id="s8" data-composition-src="compositions/s8.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <div id="subs" data-composition-id="subs" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:10"></div>
      <!-- Voz + música del usuario (atenuada bajo la voz) + efectos de su carpeta «SFX 1» -->
      <audio id="audio" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok", TOTAL)
