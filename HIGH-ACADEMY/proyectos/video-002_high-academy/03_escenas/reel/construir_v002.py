"""High Academy · vídeo 2 «Capo de capos en historia» (profe Miguel Monroy), v002. Genera compositions/ e index.html.

v002 (pedido del cliente: «más dinámico la tipografía, el estilo y las animaciones de entrada de cada texto; sonidos acordes
con la música y los sonidos de las tomas»):
- Subtítulos palabra a palabra, sincronizados con la voz; cada frase entra con un estilo distinto (pop, caída, barrido,
  estiramiento, giro, desenfoque) y la palabra clave va en una caja amarilla de marca que late al aparecer.
- Titulares detrás de la cabeza con animaciones propias: CAPO cae de golpe y tiembla, DE ← → CAPOS entran desde los lados,
  AMAUTA sube tras una máscara mientras se juntan las letras, EXCLUSIVOS voltea sus letras desde el centro.
- Reencuadres digitales (acercamientos de golpe a la cara) y chispas con los 8 colores del logo.
- Los momentos fuertes caen en el pulso de la música (ritmo.py, ~117 BPM), igual que los efectos de mezcla_v002.py.
Se mantiene: Poppins, subtítulos a la altura del ombligo, logo sin disco blanco, escudo UNSAAC arriba con texto abajo,
sin repetir la misma palabra arriba y abajo, cierre de 6 s. Color de las tomas sin tocar.
"""
import pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

