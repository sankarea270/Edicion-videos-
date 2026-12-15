"""Genera las composiciones HyperFrames del vídeo 3, versión v002.

Cambios frente a la v001 (construir.py, que se conserva para reproducir la v001):
- Estilo de la referencia 6 de Pinterest (titulares con halo de luz, iconos de línea que se dibujan, burbuja de mensaje,
  cierre con foto de la presentadora) y tipografía de la referencia 1 (Poppins en minúsculas, pesos mezclados),
  con el verde de Habita como único color de acento.
- Tomas T2–T6 con el color que configuró el usuario (00_fuente_1080_color/). T1 sigue con la copia de trabajo (no se subió con color).
- Tomas de apoyo de Mixkit (licencia libre) donde lo pidió el usuario: dron sobre casas (0:04), persona llamando (0:18),
  apretón de manos con llaves (0:21). Se muestran como tarjeta flotante sobre la misma toma desenfocada; no se presentan
  como propiedades ni clientes de Habita.pe.
- Logo de Habita.pe recortado a su contenido para que no se salga de la tarjeta (0:12).
"""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

GREEN = "#23A74F"  # verde Habita (logo oficial)

FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w}-normal.woff2") format("woff2"); font-weight: {w}; font-style: normal; font-display: block; }}'
    for w in (300, 400, 600, 800, 900))

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #0c1510; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    /* Tipografía de la referencia 1: Poppins en minúsculas, titular extra grueso y conector fino */
    .t { position: absolute; left: 120px; width: 840px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 800;
      text-transform: lowercase; color: #fff; line-height: .92; letter-spacing: -0.035em; white-space: nowrap;
      text-shadow: 0 6px 30px rgba(0,0,0,.35), 0 2px 6px rgba(0,0,0,.25); opacity: 0; }
    .l { position: absolute; font-family: "Poppins", sans-serif; font-weight: 300; color: #fff; text-transform: lowercase;
      line-height: 1; letter-spacing: -0.01em; white-space: nowrap; text-shadow: 0 0 28px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.6), 0 1px 3px rgba(0,0,0,.5); opacity: 0; }
    /* Palabra clave: verde Habita en degradado con halo (referencia 6) */
    .g { color: transparent; background: linear-gradient(180deg, #8ff5b4 0%, #3fd277 42%, #1f9a49 100%); -webkit-background-clip: text;
      background-clip: text; -webkit-text-fill-color: transparent; text-shadow: none;
      filter: drop-shadow(0 0 22px rgba(63,210,119,.55)) drop-shadow(0 8px 18px rgba(0,0,0,.35)); }
    .glow { position: absolute; width: 900px; height: 420px; left: 90px; border-radius: 50%; opacity: 0; pointer-events: none;
      background: radial-gradient(closest-side, rgba(255,255,255,.55), rgba(143,245,180,.28) 45%, rgba(63,210,119,0) 100%); filter: blur(10px); }
    /* Destello de transición entre tomas */
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0;
      background: radial-gradient(70% 55% at 50% 42%, rgba(255,255,255,.95), rgba(190,255,215,.45) 45%, rgba(35,167,79,0) 80%); }
    /* Iconos de línea que se dibujan (referencia 6) */
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 14px rgba(0,0,0,.45)); }
    .ico path, .ico circle, .ico rect, .ico line { fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
    .ico .acc { stroke: #3fd277; }
    /* Toma de apoyo: tarjeta flotante sobre la misma toma desenfocada */
    .bk { position: absolute; inset: 0; opacity: 0; z-index: 6; }
    .bk-bg { position: absolute; inset: 0; overflow: hidden; }
    .bk-bg video { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .bk-card { position: absolute; left: 60px; width: 960px; height: 540px; border-radius: 30px; overflow: hidden;
      box-shadow: 0 30px 90px rgba(0,0,0,.5), 0 0 0 2px rgba(255,255,255,.22); }
    .bk-card video { position: absolute; inset: 0; width: 960px; height: 540px; object-fit: cover; }"""

JS_HELPERS = """
      // Entrada tipo referencia 1: escala + desenfoque + leve subida, con rebote corto
      const IN = (tl, sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, scale: 1.35, y: 24, filter: "blur(14px)" },
        { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.42, ease: "back.out(1.6)", immediateRender: false, ...extra }, t);
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.92, filter: "blur(10px)", duration: 0.2, ease: "power3.in" }, t);
      const LT = (tl, sel, t) => tl.fromTo(sel, { opacity: 0, y: 16, scaleX: 1.14 },
        { opacity: 1, y: 0, scaleX: 1, duration: 0.35, ease: "power3.out", immediateRender: false }, t);
      const GLOW = (tl, sel, t, d = 1.2) => { tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "expo.out", immediateRender: false }, t);
        tl.to(sel, { opacity: 0, duration: 0.3 }, t + d); };
      // Dibuja un icono de línea (stroke-dashoffset)
      const DRAW = (tl, sel, t, d = 0.55) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 1200, strokeDashoffset: 1200 }, { strokeDashoffset: 0, duration: d, ease: "power2.inOut", stagger: 0.08, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.85, rotate: -8 }, { scale: 1, rotate: 0, duration: 0.5, ease: "back.out(1.7)", immediateRender: false }, t); };
      // Transición de entrada a cada toma: zoom con desenfoque + destello
      const ENTER = (tl, cams, flash, o = "540px 700px", s0 = 1.0) => {
        tl.fromTo(cams, { scale: s0 + 0.14, filter: "blur(16px)", transformOrigin: o }, { scale: s0, filter: "blur(0px)", duration: 0.34, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.85 }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0); };
      // Toma de apoyo: el fondo desenfocado entra y la tarjeta sube con un leve giro 3D
      const BROLL = (tl, sel, t) => { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.18, ease: "power2.out", immediateRender: false }, t);
        tl.fromTo(sel + " .bk-card", { y: 160, scale: 0.82, rotateX: 18, rotate: -3, transformPerspective: 1400 },
          { y: 0, scale: 1, rotateX: 0, rotate: 0, duration: 0.55, ease: "expo.out", immediateRender: false }, t);
        tl.fromTo(sel + " .bk-card video", { scale: 1.12 }, { scale: 1.0, duration: 2.6, ease: "none", immediateRender: false }, t); };"""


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


def broll(id_, src, start, dur, top, track):
    return f"""    <div class="bk" id="{id_}">
      <div class="bk-bg">{vid(id_ + "-vb", src.replace(".mp4", "_fondo.mp4"), start, dur, f'data-track-index="{track}"')}</div>
      <div class="bk-card" style="top:{top}px">{vid(id_ + "-vc", src, start, dur, f'data-track-index="{track + 1}"')}</div>
    </div>"""


# Iconos de línea (viewBox 0 0 200 200); las piezas con clase dr se dibujan
ICO_CASA = """<svg class="ico" id="{id}" viewBox="0 0 200 200" style="{st}">
      <path class="dr" d="M24 96 L100 30 L176 96"/><path class="dr" d="M44 80 L44 172 L156 172 L156 80"/>
      <path class="dr acc" d="M82 172 L82 122 L118 122 L118 172"/></svg>"""
ICO_TEL = """<svg class="ico" id="{id}" viewBox="0 0 200 200" style="{st}">
      <path class="dr" d="M58 24 C46 24 30 40 30 58 C30 120 80 170 142 170 C160 170 176 154 176 142 L176 128 C176 122 172 118 166 116 L134 106 C128 104 122 106 118 112 L110 124 C86 112 88 114 76 90 L88 82 C94 78 96 72 94 66 L84 34 C82 28 78 24 72 24 Z"/>
      <path class="dr acc" d="M122 30 C146 34 166 54 170 78"/><path class="dr acc" d="M118 56 C132 60 140 68 144 82"/></svg>"""
ICO_MONEDA = """<svg class="ico" id="{id}" viewBox="0 0 200 200" style="{st}">
      <circle class="dr" cx="100" cy="100" r="74"/><circle class="dr acc" cx="100" cy="100" r="50"/>
      <path class="dr" d="M100 66 L100 134"/></svg>"""


E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}
CIERRE = 4.0

# Archivos de cada toma: T1 sin versión de color; T2–T6 con el color del usuario
SEG = {1: "seg01_T1", 2: "seg02_T2_color", 3: "seg03_T3_color", 4: "seg04_T4_color", 5: "seg05_T5_color", 6: "seg06_T6_color"}
V = lambda n: f"assets/video/{SEG[n]}.mp4"
SIL = lambda n: f"assets/video/{SEG[n]}_silueta.webm"

# ---------------------------------------------------------------- S1 · gancho (0.00–4.57)
# Voz: ¿Sabías[0.04] que puedes ganar[0.89] dinero[1.19] simplemente[1.54] por conocer a alguien que quiere vender[3.46] su propiedad?[3.83]
comp("s1", D[1], """
    #s1-sab { left: 120px; width: 840px; top: 330px; text-align: center; font-size: 64px; font-weight: 600; }
    #s1-glow { top: 380px; }
    #s1-ganar { top: 400px; font-size: 190px; }
    #s1-dinero { top: 575px; font-size: 215px; }
    #s1-su { left: 120px; width: 840px; top: 330px; text-align: center; font-size: 66px; z-index: 8; }
    #s1-prop { top: 400px; font-size: 150px; z-index: 8; }""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), 0, D[1], 'data-track-index="0"')}</div>
    <div class="layer" id="s1-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s1-glow"></div>
      <div class="t" id="s1-ganar">ganar</div>
      <div class="t g" id="s1-dinero">dinero</div>
    </div>
    <div class="cam" id="s1-cam2">{vid("s1-cut", SIL(1), 0.55, round(2.45 - 0.55, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="l" id="s1-sab" data-layout-allow-overlap>¿sabías que puedes</div>
{broll("s1-bk", "assets/video/broll/b_dron_casas.mp4", 3.40, round(D[1] - 3.40, 4), 690, 2)}
    <div class="l" id="s1-su" data-layout-allow-overlap>vender su</div>
    <div class="t" id="s1-prop" data-layout-allow-overlap>propiedad?</div>
    <div class="flash" id="s1-fl"></div>""", """
      tl.fromTo(["#s1-cam", "#s1-cam2"], { scale: 1.22, transformOrigin: "540px 560px" }, { scale: 1.3, duration: 3.4, ease: "none" }, 0);
      LT(tl, "#s1-sab", 0.04);
      GLOW(tl, "#s1-glow", 0.89, 1.2);
      IN(tl, "#s1-ganar", 0.89);
      IN(tl, "#s1-dinero", 1.19);
      OUT(tl, ["#s1-sab", "#s1-ganar", "#s1-dinero"], 2.22);
      // «vender su propiedad?»: casas vistas con dron (Mixkit, toma ilustrativa)
      BROLL(tl, "#s1-bk", 3.40);
      LT(tl, "#s1-su", 3.46);
      IN(tl, "#s1-prop", 3.83);""")

# ---------------------------------------------------------------- S2 · amigo, vecino, familiar (4.57–10.84)
# Voz (local): ese[0.47] amigo[0.69] vecino[1.22] o[1.66] familiar[1.73] que quiere vender su[2.49] casa[3.20] o terreno[3.51]
#              puede ser una[4.75] oportunidad[4.91] para ti.
comp("s2", D[2], """
    .s2-row { position: absolute; left: 120px; width: 700px; opacity: 0; white-space: nowrap; }
    .s2-row .l { position: relative; display: inline-block; font-size: 70px; opacity: 1; margin-right: 18px; vertical-align: 12px; }
    .s2-row .t { position: relative; display: inline-block; left: 0; width: auto; text-align: left; font-size: 128px; opacity: 1; }
    #s2-r1 { top: 900px; } #s2-r2 { top: 1030px; } #s2-r3 { top: 1160px; }
    #s2-casa-i { left: 410px; top: 840px; width: 260px; height: 260px; }
    #s2-casa { top: 1110px; font-size: 170px; }
    #s2-o2 { left: 120px; width: 840px; text-align: center; top: 1110px; font-size: 70px; }
    #s2-terreno { top: 1190px; font-size: 150px; }
    #s2-glow { top: 340px; }
    #s2-una { left: 120px; width: 840px; text-align: center; top: 340px; font-size: 66px; }
    #s2-oport { top: 410px; font-size: 128px; }""", f"""
    <div class="cam" id="s2-cam">{vid("s2-v", V(2), 0, D[2], 'data-track-index="0"')}</div>
    <div class="layer" id="s2-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s2-glow"></div>
      <div class="l" id="s2-una">una</div>
      <div class="t g" id="s2-oport">oportunidad</div>
    </div>
    <div class="cam" id="s2-cam2">{vid("s2-cut", SIL(2), 4.75, round(D[2] - 4.75, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="s2-row" id="s2-r1" data-layout-allow-overlap><span class="l">ese</span><span class="t">amigo,</span></div>
    <div class="s2-row" id="s2-r2" data-layout-allow-overlap><span class="t">vecino</span></div>
    <div class="s2-row" id="s2-r3" data-layout-allow-overlap><span class="l">o</span><span class="t g">familiar</span></div>
    {ICO_CASA.format(id="s2-casa-i", st="")}
    <div class="t" id="s2-casa">casa</div>
    <div class="l" id="s2-o2" data-layout-allow-overlap>o</div>
    <div class="t g" id="s2-terreno">terreno</div>
    <div class="flash" id="s2-fl"></div>""", """
      ENTER(tl, ["#s2-cam", "#s2-cam2"], "#s2-fl", "540px 700px", 1.0);
      tl.to(["#s2-cam", "#s2-cam2"], { scale: 1.04, duration: 4.38, ease: "none" }, 0.34);
      // amigo → vecino → familiar: se apilan en la palabra exacta (referencia 1)
      [["#s2-r1", 0.47], ["#s2-r2", 1.22], ["#s2-r3", 1.66]].forEach(([id, t]) => { tl.set(id, { opacity: 1 }, t);
        IN(tl, id + " .t", id === "#s2-r1" ? 0.69 : (id === "#s2-r3" ? 1.73 : t));
        if (document.querySelector(id + " .l")) tl.fromTo(id + " .l", { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out", immediateRender: false }, t); });
      tl.to(["#s2-r1", "#s2-r2", "#s2-r3"], { opacity: 0, y: -30, filter: "blur(8px)", duration: 0.22, ease: "power3.in", stagger: 0.04 }, 2.30);
      // casa (icono de línea que se dibuja) → o terreno
      DRAW(tl, "#s2-casa-i", 3.12);
      IN(tl, "#s2-casa", 3.20);
      tl.to(["#s2-casa"], { opacity: 0, filter: "blur(8px)", duration: 0.14, overwrite: "auto" }, 3.46);
      LT(tl, "#s2-o2", 3.48); IN(tl, "#s2-terreno", 3.56);
      OUT(tl, ["#s2-casa-i", "#s2-o2", "#s2-terreno"], 4.22);
      // «una oportunidad»: acercamiento y titular detrás de ella
      tl.to(["#s2-cam", "#s2-cam2"], { scale: 1.1, duration: 0.3, ease: "expo.out" }, 4.72);
      tl.to(["#s2-cam", "#s2-cam2"], { scale: 1.14, duration: 1.2, ease: "none" }, 5.02);
      LT(tl, "#s2-una", 4.75); GLOW(tl, "#s2-glow", 4.91, 1.2); IN(tl, "#s2-oport", 4.91);""")

# ---------------------------------------------------------------- S3 · plan de referidos (10.84–14.15)
# Voz (local): Por eso, en Habita.pe[0.59] creamos[1.26] nuestro[1.67] plan[2.14] de referidos[2.46]
comp("s3", D[3], """
    #s3-logo { position: absolute; left: 286px; top: 270px; width: 508px; height: 204px; background: #fff; border-radius: 30px;
      box-shadow: 0 20px 60px rgba(0,0,0,.28), 0 0 0 2px rgba(255,255,255,.6); opacity: 0; }
    #s3-logo img { position: absolute; left: 44px; top: 34px; width: 420px; height: 136px; object-fit: contain; }
    #s3-glow { top: 340px; }
    #s3-nuestro { left: 120px; width: 840px; text-align: center; top: 338px; font-size: 52px; }
    #s3-plan { top: 396px; font-size: 92px; }
    """, f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), 0, D[3], 'data-track-index="0"')}</div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s3-glow"></div>
      <div class="l" id="s3-nuestro">nuestro</div>
      <div class="t" id="s3-plan">plan de <span class="g" id="s3-ref">referidos</span></div>
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", SIL(3), 1.95, round(D[3] - 1.95, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div id="s3-logo"><img src="assets/img/logo-habita-recorte.png" alt="Habita.pe"></div>
    <div class="flash" id="s3-fl"></div>""", """
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", "540px 0px", 1.06);
      tl.to(["#s3-cam", "#s3-cam2"], { scale: 1.12, duration: 2.9, ease: "none" }, 0.34);
      // «en Habita.pe»: tarjeta blanca con el logo oficial completo (proporción original)
      tl.fromTo("#s3-logo", { opacity: 0, y: -40, scale: 0.8, rotateX: 30, transformPerspective: 1200 },
        { opacity: 1, y: 0, scale: 1, rotateX: 0, duration: 0.5, ease: "back.out(1.5)" }, 0.55);
      tl.to("#s3-logo", { opacity: 0, y: -30, scale: 0.94, filter: "blur(6px)", duration: 0.2, ease: "power3.in" }, 1.60);
      LT(tl, "#s3-nuestro", 1.67);
      GLOW(tl, "#s3-glow", 2.14, 1.1);
      IN(tl, "#s3-plan", 2.14);
      tl.fromTo("#s3-ref", { opacity: 0 }, { opacity: 1, duration: 0.2, immediateRender: false }, 2.46);
      tl.set("#s3-ref", { opacity: 0 }, 0);""")

# ---------------------------------------------------------------- S4 · cómo funciona (14.15–19.49)
# Voz (local): Solo tienes que conectarnos[0.62] con el propietario interesado en vender y nosotros[3.03] nos encargamos[3.62] de todo el proceso.
comp("s4", D[4], """
    #s4-tel { left: 130px; top: 340px; width: 200px; height: 200px; }
    #s4-card { position: absolute; left: 120px; top: 905px; width: 660px; background: rgba(255,255,255,.94); border-radius: 30px;
      box-shadow: 0 24px 70px rgba(0,0,0,.32); overflow: hidden; opacity: 0; z-index: 9; }
    #s4-head { padding: 26px 34px 18px; font-family: "Poppins", sans-serif; font-weight: 800; font-size: 34px; letter-spacing: -0.01em;
      text-transform: lowercase; color: #12301f; display: flex; align-items: center; gap: 14px; }
    #s4-head i { width: 16px; height: 16px; border-radius: 50%; background: """ + GREEN + """; box-shadow: 0 0 14px rgba(35,167,79,.8); }
    .s4-row { display: flex; align-items: center; gap: 22px; padding: 20px 34px 24px; border-top: 2px solid rgba(18,48,31,.08);
      font-family: "Poppins", sans-serif; font-weight: 400; font-size: 34px; line-height: 1.22; color: #24382c; opacity: 0; }
    .s4-row b { flex: none; width: 66px; height: 66px; border-radius: 50%; background: """ + GREEN + """; color: #fff; font-weight: 800;
      font-size: 34px; display: flex; align-items: center; justify-content: center; }
    .s4-row strong { font-weight: 800; color: #12301f; }""", f"""
    <div class="cam" id="s4-cam">{vid("s4-v", V(4), 0, D[4], 'data-track-index="0"')}</div>
    {ICO_TEL.format(id="s4-tel", st="")}
{broll("s4-bk", "assets/video/broll/b_llamada.mp4", 3.0, round(D[4] - 3.0, 4), 335, 2)}
    <div id="s4-card">
      <div id="s4-head"><i></i>plan de referidos</div>
      <div class="s4-row" id="s4-r1"><b>1</b><span><strong>Conéctanos</strong> con el propietario interesado en vender</span></div>
      <div class="s4-row" id="s4-r2"><b>2</b><span><strong>Nosotros nos encargamos</strong> de todo el proceso</span></div>
    </div>
    <div class="flash" id="s4-fl"></div>""", f"""
      ENTER(tl, "#s4-cam", "#s4-fl", "540px 760px", 1.04);
      tl.to("#s4-cam", {{ scale: 1.1, duration: 2.7, ease: "none" }}, 0.34);
      // «conectarnos»: el teléfono se dibuja y entra la tarjeta del plan
      DRAW(tl, "#s4-tel", 0.55);
      tl.fromTo("#s4-card", {{ opacity: 0, y: 140, rotateX: 25, transformPerspective: 1400 }}, {{ opacity: 1, y: 0, rotateX: 0, duration: 0.55, ease: "expo.out" }}, 0.50);
      tl.fromTo("#s4-r1", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, 0.62);
      OUT(tl, "#s4-tel", 2.90);
      // «nosotros nos encargamos de todo el proceso»: persona atendiendo una llamada (Mixkit, ilustrativa)
      BROLL(tl, "#s4-bk", 3.0);
      tl.to("#s4-r1", {{ opacity: 0.4, duration: 0.25 }}, 3.0);
      tl.fromTo("#s4-r2", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, 3.03);
      tl.to("#s4-card", {{ opacity: 0, y: 80, filter: "blur(6px)", duration: 0.25, ease: "power3.in" }}, {round(D[4] - 0.3, 3)});""")

# ---------------------------------------------------------------- S5 · comisión (19.49–24.32)
# Voz (local): Y si gracias a tu referido concretamos[1.26] la venta[2.10], tú recibes[2.63] una[3.13] comisión[3.35] económica.[3.94]
comp("s5", D[5], """
    #s5-conc { left: 120px; width: 840px; text-align: center; top: 330px; font-size: 66px; z-index: 8; }
    #s5-venta { top: 400px; font-size: 175px; z-index: 8; }
    #s5-glow { top: 340px; }
    #s5-una { left: 120px; width: 840px; text-align: center; top: 338px; font-size: 58px; }
    #s5-com { top: 392px; font-size: 150px; }
    #s5-coin { left: 770px; top: 300px; width: 150px; height: 150px; z-index: 8; }""", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", V(5), 0, D[5], 'data-track-index="0"')}</div>
    <div class="layer" id="s5-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s5-glow"></div>
      <div class="l" id="s5-una">una</div>
      <div class="t g" id="s5-com">comisión</div>
    </div>
    <div class="cam" id="s5-cam2">{vid("s5-cut", SIL(5), 3.15, round(D[5] - 3.15, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
{broll("s5-bk", "assets/video/broll/b_trato_llaves.mp4", 1.22, 1.26, 690, 2)}
    <div class="l" id="s5-conc" data-layout-allow-overlap>concretamos la</div>
    <div class="t g" id="s5-venta" data-layout-allow-overlap>venta</div>
    {ICO_MONEDA.format(id="s5-coin", st="")}
    <div class="flash" id="s5-fl"></div>""", """
      ENTER(tl, ["#s5-cam", "#s5-cam2"], "#s5-fl", "540px 760px", 1.02);
      tl.to(["#s5-cam", "#s5-cam2"], { scale: 1.06, duration: 2.1, ease: "none" }, 0.34);
      // «concretamos la venta»: apretón de manos con entrega de llaves (Mixkit, ilustrativa)
      BROLL(tl, "#s5-bk", 1.22);
      LT(tl, "#s5-conc", 1.26);
      IN(tl, "#s5-venta", 2.10);
      tl.set(["#s5-bk", "#s5-conc", "#s5-venta"], { opacity: 0 }, 2.48);
      // «tú recibes una comisión»: corte al plano cercano, titular detrás de ella y moneda que se dibuja
      tl.fromTo(["#s5-cam", "#s5-cam2"], { scale: 1.24, filter: "blur(12px)", transformOrigin: "540px 0px" },
        { scale: 1.14, filter: "blur(0px)", duration: 0.32, ease: "expo.out", immediateRender: false }, 2.48);
      tl.to(["#s5-cam", "#s5-cam2"], { scale: 1.17, duration: 2.0, ease: "none" }, 2.80);
      tl.fromTo("#s5-fl", { opacity: 0.7 }, { opacity: 0, duration: 0.3, immediateRender: false }, 2.48);
      LT(tl, "#s5-una", 3.13);
      GLOW(tl, "#s5-glow", 3.35, 1.3);
      IN(tl, "#s5-com", 3.35);
      DRAW(tl, "#s5-coin", 3.35, 0.5);
      tl.to("#s5-coin", { y: -14, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 1 }, 3.9);""")

# ---------------------------------------------------------------- S6 · todos ganamos (24.32–29.10)
# Voz (local): Así es, tú[0.79] nos conectas[1.18], nosotros[2.10] nos encargamos[2.31] y todos[2.58] ganamos[3.04]. ¡Escríbenos[3.72] aquí!
comp("s6", D[6], """
    .s6-row { position: absolute; left: 120px; width: 700px; opacity: 0; }
    .s6-row .l { position: relative; display: block; font-size: 58px; opacity: 1; margin-bottom: 2px; }
    .s6-row .t { position: relative; display: block; left: 0; width: auto; text-align: left; font-size: 118px; opacity: 1; }
    #s6-r1 { top: 720px; } #s6-r2 { top: 905px; } #s6-r3 { top: 1090px; }
    #s6-msg { position: absolute; left: 150px; top: 330px; width: 780px; padding: 22px 30px; border-radius: 34px; opacity: 0; z-index: 9;
      background: rgba(255,255,255,.9); box-shadow: 0 24px 70px rgba(0,0,0,.3), 0 0 0 2px rgba(255,255,255,.7);
      display: flex; align-items: center; gap: 24px; font-family: "Poppins", sans-serif; }
    #s6-msg .av { flex: none; width: 92px; height: 92px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 3px """ + GREEN + """;
      display: flex; align-items: center; justify-content: center; }
    #s6-msg .av img { width: 58px; height: 58px; }
    #s6-msg .u { font-weight: 600; font-size: 28px; color: #5c6b62; letter-spacing: .01em; }
    #s6-msg .m { font-weight: 800; font-size: 50px; color: #12301f; letter-spacing: -0.02em; line-height: 1.1; }
    #s6-msg .m span { color: """ + GREEN + """; }""", f"""
    <div class="cam" id="s6-cam">{vid("s6-v", V(6), 0, D[6], 'data-track-index="0"')}</div>
    <div class="s6-row" id="s6-r1" data-layout-allow-overlap><span class="l">tú nos</span><span class="t">conectas,</span></div>
    <div class="s6-row" id="s6-r2" data-layout-allow-overlap><span class="l">nosotros nos</span><span class="t">encargamos</span></div>
    <div class="s6-row" id="s6-r3" data-layout-allow-overlap><span class="l">y todos</span><span class="t g">ganamos.</span></div>
    <div id="s6-msg"><div class="av"><img src="assets/img/iso-habita.svg" alt=""></div>
      <div><div class="u">habita.pe</div><div class="m">¡Escríbenos <span>aquí!</span></div></div></div>
    <div class="flash" id="s6-fl"></div>""", f"""
      ENTER(tl, "#s6-cam", "#s6-fl", "540px 600px", 1.0);
      tl.to("#s6-cam", {{ scale: 1.06, duration: 3.3, ease: "none" }}, 0.34);
      [["#s6-r1", 0.79, 1.18], ["#s6-r2", 2.10, 2.31], ["#s6-r3", 2.58, 3.04]].forEach(([id, a, b]) => {{
        tl.set(id, {{ opacity: 1 }}, a);
        tl.fromTo(id + " .l", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.28, ease: "power3.out", immediateRender: false }}, a);
        tl.fromTo(id + " .t", {{ opacity: 0, scale: 1.35, y: 24, filter: "blur(14px)", transformOrigin: "0% 60%" }},
          {{ opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.42, ease: "back.out(1.6)", immediateRender: false }}, b); }});
      tl.to(["#s6-r1", "#s6-r2", "#s6-r3"], {{ opacity: 0, y: -40, filter: "blur(8px)", duration: 0.22, ease: "power3.in", stagger: 0.03 }}, 3.60);
      // «¡Escríbenos aquí!»: burbuja de mensaje (referencia 6)
      tl.fromTo("#s6-msg", {{ opacity: 0, y: -50, scale: 0.85 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, 3.68);
      // salida hacia el cierre: zoom con desenfoque
      tl.to(["#s6-cam", "#s6-msg"], {{ scale: 1.25, filter: "blur(18px)", duration: 0.3, ease: "power3.in" }}, {round(D[6] - 0.3, 3)});
      tl.to("#s6-fl", {{ opacity: 0.9, duration: 0.3, ease: "power3.in" }}, {round(D[6] - 0.3, 3)});""")

# ---------------------------------------------------------------- S7 · cierre con foto (referencia 6)
comp("s7", CIERRE, """
    #s7-bg { position: absolute; left: -60px; top: -60px; width: 1200px; height: 2040px; background: url("assets/img/cierre-fondo.jpg") center / cover;
      filter: blur(26px) brightness(.55) saturate(1.1); }
    #s7-tint { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(12,40,24,.55) 0%, rgba(12,40,24,.25) 45%, rgba(12,40,24,.75) 100%); }
    #s7-logo { position: absolute; left: 350px; top: 330px; width: 380px; height: 123px; object-fit: contain; opacity: 0; }
    #s7-foto { position: absolute; left: 345px; top: 500px; width: 390px; height: 460px; border-radius: 34px; overflow: hidden; opacity: 0;
      box-shadow: 0 30px 90px rgba(0,0,0,.5), 0 0 0 6px rgba(255,255,255,.92); }
    #s7-foto img { width: 100%; height: 100%; object-fit: cover; }
    #s7-plan { top: 990px; font-size: 84px; line-height: .95; }
    #s7-url { position: absolute; left: 120px; width: 840px; top: 1170px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 600;
      font-size: 38px; letter-spacing: .28em; color: #fff; opacity: 0; text-shadow: 0 2px 12px rgba(0,0,0,.4); }""", """
    <div id="s7-bg"></div><div id="s7-tint"></div>
    <img id="s7-logo" src="assets/img/logo-habita-blanco-recorte.png" alt="Habita.pe">
    <div id="s7-foto"><img src="assets/img/foto-presentadora.jpg" alt=""></div>
    <div class="t" id="s7-plan">plan de<br><span class="g">referidos</span></div>
    <div id="s7-url">HABITA.PE</div>
    <div class="flash" id="s7-fl"></div>""", f"""
      tl.fromTo("#s7-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s7-bg", {{ scale: 1.15 }}, {{ scale: 1.0, duration: {CIERRE}, ease: "none" }}, 0);
      tl.fromTo("#s7-logo", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }}, 0.15);
      tl.fromTo("#s7-foto", {{ opacity: 0, y: 120, scale: 0.8, rotateY: -25, transformPerspective: 1400 }},
        {{ opacity: 1, y: 0, scale: 1, rotateY: 0, duration: 0.7, ease: "expo.out" }}, 0.35);
      tl.fromTo("#s7-foto img", {{ scale: 1.15 }}, {{ scale: 1.0, duration: {CIERRE - 0.35}, ease: "none" }}, 0.35);
      IN(tl, "#s7-plan", 0.75);
      tl.fromTo("#s7-url", {{ opacity: 0, scaleX: 1.25 }}, {{ opacity: 1, scaleX: 1, duration: 0.6, ease: "power3.out" }}, 1.1);""")

# ---------------------------------------------------------------- subtítulos (Poppins, frases cortas a la altura del pecho)
CHUNKS = [  # (texto exacto de la voz, inicio, fin) — solo donde no hay titular con las mismas palabras
    ("simplemente", 1.54, 2.20), ("por conocer", 2.21, 2.73), ("a alguien que quiere", 2.77, 3.42),
    ("Así es,", 4.70, 5.02), ("que quiere vender su", 7.06, 7.72),
    ("puede ser", 8.84, 9.30), ("para ti.", 9.96, 10.80),
    ("Por eso, en Habita.pe", 10.98, 12.08), ("creamos", 12.10, 12.48),
    ("Solo tienes que", 14.28, 14.74),
    ("Y si gracias a tu referido", 19.55, 20.68), ("tú recibes", 21.97, 22.60), ("económica.", 23.43, 24.25),
    ("Así es,", 24.45, 25.05),
]
body = "\n".join(f'    <div class="sub" data-t="{a},{b}">{t}</div>' for t, a, b in CHUNKS)
(C / "subtitulos.html").write_text(f"""<template>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* Subtítulos: Poppins semibold blanca, 1–4 palabras, a la altura del pecho. Zona segura x 120–780, y ≤ 1500 */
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
FIN_VOZ = round(START[6] + D[6], 4)
TOTAL = round(FIN_VOZ + CIERRE, 4)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 7))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — Plan de referidos (v002)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0c1510; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v002.py -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Subtítulos -->
      <div id="subs" data-composition-id="subs" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:10"></div>
      <!-- Voz + música (Mixkit, con atenuación bajo la voz) + efectos (Mixkit), mezclados con limitador -->
      <audio id="audio" class="clip" src="assets/audio/mezcla_v002.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok", TOTAL)
