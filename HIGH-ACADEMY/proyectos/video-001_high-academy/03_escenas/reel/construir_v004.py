"""High Academy · vídeo 1 «Ciclo Verano 2027», versión v003. Genera compositions/ e index.html.

v003: «piensa pe chato» hasta «¡estudia, sonso!» y el meme 2 cambiado por «¿de serio? jajaja».
v002 (pedido del usuario): sin pausas largas entre tomas (cada toma recortada a su voz, montar_edl.py) y meme peruano
del usuario tras «de la química», sin el texto de arriba ni la marca de TikTok. Tiempos de palabras realineados a la voz.

Tono (referencias ref01 y ref02 del usuario, HIGH-ACADEMY/REFERENCIAS): vídeo casual y divertido, protagonista de pie
a plano entero, subtítulos blancos a la altura del ombligo, palabras grandes detrás de la cabeza (siluetas rembg),
logo detrás de la cabeza al decir «High Academy», momentos tipo meme con zoom de golpe y sonidos de comedia.
Sin saturar: un titular detrás de la cabeza por toma como mucho y subtítulos cortos.
El color de las tomas no se toca. Datos: solo lo que dice la voz y la imagen de cierre del cliente.

Montaje: las 4 tomas completas en orden T1 → T2 → T3 → T4 (5,5 + 6 + 6 + 6,5 s = 24 s) + cierre 3,5 s.
Palabras: ../../01_transcripcion/palabras_montaje.json (tiempos de montaje).
"""
import pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