AZUL, VERDE, ROJO, AMARILLO, MORADO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E", "#610074"
import json as _json
EDL = _json.loads((R.parent.parent / "edl.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}
SIL = {1: 0.0, 3: 1.4, 5: 0.0}                   # inicio local de cada silueta (generar_siluetas.py)
SIL_D = {n: round(SEG[n][2] - SIL[n], 3) for n in SIL}
CIERRE = 6.0   # el cliente pidió 6 s de cierre (vídeo 1 v004)

FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w}-normal.woff2") format("woff2"); font-weight: {w}; font-style: normal; font-display: block; }}'
    for w in (400, 600, 800, 900))

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #f4f4f4; font-family: "Poppins", sans-serif; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    /* palabra grande detrás de la cabeza */
    .tras { position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; opacity: 0; -webkit-text-stroke: 10px #fff; paint-order: stroke fill;
      text-shadow: 0 12px 30px rgba(0,0,0,.28); }
    .tras .c { display: inline-block; }
    /* subtítulo a la altura del ombligo */
    .sub { position: absolute; left: 60px; width: 960px; top: 1150px; text-align: center; color: #fff; font-weight: 800; font-size: 74px;
      line-height: 1.05; letter-spacing: -0.01em; opacity: 0; -webkit-text-stroke: 5px rgba(0,0,0,.72); paint-order: stroke fill;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55); }
    .sub b { color: """ + AMARILLO + """; font-weight: 900; }
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }
    .barra { position: absolute; left: 0; width: 1080px; height: 0; background: #000; z-index: 25; }
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 12px rgba(0,0,0,.35)); z-index: 12; }
    .ico path, .ico circle, .ico rect, .ico polyline { fill: none; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }
    .sticker { position: absolute; z-index: 14; padding: 14px 34px 18px; border-radius: 18px; font-weight: 900; white-space: nowrap; opacity: 0;
      box-shadow: 0 12px 0 rgba(0,0,0,.85); border: 6px solid #111; }"""

JS = ""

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


def cams(n, cid):
    """Toma completa + su silueta (encima) para poner palabras detrás de la cabeza."""
    seg, _, d = SEG[n]
    base = f'<div class="cam" id="{cid}-cam">{vid(cid + "-v", f"assets/video/{seg}.mp4", 0, d)}</div>'
    if n not in SIL:
        return base + f'\n    <div class="cam" id="{cid}-cam2"></div>'
    return (base + '\n'
            f'    <div class="cam" id="{cid}-cam2" style="z-index:5">{vid(cid + "-sil", f"assets/video/{seg}_silueta.webm", SIL[n], SIL_D[n], "data-layout-allow-occlusion")}</div>')


def tras(id_, text, top, size, color, z=2):
    letters = "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.3em">&nbsp;</span>' for c in text)
    return f'<div class="tras" id="{id_}" style="top:{top}px;font-size:{size}px;color:{color};z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>{letters}</div>'


def sub(id_, html):
    return f'<div class="sub" id="{id_}" style="z-index:20" data-layout-allow-overlap>{html}</div>'


def ico(id_, paths, st, color="#fff"):
    return f'<svg class="ico" id="{id_}" viewBox="0 0 200 200" style="{st};stroke:{color}">{paths}</svg>'


W = lambda n, cid: [f"#{cid}-cam", f"#{cid}-cam2"]

D = {n: SEG[n][2] for n in SEG}
FL = lambda n: f'tl.to("#s{n}-fl", {{ opacity: 0.7, duration: 0.1, ease: "power2.in" }}, {round(D[n] - 0.1, 3)});'

def meme(n, alto):
    """Meme del usuario a lo ancho, sobre su propia copia desenfocada; entra con golpe de zoom y temblor."""
    top = round((1920 - alto) / 2)
    comp(f"s{n}", D[n], f"""
    #root {{ background: #1a120a; }}
    #s{n}-bg {{ position: absolute; inset: 0; overflow: hidden; }}
    #s{n}-bg video {{ position: absolute; left: -90px; top: -60px; width: 1260px; height: 2040px; object-fit: cover; filter: blur(40px) brightness(.55); }}
    #s{n}-fg {{ position: absolute; left: 0; top: {top}px; width: 1080px; height: {alto}px; box-shadow: 0 30px 90px rgba(0,0,0,.6); }}
    #s{n}-fg video {{ position: absolute; inset: 0; width: 1080px; height: {alto}px; object-fit: cover; }}""", f"""
    <div id="s{n}-bg">{vid(f"s{n}-vb", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}</div>
    <div id="s{n}-fg">{vid(f"s{n}-vf", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}</div>
    <div class="flash" id="s{n}-fl"></div>""", f"""
      tl.fromTo("#s{n}-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.2, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s{n}-fg", {{ scale: 1.35, rotate: -3 }}, {{ scale: 1, rotate: 0, duration: 0.22, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s{n}-fg", {{ x: "+=12", yoyo: true, repeat: 5, duration: 0.04, ease: "none" }}, 0.22);
      tl.to("#s{n}-fg", {{ scale: 1.08, duration: {round(D[n] - 0.5, 3)}, ease: "none" }}, 0.5);
      {FL(n)}""")



P_CHECK = '<circle class="dr" cx="100" cy="100" r="84"/><polyline class="dr" points="58,104 88,134 146,70"/>'
P_LIBRO = ('<path class="dr" d="M100 52 C76 36 44 34 18 40 L18 160 C44 154 76 156 100 172 C124 156 156 154 182 160 L182 40 C156 34 124 36 100 52 Z"/>'
           '<path class="dr" d="M100 52 L100 172"/>')
P_ESTRELLA = '<path class="dr" d="M100 18 L122 74 L182 76 L134 112 L152 172 L100 136 L48 172 L66 112 L18 76 L78 74 Z"/>'

import sys
sys.path.insert(0, str(R.parent.parent / "02_recursos" / "audio"))
from ritmo import snap as _snap   # mismos golpes de música que la mezcla (mezcla_v002.py)
ESC = 1
def snap(t):
    """t local de la escena ESC → golpe de la música en tiempo global → de vuelta a local."""
    t0 = SEG[ESC][1]; return round(_snap(t0 + t) - t0, 3)

BASE += """
    /* v002: subtítulos palabra a palabra; la palabra clave va en caja amarilla de marca */
    .sub .w { display: inline-block; margin: 0 .1em; will-change: transform; }
    .sub .k { background: """ + AMARILLO + """; color: #111; padding: .02em .2em .06em; border-radius: 14px; -webkit-text-stroke: 0;
      text-shadow: none; box-shadow: 0 7px 0 rgba(0,0,0,.75); transform: rotate(-3deg); }
    .tras2 { position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; -webkit-text-stroke: 10px #fff; paint-order: stroke fill; text-shadow: 0 12px 30px rgba(0,0,0,.28); }
    .tras2 .c { display: inline-block; }
    .chispa { position: absolute; width: 70px; height: 70px; opacity: 0; z-index: 3; }"""

JS = """
      // entrada de la palabra según el estilo de la frase (cada frase entra distinto)
      const EST = {
        pop:     [{ scale: 0, y: 50, opacity: 0 }, { ease: "back.out(3.2)", duration: 0.24 }],
        drop:    [{ y: -140, opacity: 0, rotate: 8 }, { ease: "bounce.out", duration: 0.34 }],
        slide:   [{ x: -90, skewX: -25, opacity: 0 }, { ease: "expo.out", duration: 0.22 }],
        stretch: [{ scaleX: 2.4, scaleY: 0.2, opacity: 0 }, { ease: "elastic.out(1, 0.5)", duration: 0.45 }],
        spin:    [{ rotate: -40, scale: 0.2, opacity: 0 }, { ease: "back.out(2.4)", duration: 0.28 }],
        blur:    [{ scale: 1.9, opacity: 0, filter: "blur(14px)" }, { ease: "expo.out", duration: 0.25 }],
      };
      const LINEA = (tl, sel, est, ts, fin) => {
        tl.set(sel, { opacity: 1 }, ts[0]);
        ts.forEach((t, i) => {
          const w = sel + " .w:nth-child(" + (i + 1) + ")";
          const [desde, cfg] = EST[est];
          const hasta = { opacity: 1, x: 0, y: 0, scale: 1, scaleX: 1, scaleY: 1, skewX: 0, filter: "blur(0px)", immediateRender: false, ...cfg };
          if (w && document.querySelector(w + ".k")) { hasta.rotate = -3; } else { hasta.rotate = 0; }
          tl.fromTo(w, desde, hasta, t);
          if (document.querySelector(w + ".k")) tl.fromTo(w, { scale: 1 }, { scale: 1.14, yoyo: true, repeat: 1, duration: 0.1, ease: "power1.inOut", immediateRender: false }, t + cfg.duration);
        });
        tl.to(sel, { opacity: 0, y: 24, scale: 0.9, duration: 0.09, ease: "power2.in" }, fin - 0.09); };
      const SALE = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 1.1, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }, t);
      // reencuadre digital (acercamiento de golpe con temblor corto)
      const PUNCH = (tl, cams, origin, t, s, shake) => {
        tl.set(cams, { transformOrigin: origin }, t);
        tl.to(cams, { scale: s, duration: 0.14, ease: "expo.out" }, t);
        if (shake) tl.to(cams, { x: "+=12", yoyo: true, repeat: 5, duration: 0.035, ease: "none" }, t + 0.14); };
      const DRAW = (tl, sel, t) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 900, strokeDashoffset: 900 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.06, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.6, rotate: -12 }, { scale: 1, rotate: 0, duration: 0.45, ease: "back.out(2)", immediateRender: false }, t); };
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.8, duration: 0.15, ease: "power2.in" }, t);"""


def linea(id_, palabras):
    """palabras: lista de (texto, clave?) → <div class="sub"> con una <span class="w"> por palabra."""
    spans = "".join(f'<span class="w{" k" if k else ""}">{t}</span>' for t, k in palabras)
    return f'<div class="sub" id="{id_}" style="z-index:20" data-layout-allow-overlap>{spans}</div>'


def letras(id_, text, top, size, color, z=2):
    ls = "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.3em">&nbsp;</span>' for c in text)
    return f'<div class="tras2" id="{id_}" style="top:{top}px;font-size:{size}px;color:{color};z-index:{z};opacity:0" data-layout-allow-overlap data-layout-allow-occlusion>{ls}</div>'


FRASES = {}   # cid → [(id, estilo, [(texto, clave, t)], fin)]
def frases(cid, lista):
    html, js = [], []
    for k, (est, pals, fin) in enumerate(lista):
        i = f"{cid}-l{k}"
        html.append(linea(i, [(p[0], p[1]) for p in pals]))
        js.append(f'LINEA(tl, "#{i}", "{est}", [{", ".join(str(p[2]) for p in pals)}], {fin});')
    return "\n    ".join(html), "\n      ".join(js)

ORIG = {1: "540px 700px", 3: "540px 600px", 5: "540px 470px"}   # cara en cada toma (encuadre 1080×1920)

# ---------------------------------------------------------------- S2 · meme «¡No te lo puedo creer!» — entra con barrido lateral
def meme_barrido(n, alto):
    top = round((1920 - alto) / 2)
    comp(f"s{n}", D[n], f"""
    #root {{ background: #1a120a; }}
    #s{n}-bg {{ position: absolute; inset: 0; overflow: hidden; }}
    #s{n}-bg video {{ position: absolute; left: -90px; top: -60px; width: 1260px; height: 2040px; object-fit: cover; filter: blur(40px) brightness(.55); }}
    #s{n}-fg {{ position: absolute; left: 0; top: {top}px; width: 1080px; height: {alto}px; box-shadow: 0 30px 90px rgba(0,0,0,.6); }}
    #s{n}-fg video {{ position: absolute; inset: 0; width: 1080px; height: {alto}px; object-fit: cover; }}""", f"""
    <div id="s{n}-bg">{vid(f"s{n}-vb", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}</div>
    <div id="s{n}-fg">{vid(f"s{n}-vf", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}</div>
    <div class="flash" id="s{n}-fl"></div>""", f"""
      tl.fromTo("#s{n}-fg", {{ x: 1100, skewX: -18, filter: "blur(18px)" }}, {{ x: 0, skewX: 0, filter: "blur(0px)", duration: 0.26, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s{n}-fg", {{ rotate: -2, yoyo: true, repeat: 3, duration: {round((D[n] - 0.4) / 4, 3)}, ease: "sine.inOut" }}, 0.3);
      {FL(n)}""")

meme_barrido(2, 1080)   # 480×480 → 1080×1080
meme(4, 804)            # «Ubícate en primer lugar»: golpe de zoom con giro

# ---------------------------------------------------------------- S1 · T1
ESC = 1
T_CAPO, T_DECAPOS = snap(1.19), snap(1.51)
h1, j1 = frases("s1", [
    ("pop",     [("Si", 0, 0.01), ("quieres", 0, 0.17), ("ser", 0, 0.76)], T_CAPO),
    ("drop",    [("en", 0, 2.1), ("historia", 1, 2.27)], 3.17),
    ("slide",   [("ven", 0, 3.19), ("y", 0, 3.49), ("únete", 1, 3.68)], 3.93),
    ("stretch", [("a", 0, 3.94), ("la", 0, 4.01), ("academia", 0, 4.16)], 4.78),
    ("spin",    [("más", 0, 4.8), ("exclusiva", 1, 5.23)], 5.79),
    ("blur",    [("del", 0, 5.8), ("Cusco", 1, 5.96)], D[1]),
])
comp("s1", D[1], "", f"""
    {cams(1, "s1")}
    {letras("s1-capo", "CAPO", 100, 290, ROJO)}
    {letras("s1-de", "DE", 370, 120, AZUL)}
    {letras("s1-capos", "CAPOS", 370, 120, AZUL)}
    {ico("s1-lib", P_LIBRO, "left:800px;top:930px;width:180px;height:180px", "#fff")}
    {ico("s1-est", P_ESTRELLA, "left:800px;top:930px;width:180px;height:180px", AMARILLO)}
    {h1}
    <div class="flash" id="s1-fl"></div>""", f"""
      const cam = ["#s1-cam", "#s1-cam2"];
      tl.set(cam, {{ transformOrigin: "{ORIG[1]}" }}, 0);
      tl.fromTo(cam, {{ scale: 1.0 }}, {{ scale: 1.04, duration: {T_CAPO}, ease: "none" }}, 0);
      {j1}
      // CAPO: cae de golpe enorme y tiembla
      tl.set("#s1-capo", {{ opacity: 1 }}, {T_CAPO});
      tl.fromTo("#s1-capo", {{ scale: 3.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: "expo.out", immediateRender: false }}, {T_CAPO});
      tl.to("#s1-capo", {{ x: "+=16", yoyo: true, repeat: 5, duration: 0.035, ease: "none" }}, {T_CAPO + 0.18});
      PUNCH(tl, cam, "{ORIG[1]}", {T_CAPO}, 1.1, true);
      // DE ← y → CAPOS entran desde los lados
      tl.set(["#s1-de", "#s1-capos"], {{ opacity: 1 }}, {T_DECAPOS});
      tl.fromTo("#s1-de", {{ x: -760 }}, {{ x: -235, duration: 0.3, ease: "back.out(1.6)", immediateRender: false }}, {T_DECAPOS});
      tl.fromTo("#s1-capos", {{ x: 760 }}, {{ x: 110, duration: 0.3, ease: "back.out(1.6)", immediateRender: false }}, {T_DECAPOS});
      SALE(tl, ["#s1-capo", "#s1-de", "#s1-capos"], 1.98);
      tl.to(cam, {{ scale: 1.03, duration: 0.25, ease: "power2.out" }}, 2.1);
      DRAW(tl, "#s1-lib", {snap(2.27)}); OUT(tl, "#s1-lib", 3.0);
      PUNCH(tl, cam, "{ORIG[1]}", {snap(3.19)}, 1.2, true);
      tl.to(cam, {{ scale: 1.03, duration: 0.2, ease: "power2.out" }}, {snap(4.16)});
      DRAW(tl, "#s1-est", {snap(5.23)}); tl.to("#s1-est", {{ rotate: 144, scale: 1.2, duration: 0.6, ease: "power1.inOut" }}, {snap(5.23) + 0.45}); OUT(tl, "#s1-est", 6.2);
      PUNCH(tl, cam, "{ORIG[1]}", {snap(5.23)}, 1.12, false);
      {FL(1)}""")

# ---------------------------------------------------------------- S3 · T2
ESC = 3
T_AMAUTA = snap(1.71)
h3, j3 = frases("s3", [
    ("pop",     [("Soy", 0, 0.01), ("Miguel Monroy", 1, 0.27)], 1.55),
    ("drop",    [("de", 0, 2.26), ("la", 0, 2.43), ("historia", 1, 2.61)], 3.63),
    ("slide",   [("¡Ven!", 1, 3.65), ("te", 0, 3.99), ("espero", 0, 4.13)], 4.64),
    ("stretch", [("para", 0, 4.66), ("que", 0, 4.83), ("asegures", 0, 5.04)], 5.58),
    ("spin",    [("tu", 0, 5.6), ("ingreso", 1, 5.9)], 6.21),
    ("blur",    [("a", 0, 6.23), ("la", 0, 6.3), ("UNSAAC", 1, 6.44)], D[3]),
])
comp("s3", D[3], """
    #s3-uns { position: absolute; left: 375px; top: 90px; width: 330px; height: 436px; object-fit: contain; opacity: 0; z-index: 2; }
    #s3-amauta { clip-path: inset(100% 0 0 0); }""", f"""
    {cams(3, "s3")}
    {letras("s3-amauta", "AMAUTA", 300, 230, VERDE)}
    <img id="s3-uns" src="assets/img/logo-unsaac.png" alt="UNSAAC" data-layout-allow-occlusion>
    {ico("s3-ok", P_CHECK, "left:800px;top:930px;width:180px;height:180px", "#3fdc7f")}
    {h3}
    <div class="flash" id="s3-fl"></div>""", f"""
      const cam = ["#s3-cam", "#s3-cam2"];
      tl.set(cam, {{ transformOrigin: "{ORIG[3]}" }}, 0);
      tl.fromTo(cam, {{ scale: 1.12, filter: "blur(10px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s3-fl", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, 0);
      {j3}
      // AMAUTA: sube detrás de una máscara mientras las letras se juntan
      tl.set("#s3-amauta", {{ opacity: 1 }}, {T_AMAUTA});
      tl.fromTo("#s3-amauta", {{ clipPath: "inset(100% 0 0 0)", y: 60 }}, {{ clipPath: "inset(0% 0 0 0)", y: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {T_AMAUTA});
      tl.fromTo("#s3-amauta .c", {{ x: (i, el, a) => (i - (a.length - 1) / 2) * 70 }}, {{ x: 0, duration: 0.5, ease: "expo.out", immediateRender: false }}, {T_AMAUTA});
      tl.to("#s3-amauta", {{ scale: 1.06, duration: {round(3.4 - T_AMAUTA - 0.5, 3)}, ease: "none" }}, {T_AMAUTA + 0.5});
      SALE(tl, "#s3-amauta", 3.42);
      PUNCH(tl, cam, "{ORIG[3]}", {snap(3.65)}, 1.2, true);
      tl.to(cam, {{ scale: 1.04, duration: 0.22, ease: "power2.out" }}, {snap(4.66)});
      PUNCH(tl, cam, "{ORIG[3]}", {snap(5.9)}, 1.1, false);
      DRAW(tl, "#s3-ok", {snap(5.9)}); OUT(tl, "#s3-ok", 6.2);
      tl.fromTo("#s3-uns", {{ opacity: 0, scale: 0.3, rotate: -25, y: 60 }}, {{ opacity: 1, scale: 1, rotate: 0, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }}, {snap(6.44)});
      {FL(3)}""")

# ---------------------------------------------------------------- S5 · T3
ESC = 5
T_EXCL = snap(2.9)
CHISPAS = "".join(f'<svg class="chispa" id="s5-ch{i}" viewBox="0 0 100 100" style="left:505px;top:440px"><path d="M50 0 L61 38 L100 50 L61 62 L50 100 L39 62 L0 50 L39 38 Z" fill="{c}"/></svg>'
                  for i, c in enumerate([AZUL, VERDE, ROJO, AMARILLO, "#822459", "#9AC63F", "#F57021", "#8F331E"]))
h5, j5 = frases("s5", [
    ("pop",   [("High Academy", 1, 0.02)], 1.17),
    ("slide", [("no", 0, 1.19), ("únicos,", 0, 1.39)], 2.28),
    ("drop",  [("pero", 0, 2.3), ("sí", 1, 2.65)], D[5]),
])
comp("s5", D[5], """
    #s5-logo { position: absolute; left: 190px; top: 130px; width: 700px; height: 694px; object-fit: contain; opacity: 0; z-index: 2; }
    #s5-excl { perspective: 900px; }""", f"""
    {cams(5, "s5")}
    <img id="s5-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-occlusion>
    {CHISPAS}
    {letras("s5-excl", "EXCLUSIVOS", 170, 135, MORADO)}
    {h5}
    <div class="flash" id="s5-fl"></div>""", f"""
      const cam = ["#s5-cam", "#s5-cam2"];
      tl.set(cam, {{ transformOrigin: "{ORIG[5]}" }}, 0);
      tl.fromTo(cam, {{ scale: 1.12, filter: "blur(10px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s5-fl", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }}, 0);
      {j5}
      // logo: gira y suelta chispas con los 8 colores de la estrella
      tl.fromTo("#s5-logo", {{ opacity: 0, scale: 0.3, rotate: -120 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 0.05);
      tl.to("#s5-logo", {{ rotate: 14, duration: 2.0, ease: "none" }}, 0.5);
      {"".join(f'tl.fromTo("#s5-ch{i}", {{ opacity: 1, x: 0, y: 0, scale: 0.4, rotate: 0 }}, {{ opacity: 0, x: {round(520 * __import__("math").cos(i * 0.785 + 0.3))}, y: {round(520 * __import__("math").sin(i * 0.785 + 0.3))}, scale: 1.1, rotate: 180, duration: 0.8, ease: "power3.out", immediateRender: false }}, 0.18);' for i in range(8))}
      tl.to("#s5-logo", {{ opacity: 0, scale: 1.15, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }}, 2.55);
      // EXCLUSIVOS: las letras se voltean desde el centro, al golpe de la música
      tl.set("#s5-excl", {{ opacity: 1 }}, {T_EXCL});
      tl.fromTo("#s5-excl .c", {{ rotateX: -95, opacity: 0, y: -30 }}, {{ rotateX: 0, opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)", stagger: {{ each: 0.03, from: "center" }}, immediateRender: false }}, {T_EXCL});
      tl.to("#s5-excl", {{ scale: 1.06, yoyo: true, repeat: 1, duration: 0.25, ease: "sine.inOut" }}, {round(T_EXCL + 0.51, 3)});
      PUNCH(tl, cam, "{ORIG[5]}", {T_EXCL}, 1.18, true);
      tl.to("#s5-fl", {{ opacity: 0.8, duration: 0.12, ease: "power2.in" }}, {round(D[5] - 0.12, 3)});""")

# ---------------------------------------------------------------- S6 · cierre del cliente
comp("s6", CIERRE, """
    #s6-img { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }""", """
    <img id="s6-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
    <div class="flash" id="s6-fl"></div>""", f"""
      tl.fromTo("#s6-img", {{ scale: 1.12, filter: "blur(14px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s6-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s6-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- index
FIN_VOZ = EDL["fin_voz"]
TOTAL = round(FIN_VOZ + CIERRE, 3)
AUDIO = "assets/audio/mezcla_v002.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 6))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Ciclo Verano 2027 (vídeo 2, v002)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_v002.py (EDL: ../../edl.json) -->
{scenes}
      <div id="s6" data-composition-id="s6" data-composition-src="compositions/s6.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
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