AZUL, VERDE, ROJO, AMARILLO, MORADO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E", "#610074"
import json as _json
EDL = _json.loads((R.parent.parent / "edl.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}
SIL = {1: 0.0, 3: 3.25, 4: 0.25, 7: 3.85}        # inicio local de cada silueta (generar_siluetas.py)
SIL_D = {n: round(SEG[n][2] - SIL[n], 3) for n in SIL}
CIERRE = 6.0   # v004: el cliente pide 6 s de cierre

FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w}-normal.woff2") format("woff2"); font-weight: {w}; font-style: normal; font-display: block; }}'
    for w in (400, 600, 800, 900))

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #f4f4f4; font-family: "Poppins", sans-serif; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    /* palabra grande detrás de la cabeza */
    .tras { position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; opacity: 0; text-shadow: 0 10px 30px rgba(0,0,0,.18); }
    .tras .c { display: inline-block; }
    /* subtítulo a la altura del ombligo */
    .sub { position: absolute; left: 60px; width: 960px; top: 1150px; text-align: center; color: #fff; font-weight: 800; font-size: 74px;
      line-height: 1.05; letter-spacing: -0.01em; opacity: 0;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55); }
    .sub b { color: """ + AMARILLO + """; font-weight: 900; }
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }
    .barra { position: absolute; left: 0; width: 1080px; height: 0; background: #000; z-index: 25; }
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 12px rgba(0,0,0,.35)); z-index: 12; }
    .ico path, .ico circle, .ico rect, .ico polyline { fill: none; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }
    .sticker { position: absolute; z-index: 14; padding: 14px 34px 18px; border-radius: 18px; font-weight: 900; white-space: nowrap; opacity: 0;
      box-shadow: 0 12px 0 rgba(0,0,0,.85); border: 6px solid #111; }"""

JS = """
      // entrada de cada toma: zoom que se asienta con un destello corto
      const ENTER = (tl, cams, fl, s0) => {
        tl.fromTo(cams, { scale: s0 + 0.10, filter: "blur(10px)" }, { scale: s0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(fl, { opacity: 0.6 }, { opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }, 0); };
      // subtítulo: entra con un pequeño salto y sale rápido
      const SUB = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.82, y: 18 }, { opacity: 1, scale: 1, y: 0, duration: 0.18, ease: "back.out(2.2)", immediateRender: false }, a);
        tl.to(sel, { opacity: 0, scale: 0.94, duration: 0.1, ease: "power2.in" }, b - 0.1); };
      // palabra detrás de la cabeza: letras que caen y rebotan
      const TRAS = (tl, sel, a, b) => {
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: -120, scale: 1.4 }, { opacity: 1, y: 0, scale: 1, duration: 0.42, ease: "back.out(1.8)", stagger: 0.035, immediateRender: false }, a);
        tl.to(sel, { opacity: 0, scale: 1.08, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }, b - 0.2); };
      // golpe de zoom tipo meme sobre la cara, con temblor
      const MEME = (tl, cams, origin, a, s0, s1, d) => {
        tl.set(cams, { transformOrigin: origin }, a);
        tl.to(cams, { scale: s1, duration: 0.12, ease: "expo.out" }, a);
        tl.to(cams, { x: "+=14", yoyo: true, repeat: 5, duration: 0.04, ease: "none" }, a + 0.12);
        tl.to(cams, { scale: s0, x: 0, duration: 0.25, ease: "power3.inOut" }, a + d); };
      const DRAW = (tl, sel, t) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 900, strokeDashoffset: 900 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.06, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.6, rotate: -12 }, { scale: 1, rotate: 0, duration: 0.45, ease: "back.out(2)", immediateRender: false }, t); };
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.8, duration: 0.15, ease: "power2.in" }, t);"""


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


P_GRUPO = ('<circle class="dr" cx="100" cy="62" r="24"/><path class="dr" d="M58 150 C58 116 76 100 100 100 C124 100 142 116 142 150"/>'
           '<circle class="dr" cx="44" cy="86" r="17"/><path class="dr" d="M14 160 C14 134 26 120 44 120"/>'
           '<circle class="dr" cx="156" cy="86" r="17"/><path class="dr" d="M186 160 C186 134 174 120 156 120"/>')
P_BIRRETE = ('<path class="dr" d="M100 40 L188 80 L100 120 L12 80 Z"/><path class="dr" d="M52 98 L52 140 C70 160 130 160 148 140 L148 98"/>'
             '<path class="dr" d="M176 86 L176 140"/>')
P_MATRAZ = ('<path class="dr" d="M78 24 L122 24 M86 24 L86 82 L34 166 C28 176 34 184 46 184 L154 184 C166 184 172 176 166 166 L114 82 L114 24"/>'
            '<path class="dr" d="M56 136 L144 136"/><circle class="dr" cx="92" cy="158" r="6"/><circle class="dr" cx="118" cy="150" r="8"/>')
P_SUBE = '<polyline class="dr" points="20,170 70,120 104,146 176,62"/><path class="dr" d="M128 62 L176 62 L176 110"/>'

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


# ---------------------------------------------------------------- S2 · meme «Piensa pe, chato, piensa. ¡Estudia, sonso!» (tras «UNSAAC»)
meme(2, 804)   # 572×426 → 1080×804

# ---------------------------------------------------------------- S5 · meme «¿De serio? jajajaja» (tras «de la química»)
meme(5, 852)   # 730×576 → 1080×852

# ---------------------------------------------------------------- S1 · T1 «Este verano 2027. Asegura tu ingreso a la UNSAAC.»
comp("s1", D[1], """
    #s1-uns { position: absolute; left: 375px; top: 90px; width: 330px; height: 436px; object-fit: contain; opacity: 0; z-index: 2; }""", f"""
    {cams(1, "s1")}
    {tras("s1-2027", "2027", 300, 380, MORADO)}
    <img id="s1-uns" src="assets/img/logo-unsaac.png" alt="UNSAAC" data-layout-allow-occlusion>
    {sub("s1-a", "Este <b>verano</b>")}
    {sub("s1-b", "asegura tu <b>ingreso</b>")}
    {sub("s1-c", "a la <b>UNSAAC</b>")}
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.0, transformOrigin: "540px 700px" }}, {{ scale: 1.06, duration: {D[1]}, ease: "none" }}, 0);
      SUB(tl, "#s1-a", 0.04, 0.66);
      TRAS(tl, "#s1-2027", 0.66, 1.52);
      SUB(tl, "#s1-b", 1.52, 2.6);
      SUB(tl, "#s1-c", 2.6, {D[1]});
      tl.fromTo("#s1-uns", {{ opacity: 0, scale: 0.4, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.42, ease: "back.out(1.7)", immediateRender: false }}, 2.76);
      tl.to("#s1-uns", {{ scale: 1.05, duration: {round(D[1] - 3.18, 3)}, ease: "none" }}, 3.18);
      {FL(1)}""")

# ---------------------------------------------------------------- S2 · T2 «Con grupos reducidos, profes con alto nivel académico y material actualizado.»
comp("s3", D[3], "", f"""
    {cams(3, "s3")}
    {tras("s3-mat", "MATERIAL", 320, 180, AZUL)}
    {tras("s3-act", "ACTUALIZADO", 500, 128, VERDE)}
    {ico("s3-i1", P_GRUPO, "left:780px;top:960px;width:190px;height:190px", "#fff")}
    {ico("s3-i2", P_BIRRETE, "left:110px;top:960px;width:190px;height:190px", "#fff")}
    {sub("s3-a", "con grupos <b>reducidos</b>")}
    {sub("s3-b", "profes con <b>alto nivel</b><br>académico")}
    {sub("s3-c", "y material actualizado")}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", 1.0);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.06, transformOrigin: "600px 600px", duration: {D[3] - 0.3}, ease: "none" }}, 0.3);
      SUB(tl, "#s3-a", 0.04, 1.72); DRAW(tl, "#s3-i1", 0.7); OUT(tl, "#s3-i1", 1.6);
      SUB(tl, "#s3-b", 1.73, 3.42); DRAW(tl, "#s3-i2", 2.25); OUT(tl, "#s3-i2", 3.3);
      SUB(tl, "#s3-c", 3.43, {D[3]});
      TRAS(tl, "#s3-mat", 3.43, {D[3]}); TRAS(tl, "#s3-act", 4.05, {D[3]});
      {FL(3)}""")

# ---------------------------------------------------------------- S3 · T3 «Soy el Tony Montana de la química» (golpe de zoom antes del meme)
comp("s4", D[4], "", f"""
    {cams(4, "s4")}
    {tras("s4-tony", "TONY", 250, 330, ROJO)}
    {tras("s4-mont", "MONTANA", 520, 200, "#111")}
    <div class="barra" id="s4-b1" style="top:0"></div><div class="barra" id="s4-b2" style="bottom:0"></div>
    {ico("s4-mz", P_MATRAZ, "left:790px;top:930px;width:200px;height:200px", AMARILLO)}
    {sub("s4-a", "soy el")}
    {sub("s4-b", "de la <b>química</b>")}
    <div class="flash" id="s4-fl"></div>""", f"""
      ENTER(tl, ["#s4-cam", "#s4-cam2"], "#s4-fl", 1.0);
      SUB(tl, "#s4-a", 0.04, 0.44);
      MEME(tl, ["#s4-cam", "#s4-cam2"], "540px 560px", 0.44, 1.0, 1.3, 0.8);
      tl.fromTo(["#s4-b1", "#s4-b2"], {{ height: 0 }}, {{ height: 150, duration: 0.18, ease: "power3.out", immediateRender: false }}, 0.44);
      tl.to(["#s4-b1", "#s4-b2"], {{ height: 0, duration: 0.2, ease: "power3.in" }}, 1.2);
      TRAS(tl, "#s4-tony", 0.46, 1.27); TRAS(tl, "#s4-mont", 0.94, 1.27);
      SUB(tl, "#s4-b", 1.25, {D[4]}); DRAW(tl, "#s4-mz", 1.45);
      tl.to(["#s4-cam", "#s4-cam2"], {{ scale: 1.12, duration: 0.6, ease: "power2.in" }}, {round(D[4] - 0.6, 3)});""")

# ---------------------------------------------------------------- S5 · T3 «y conmigo elevarás tu nivel.»
comp("s6", D[6], "", f"""
    {cams(6, "s6")}
    {ico("s6-up", P_SUBE, "left:780px;top:930px;width:220px;height:220px", "#3fdc7f")}
    {sub("s6-a", "y conmigo")}
    {sub("s6-b", "elevarás tu <b>nivel</b>")}
    <div class="flash" id="s6-fl"></div>""", f"""
      ENTER(tl, ["#s6-cam", "#s6-cam2"], "#s6-fl", 1.0);
      SUB(tl, "#s6-a", 0.03, 0.69);
      SUB(tl, "#s6-b", 0.69, {D[6]}); DRAW(tl, "#s6-up", 1.2);
      tl.fromTo("#s6-up", {{ y: 0 }}, {{ y: -40, duration: 0.8, ease: "power1.out", immediateRender: false }}, 1.6);
      tl.to(["#s6-cam", "#s6-cam2"], {{ scale: 1.08, transformOrigin: "540px 650px", duration: {round(D[6] - 0.3, 3)}, ease: "power1.inOut" }}, 0.3);
      {FL(6)}""")

# ---------------------------------------------------------------- S6 · T4 «¡No lo dudes más! Ven y únete a la academia más exclusiva del Cusco, High Academy.»
comp("s7", D[7], f"""
    #s7-st {{ left: 120px; top: 1080px; font-size: 76px; background: {AMARILLO}; color: #111; transform: rotate(-5deg); }}
    #s7-logo {{ position: absolute; left: 190px; top: 150px; width: 700px; height: 694px; object-fit: contain; opacity: 0; z-index: 2; }}""", f"""
    {cams(7, "s7")}
    <img id="s7-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-occlusion>
    <div class="sticker" id="s7-st">¡NO LO DUDES MÁS!</div>
    {sub("s7-a", "ven y <b>únete</b>")}
    {sub("s7-b", "a la academia<br>más <b>exclusiva</b>")}
    {sub("s7-c", "del <b>Cusco</b>")}
    {sub("s7-d", "<b>High Academy</b>")}
    <div class="flash" id="s7-fl"></div>""", f"""
      ENTER(tl, ["#s7-cam", "#s7-cam2"], "#s7-fl", 1.0);
      tl.fromTo("#s7-st", {{ opacity: 0, scale: 2.4, rotate: -16 }}, {{ opacity: 1, scale: 1, rotate: -5, duration: 0.22, ease: "expo.out", immediateRender: false }}, 0.05);
      MEME(tl, ["#s7-cam", "#s7-cam2"], "520px 600px", 1.0, 1.0, 1.22, 0.5);
      tl.to("#s7-st", {{ opacity: 0, y: 40, duration: 0.15, ease: "power2.in" }}, 1.45);
      SUB(tl, "#s7-a", 1.6, 2.48);
      SUB(tl, "#s7-b", 2.48, 3.51);
      SUB(tl, "#s7-c", 3.51, 4.03);
      SUB(tl, "#s7-d", 4.03, {D[7]});
      tl.fromTo("#s7-logo", {{ opacity: 0, scale: 0.3, rotate: -90 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 3.95);
      tl.to("#s7-logo", {{ rotate: 10, duration: {round(D[7] - 4.4, 3)}, ease: "none" }}, 4.4);
      tl.to(["#s7-cam", "#s7-cam2"], {{ scale: 1.07, transformOrigin: "520px 640px", duration: 1.6, ease: "power1.inOut" }}, 3.0);
      tl.to("#s7-fl", {{ opacity: 0.8, duration: 0.12, ease: "power2.in" }}, {round(D[7] - 0.12, 3)});""")

# ---------------------------------------------------------------- S7 · cierre del cliente
comp("s8", CIERRE, """
    #s8-img { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }""", """
    <img id="s8-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
    <div class="flash" id="s8-fl"></div>""", f"""
      tl.fromTo("#s8-img", {{ scale: 1.12, filter: "blur(14px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s8-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s8-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- index
FIN_VOZ = EDL["fin_voz"]
TOTAL = round(FIN_VOZ + CIERRE, 3)
AUDIO = "assets/audio/mezcla_v004.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 8))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Ciclo Verano 2027 (vídeo 1, v003)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_v003.py (EDL: ../../edl.json) -->
{scenes}
      <div id="s8" data-composition-id="s8" data-composition-src="compositions/s8.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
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
