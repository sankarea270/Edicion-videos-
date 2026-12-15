"""Genera las composiciones HyperFrames del vídeo 4 (reel «Encuentra tu propiedad»).
Estilo: referencias 2 y 3 de Pinterest (fondos editoriales de papel y negro, palabra fantasma gigante,
texto que se escribe letra a letra, palabras grandes que entran con desenfoque y quedan detrás de la persona)
con la tipografía del vídeo 2 (v006): Poppins; palabra clave grande en minúsculas con degradado verde y halo.
Uso: python3 construir.py (desde cualquier carpeta)."""
import json, pathlib, html, re

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

INK, GREEN, MINT = "#141414", "#1f8a45", "#3fd277"

FONTS = """
    @font-face { font-family: "Cormorant Garamond"; src: url("assets/fonts/CormorantGaramond-Italic.woff2") format("woff2"); font-weight: 300 700; font-style: italic; font-display: block; }
    @font-face { font-family: "Cormorant Garamond"; src: url("assets/fonts/CormorantGaramond-Roman.woff2") format("woff2"); font-weight: 300 700; font-style: normal; font-display: block; }"""

BASE = f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0e1a12; }}
    .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .cam video, .full video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    .layer {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .bg {{ position: absolute; inset: 0; background-size: cover; }}
    /* Tipografía del vídeo 2 (v006): Poppins 700 para la frase, Poppins 800 en minúsculas para la palabra clave */
    .big {{ position: absolute; left: 150px; width: 780px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 800;
      text-transform: lowercase; color: #fff; line-height: 1; letter-spacing: -0.03em; white-space: nowrap;
      text-shadow: 0 6px 30px rgba(0,0,0,.3); opacity: 0; }}
    .it {{ position: absolute; left: 150px; width: 780px; text-align: center; font-family: "Poppins", sans-serif; font-style: normal;
      font-weight: 700; color: #fff; line-height: 1.15; letter-spacing: -0.01em; white-space: nowrap;
      text-shadow: 0 3px 14px rgba(0,0,0,.45), 0 1px 3px rgba(0,0,0,.35); }}
    .it span {{ opacity: 0; font-size: .78em; }}
    .ink {{ color: #0f110f; text-shadow: none; }}
    .green, .mint {{ -webkit-background-clip: text; background-clip: text; color: transparent; -webkit-text-fill-color: transparent; text-shadow: none; }}
    .mint {{ background-image: linear-gradient(180deg, #8af5a6 0%, #3bd06a 46%, #15993f 100%); }}
    .green {{ background-image: linear-gradient(180deg, #45d873 0%, #22ad52 45%, #107a34 100%); }}
    .ghost {{ position: absolute; left: 0; width: 1080px; text-align: center; font-family: "Poppins", sans-serif; font-weight: 800; text-transform: lowercase; letter-spacing: -0.04em;
      color: rgba(20,20,20,.07); line-height: .85; white-space: nowrap; opacity: 0; }}
    .spark {{ position: absolute; font-family: "Cormorant Garamond", serif; font-size: 34px; letter-spacing: .35em; color: {INK}; opacity: 0; }}
    .rule {{ position: absolute; height: 2px; background: {INK}; transform-origin: 0 50%; opacity: .55; }}"""

JS_HELPERS = """
      // palabra clave del vídeo 2: entra desenfocada y queda con halo verde (degradado) o sombra (blanco)
      const GL = (b, on) => (el) => el.classList.contains("green") || el.classList.contains("mint")
        ? `blur(${b}px) drop-shadow(0px 0px ${on ? 20 : 0}px rgba(59,208,106,${on ? 0.45 : 0})) drop-shadow(0px 6px ${on ? 14 : 0}px rgba(0,0,0,${on ? 0.28 : 0}))`
        : `blur(${b}px)`;
      const IN = (tl, sel, t, extra = {}) => gsap.utils.toArray(sel).forEach((el) => tl.fromTo(el,
        { opacity: 0, scale: 0.82, y: 22, filter: GL(10, false)(el), transformOrigin: "50% 60%" },
        { opacity: 1, scale: 1, y: 0, filter: GL(0, true)(el), duration: 0.4, ease: "expo.out", immediateRender: false, ...extra }, t));
      const OUT = (tl, sel, t) => gsap.utils.toArray(sel).forEach((el) => tl.to(el, { opacity: 0, filter: GL(8, false)(el), duration: 0.2, ease: "power2.in" }, t));
      // escritura letra a letra (referencias 2 y 3)
      const TYPE = (tl, sel, t, dur) => {
        const s = document.querySelectorAll(sel + " span");
        tl.fromTo(s, { opacity: 0, y: 14, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.24, ease: "power3.out", stagger: dur / Math.max(1, s.length), immediateRender: false }, t);
      };
      const TOUT = (tl, sel, t) => tl.to(sel + " span", { opacity: 0, duration: 0.15, ease: "power2.in" }, t);"""


def typed(id_, text, cls="", extra=""):
    """Frase que se revela palabra a palabra (como los subtítulos del vídeo 2)."""
    words = text.split(" ")
    spans = "".join(f'<span style="display:inline-block;white-space:pre">{html.escape(w)}{" " if i < len(words) - 1 else ""}</span>' for i, w in enumerate(words))
    return f'<div class="it {cls}" id="{id_}" {extra}>{spans}</div>'


KBIG = 0.80


def comp(cid, dur, css, body, js):
    bigs = set(re.findall(r'class="big[^"]*" id="([^"]+)"', body))
    def esc(m):
        return m.group(0) if m.group(1) not in bigs else m.group(0).replace(m.group(2), f"font-size: {round(int(m.group(3)) * KBIG)}px")
    css = re.sub(r"#([\w-]+) \{\{? [^}]*?(font-size: (\d+)px)", esc, css)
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


def vid(id_, src, start, dur, extra=""):
    return (f'<video id="{id_}" class="clip" data-start="{start}" data-duration="{round(dur, 4)}" src="{src}" '
            f'data-hf-media-start-basis="local" muted playsinline {extra}></video>')


E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}
SIL = "data-track-index=\"1\" data-layout-allow-occlusion"

# ---------------------------------------------------------------- S1 · gancho (Plaza de Armas, plano abierto)
comp("s1", D[1], """
    #s1-q { top: 300px; font-size: 80px; }
    #s1-prop { top: 385px; font-size: 134px; }
    #s1-y { top: 330px; font-size: 76px; }
    #s1-aj { top: 420px; font-size: 200px; }""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", "assets/video/seg01_T1.mp4", 0, D[1], 'data-track-index="0"')}</div>
    <div class="layer shade" style="background: linear-gradient(180deg, rgba(8,14,10,.62) 0px, rgba(8,14,10,.5) 400px, rgba(8,14,10,0) 560px);"></div>
    <div class="layer" id="s1-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="big" id="s1-prop">propiedades</div>
      <div class="big" id="s1-aj">se ajusta</div>
    </div>
    <div class="cam" id="s1-cam2">{vid("s1-cut", "assets/video/seg01_T1_silueta.webm", 0, D[1], SIL)}</div>
    {typed("s1-q", "¿Cuántas", extra="data-layout-allow-overlap")}
    {typed("s1-y", "y ninguna", extra="data-layout-allow-overlap")}""", """
      tl.fromTo(["#s1-cam", "#s1-cam2"], { scale: 1.3, transformOrigin: "490px 760px" }, { scale: 1.42, duration: 2.85, ease: "none" }, 0);
      tl.to(["#s1-cam", "#s1-cam2"], { scale: 1.62, duration: 0.35, ease: "expo.out" }, 2.86);
      tl.to(["#s1-cam", "#s1-cam2"], { scale: 1.7, duration: 2.5, ease: "none" }, 3.21);
      TYPE(tl, "#s1-q", 0.0, 0.45);
      IN(tl, "#s1-prop", 0.62);
      TOUT(tl, "#s1-q", 2.7); OUT(tl, "#s1-prop", 2.7);
      TYPE(tl, "#s1-y", 2.89, 0.4);
      IN(tl, "#s1-aj", 3.52);""")

# ---------------------------------------------------------------- S2 · los problemas (papel editorial + negro)
comp("s2", D[2], f"""
    #s2-t1 {{ top: 300px; font-size: 64px; }}
    #s2-b1 {{ top: 370px; font-size: 130px; }}
    #s2-t2 {{ top: 300px; font-size: 64px; }}
    #s2-b2 {{ top: 370px; font-size: 150px; }}
    #s2-dark {{ background-image: url("assets/img/negro.png"); opacity: 0; z-index: 5; }}
    #s2-t3 {{ top: 780px; font-size: 66px; z-index: 6; }}
    #s2-b3 {{ top: 860px; font-size: 190px; z-index: 6; }}
    #s2-b4 {{ top: 1040px; font-size: 104px; z-index: 6; }}""", f"""
    <div class="cam" id="s2-cam">{vid("s2-v", "assets/video/seg02_T2.mp4", 0, D[2], 'data-track-index="0"')}</div>
    <div class="layer shade" style="background: linear-gradient(180deg, rgba(8,14,10,.68) 0px, rgba(8,14,10,.58) 400px, rgba(8,14,10,0) 530px);"></div>
    {typed("s2-t1", "Precios fuera de tu", extra="data-layout-allow-overlap")}
    {typed("s2-t2", "ubicaciones que no te", extra="data-layout-allow-overlap")}
    <div class="layer" id="s2-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="big mint" id="s2-b1">presupuesto,</div>
      <div class="big mint" id="s2-b2">convencen</div>
    </div>
    <div class="cam" id="s2-cam2">{vid("s2-cut", "assets/video/seg02_T2_silueta.webm", 0, 5.2, SIL)}</div>
    <div class="bg" id="s2-dark"></div>
    {typed("s2-t3", "y anuncios con", extra='style="z-index:6"')}
    <div class="big mint" id="s2-b3">poca</div>
    <div class="big" id="s2-b4">información.</div>""", """
      // fondo real de la toma (sin recorte sobre papel): la silueta solo sirve para que la palabra quede detrás de la cabeza
      tl.fromTo(["#s2-cam", "#s2-cam2"], { scale: 1.12, transformOrigin: "500px 1100px" }, { scale: 1.2, duration: 5.06, ease: "none" }, 0);
      TYPE(tl, "#s2-t1", 0.08, 1.5);
      IN(tl, "#s2-b1", 1.7);
      TOUT(tl, "#s2-t1", 2.8); OUT(tl, "#s2-b1", 2.8);
      TYPE(tl, "#s2-t2", 2.98, 1.1);
      IN(tl, "#s2-b2", 4.22);
      // corte a negro (referencia 2): «y anuncios con poca información»
      tl.set("#s2-dark", { opacity: 1 }, 5.06);
      TYPE(tl, "#s2-t3", 5.1, 0.55);
      IN(tl, "#s2-b3", 5.96);
      IN(tl, "#s2-b4", 6.3);""")

# ---------------------------------------------------------------- S3 · la solución (fuente de la Plaza)
comp("s3", D[3], """
    #s3-por { top: 300px; font-size: 70px; }
    #s3-card { position: absolute; left: 330px; top: 260px; width: 420px; height: 170px; background: #fff; border-radius: 26px;
      box-shadow: 0 20px 60px rgba(0,0,0,.3); opacity: 0; display: flex; align-items: center; justify-content: center; }
    #s3-card img { width: 330px; height: auto; }
    #s3-una { top: 250px; font-size: 62px; }
    #s3-sen { top: 320px; font-size: 175px; }
    #s3-en { top: 250px; font-size: 62px; }
    #s3-cus { top: 300px; font-size: 230px; }""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", "assets/video/seg03_T3.mp4", 0, D[3], 'data-track-index="0"')}</div>
    <div class="layer shade" style="background: linear-gradient(180deg, rgba(8,14,10,.55) 0px, rgba(8,14,10,.4) 330px, rgba(8,14,10,0) 480px);"></div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="big" id="s3-sen">sencilla</div>
      <div class="big" id="s3-cus">cusco</div>
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", "assets/video/seg03_T3_silueta.webm", 3.5, round(D[3] - 3.5, 4), SIL)}</div>
    {typed("s3-por", "Por eso creamos", extra="data-layout-allow-overlap")}
    <div id="s3-card"><img src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe"></div>
    {typed("s3-una", "una plataforma que hace más", extra="data-layout-allow-overlap")}
    {typed("s3-en", "en", extra="data-layout-allow-overlap")}""", """
      tl.fromTo(["#s3-cam", "#s3-cam2"], { scale: 1.04, transformOrigin: "430px 520px" }, { scale: 1.12, duration: 6.8, ease: "none" }, 0);
      TYPE(tl, "#s3-por", 0.1, 0.7);
      TOUT(tl, "#s3-por", 1.1);
      tl.fromTo("#s3-card", { opacity: 0, y: 30, scale: 0.92 }, { opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "back.out(1.6)" }, 1.22);
      tl.to("#s3-card", { opacity: 0, y: -20, duration: 0.25, ease: "power2.in" }, 2.2);
      TYPE(tl, "#s3-una", 2.32, 1.2);
      IN(tl, "#s3-sen", 3.7);
      TOUT(tl, "#s3-una", 5.6); OUT(tl, "#s3-sen", 5.6);
      TYPE(tl, "#s3-en", 5.8, 0.12);
      IN(tl, "#s3-cus", 6.0);""")

# ---------------------------------------------------------------- S4 · qué ofrece (locución sobre las tomas de la web, papel editorial)
CARD = dict(l=270, t=650, w=540, h=960)
comp("s4", D[4], f"""
    #s4-paper {{ background-image: url("assets/img/papel.png"); }}
    #s4-card {{ position: absolute; left: {CARD['l']}px; top: {CARD['t']}px; width: {CARD['w']}px; height: {CARD['h']}px; border-radius: 30px; overflow: hidden;
      box-shadow: 0 40px 90px rgba(40,30,10,.35), 0 6px 18px rgba(0,0,0,.18); opacity: 0; }}
    #s4-card video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; object-fit: cover; }}
    #s4-flash {{ position: absolute; inset: 0; background: #fff; opacity: 0; }}
    .s4-t {{ top: 285px; font-size: 62px; }}
    #s4-w1 {{ top: 360px; font-size: 100px; }}
    #s4-w2 {{ top: 455px; font-size: 100px; }}
    #s4-w3 {{ top: 550px; font-size: 100px; }}
    .chip {{ position: absolute; font-family: "Poppins", sans-serif; font-weight: 700; text-transform: lowercase; letter-spacing: -0.01em; font-size: 46px; line-height: 1; color: #fff;
      background: {GREEN}; border-radius: 999px; padding: 18px 34px 16px; opacity: 0; white-space: nowrap; box-shadow: 0 10px 26px rgba(31,138,69,.3); }}
    #s4-c1 {{ left: 190px; top: 375px; }}
    #s4-c2 {{ left: 470px; top: 375px; }}
    #s4-c3 {{ left: 270px; top: 485px; background: {INK}; box-shadow: 0 10px 26px rgba(0,0,0,.25); }}
    #s4-t3 {{ top: 250px; font-size: 58px; }}
    #s4-t3b {{ top: 315px; font-size: 58px; }}
    #s4-mapa {{ top: 385px; font-size: 220px; }}
    #s4-t5 {{ top: 270px; font-size: 62px; }}
    #s4-enc {{ top: 345px; font-size: 175px; }}
    #s4-sp {{ left: 150px; top: 1660px; }}
    #s4-rule {{ left: 660px; top: 1678px; width: 270px; }}""", f"""
    <div class="bg" id="s4-paper"></div>
    <div id="s4-card" data-layout-allow-occlusion>
      {vid("s4-b1", "assets/video/broll/b_listados.mp4", 0, 2.8, 'data-track-index="0"')}
      {vid("s4-b2", "assets/video/broll/b_portada_lento.mp4", 2.8, 3.62, 'data-track-index="0"')}
      {vid("s4-b3", "assets/video/broll/b_mapa_lento.mp4", 6.42, 4.03, 'data-track-index="0"')}
      {vid("s4-b4", "assets/video/broll/b_insights.mp4", 10.45, round(D[4] - 10.45, 4), 'data-track-index="0"')}
      <div id="s4-flash"></div>
    </div>
    <div class="spark" id="s4-sp" data-layout-allow-safe-zone>✦ ✦ ✦</div>
    <div class="rule" id="s4-rule" data-layout-allow-safe-zone></div>
    {typed("s4-t1", "Encuentra", "ink s4-t")}
    <div class="big ink" id="s4-w1">casas,</div>
    <div class="big green" id="s4-w2">departamentos</div>
    <div class="big ink" id="s4-w3">y terrenos</div>
    {typed("s4-t2", "filtrando por", "ink s4-t")}
    <div class="chip" id="s4-c1">precio</div>
    <div class="chip" id="s4-c2">ubicación</div>
    <div class="chip" id="s4-c3">características</div>
    {typed("s4-t3", "Además, puedes explorar", "ink")}
    {typed("s4-t3b", "las opciones directamente en el", "ink")}
    <div class="big green" id="s4-mapa">mapa</div>
    {typed("s4-t5", "y conocer mejor dónde se", "ink")}
    <div class="big ink" id="s4-enc">encuentra</div>""", """
      tl.fromTo("#s4-card", { opacity: 0, y: 160, rotation: 2 }, { opacity: 1, y: 0, rotation: 0, duration: 0.55, ease: "expo.out" }, 0);
      tl.to("#s4-card", { y: -18, duration: 11.9, ease: "none" }, 0.55);
      tl.fromTo("#s4-sp", { opacity: 0 }, { opacity: 0.8, duration: 0.5 }, 0.4);
      tl.fromTo("#s4-rule", { scaleX: 0 }, { scaleX: 1, duration: 0.6, ease: "power3.out" }, 0.4);
      [2.8, 6.42, 10.45].forEach((t) => tl.fromTo("#s4-flash", { opacity: 0.85 }, { opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, t));
      TYPE(tl, "#s4-t1", 0.02, 0.5);
      IN(tl, "#s4-w1", 0.64); IN(tl, "#s4-w2", 1.17); IN(tl, "#s4-w3", 2.08);
      TOUT(tl, "#s4-t1", 2.66); OUT(tl, ["#s4-w1", "#s4-w2", "#s4-w3"], 2.62);
      TYPE(tl, "#s4-t2", 2.82, 0.5);
      [["#s4-c1", 3.5], ["#s4-c2", 3.9], ["#s4-c3", 4.84]].forEach(([s, t]) =>
        tl.fromTo(s, { opacity: 0, scale: 0.6, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)", immediateRender: false }, t));
      TOUT(tl, "#s4-t2", 6.2); OUT(tl, ["#s4-c1", "#s4-c2", "#s4-c3"], 6.2);
      TYPE(tl, "#s4-t3", 6.42, 1.2);
      TYPE(tl, "#s4-t3b", 7.83, 1.4);
      IN(tl, "#s4-mapa", 9.57);
      TOUT(tl, "#s4-t3", 10.3); TOUT(tl, "#s4-t3b", 10.3); OUT(tl, "#s4-mapa", 10.3);
      TYPE(tl, "#s4-t5", 10.42, 0.8);
      IN(tl, "#s4-enc", 11.3);""")

# ---------------------------------------------------------------- S5 · asistente con IA (banco)
comp("s5", D[5], """
    #s5-y { top: 1130px; font-size: 70px; }
    #s5-ay { top: 1210px; font-size: 170px; }
    #s5-hb { opacity: 0; z-index: 4; }
    #s5-hb::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 45%, rgba(0,0,0,0) 70%); }
    #s5-as { top: 230px; font-size: 66px; z-index: 5; }
    #s5-ia1 { top: 310px; font-size: 150px; z-index: 5; }
    #s5-ia2 { top: 445px; font-size: 150px; z-index: 5; }
    #s5-seg { top: 1130px; font-size: 66px; }
    #s5-pref { top: 1205px; font-size: 120px; }""", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", "assets/video/seg05_T5.mp4", 0, D[5], 'data-track-index="0"')}</div>
    {typed("s5-y", "Y si necesitas")}
    <div class="big" id="s5-ay">ayuda,</div>
    <div class="layer full" id="s5-hb">{vid("s5-vb", "assets/video/broll/b_habby.mp4", 1.9, 2.0, 'data-track-index="2"')}</div>
    {typed("s5-as", "nuestro asistente con")}
    <div class="big" id="s5-ia1">inteligencia</div>
    <div class="big mint" id="s5-ia2">artificial</div>
    {typed("s5-seg", "según tus")}
    <div class="big" id="s5-pref">preferencias</div>""", """
      tl.fromTo("#s5-cam", { scale: 1.06, transformOrigin: "500px 560px" }, { scale: 1.12, duration: 1.9, ease: "none" }, 0);
      tl.set("#s5-cam", { scale: 1.18 }, 3.9);
      tl.to("#s5-cam", { scale: 1.24, duration: 3.07, ease: "none" }, 3.9);
      TYPE(tl, "#s5-y", 0.1, 0.5);
      IN(tl, "#s5-ay", 1.18);
      TOUT(tl, "#s5-y", 1.78); OUT(tl, "#s5-ay", 1.78);
      tl.fromTo("#s5-hb", { opacity: 0, scale: 1.1 }, { opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }, 1.9);
      TYPE(tl, "#s5-as", 1.95, 0.75);
      IN(tl, "#s5-ia1", 2.7); IN(tl, "#s5-ia2", 3.23);
      tl.to("#s5-hb", { opacity: 0, duration: 0.15 }, 3.86);
      TOUT(tl, "#s5-as", 3.75); OUT(tl, ["#s5-ia1", "#s5-ia2"], 3.75);
      TYPE(tl, "#s5-seg", 5.5, 0.35);
      IN(tl, "#s5-pref", 5.86);""")

# ---------------------------------------------------------------- S6 · llamada a la acción (banco, primer plano)
comp("s6", D[6], f"""
    #s6-deja {{ top: 1150px; font-size: 66px; }}
    #s6-cien {{ top: 1230px; font-size: 170px; }}
    #s6-anun {{ top: 1385px; font-size: 92px; }}
    #s6-ent {{ top: 150px; font-size: 66px; }}
    #s6-hab {{ top: 220px; font-size: 200px; }}
    #s6-tu {{ top: 150px; font-size: 66px; }}
    #s6-prop {{ top: 220px; font-size: 170px; }}
    #s6-wipe {{ position: absolute; inset: 0; background-image: url("assets/img/papel.png"); background-size: cover; z-index: 9; }}""", f"""
    <div class="cam" id="s6-cam">{vid("s6-v", "assets/video/seg06_T6.mp4", 0, D[6], 'data-track-index="0"')}</div>
    <div class="layer" id="s6-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="big" id="s6-hab">habita.pe</div>
      <div class="big mint" id="s6-prop">propiedad.</div>
    </div>
    <div class="cam" id="s6-cam2">{vid("s6-cut", "assets/video/seg06_T6_silueta.webm", 4.9, round(D[6] - 4.9, 4), SIL)}</div>
    {typed("s6-deja", "Deja de buscar entre")}
    <div class="big mint" id="s6-cien">cientos</div>
    <div class="big" id="s6-anun">de anuncios</div>
    {typed("s6-ent", "Entra a", extra="data-layout-allow-overlap")}
    {typed("s6-tu", "encuentra tu próxima", extra="data-layout-allow-overlap")}
    <div id="s6-wipe"></div>""", """
      tl.fromTo(["#s6-cam", "#s6-cam2"], { scale: 1.0, transformOrigin: "480px 520px" }, { scale: 1.07, duration: 8.5, ease: "none" }, 0);
      tl.fromTo("#s6-wipe", { y: 1940 }, { y: 1940, duration: 0.01 }, 0);
      TYPE(tl, "#s6-deja", 0.02, 0.85);
      IN(tl, "#s6-cien", 1.26);
      IN(tl, "#s6-anun", 1.95);
      TOUT(tl, "#s6-deja", 2.55); OUT(tl, ["#s6-cien", "#s6-anun"], 2.55);
      TYPE(tl, "#s6-ent", 4.78, 0.3);
      IN(tl, "#s6-hab", 5.3);
      TOUT(tl, "#s6-ent", 5.92); OUT(tl, "#s6-hab", 5.92);
      TYPE(tl, "#s6-tu", 6.02, 0.9);
      IN(tl, "#s6-prop", 7.4);
      // el papel editorial sube y da paso al cierre
      tl.to("#s6-wipe", { y: 0, duration: 0.35, ease: "power3.in" }, 8.15);""")

# ---------------------------------------------------------------- S7 · cierre (papel editorial)
comp("s7", 3.5, f"""
    #s7-paper {{ background-image: url("assets/img/papel.png"); }}
    #s7-ghost {{ top: 880px; font-size: 270px; }}
    #s7-logo {{ position: absolute; left: 310px; top: 400px; width: 460px; height: auto; opacity: 0; }}
    #s7-it {{ top: 680px; font-size: 76px; }}
    #s7-a {{ top: 790px; font-size: 126px; }}
    #s7-b {{ top: 905px; font-size: 126px; }}
    #s7-url {{ position: absolute; left: 150px; width: 780px; top: 1075px; text-align: center; font-family: "Poppins", sans-serif;
      font-weight: 500; font-size: 34px; letter-spacing: .5em; margin-right: -.5em; color: {INK}; opacity: 0; }}
    #s7-sp {{ left: 445px; top: 1150px; }}""", f"""
    <div class="bg" id="s7-paper"></div>
    <div class="ghost" id="s7-ghost" aria-hidden="true" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow data-layout-allow-safe-zone>habita</div>
    <img id="s7-logo" src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe">
    {typed("s7-it", "Encuentra tu", "ink")}
    <div class="big ink" id="s7-a">próxima</div>
    <div class="big green" id="s7-b">propiedad</div>
    <div id="s7-url">HABITA.PE</div>
    <div class="spark" id="s7-sp" data-layout-allow-safe-zone>✦ ✦ ✦</div>""", """
      tl.fromTo("#s7-ghost", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 0);
      tl.fromTo("#s7-ghost", { x: 20 }, { x: -20, duration: 3.5, ease: "none" }, 0);
      tl.fromTo("#s7-logo", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 0.1);
      TYPE(tl, "#s7-it", 0.35, 0.45);
      IN(tl, "#s7-a", 0.7); IN(tl, "#s7-b", 0.9);
      tl.fromTo("#s7-url", { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.6, ease: "power2.out" }, 1.1);
      tl.fromTo("#s7-sp", { opacity: 0 }, { opacity: 0.8, duration: 0.5 }, 1.3);""")

# ---------------------------------------------------------------- subtítulos (Poppins 700 como el vídeo 2, palabra a palabra) — solo donde no hay titular
CHUNKS = [("has visto en Internet", 1.52, 2.85), ("a lo que realmente buscas?", 4.06, 5.70),
          ("la búsqueda de propiedades", 17.40, 19.05), ("te ayuda a encontrar opciones", 36.02, 37.70),
          ("y encuentra lo que realmente necesitas.", 41.85, 43.90)]
body = "\n".join(f'    <div class="sub" data-t="{a},{b}">{t}</div>' for t, a, b in CHUNKS)
(C / "subtitulos.html").write_text(f"""<template>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .sub {{ position: absolute; left: 140px; width: 680px; top: 1150px; text-align: center; font-family: "Poppins", sans-serif;
      font-weight: 700; font-size: 52px; line-height: 1.2; letter-spacing: -0.01em; color: #fff;
      text-shadow: 0 3px 14px rgba(0,0,0,.45), 0 1px 3px rgba(0,0,0,.35); opacity: 0; }}
    .sub .w {{ display: inline-block; white-space: pre; }}
  </style>
  <div id="root" data-composition-id="subs" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      document.querySelectorAll(".sub").forEach((g) => {{
        const [a, b] = g.dataset.t.split(",").map(Number);
        g.innerHTML = g.textContent.split(" ").map((w, i, arr) => `<span class="w">${{w}}${{i < arr.length - 1 ? " " : ""}}</span>`).join("");
        tl.set(g, {{ opacity: 1 }}, a);
        tl.fromTo(g.querySelectorAll(".w"), {{ opacity: 0, y: 14, filter: "blur(6px)" }},
          {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.24, ease: "power3.out", stagger: 0.06, immediateRender: false }}, a);
        tl.to(g, {{ opacity: 0, duration: 0.12, ease: "power2.in" }}, b - 0.12);
      }});
      window.__timelines["subs"] = tl;
    }})();
  </script>
</template>
""")

# ---------------------------------------------------------------- index
END6 = round(START[6] + D[6], 4)
TOTAL = round(END6 + 3.5, 4)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 7))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — Encuentra tu propiedad</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0e1a12; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json) -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{END6}" data-duration="3.5" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <div id="subs" data-composition-id="subs" data-composition-src="compositions/subtitulos.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-width="1080" data-height="1920" style="z-index:10"></div>
      <!-- Voz (T1–T6 limpia con FFmpeg) + efectos sintetizados, mezclados con limitador -->
      <audio id="audio" class="clip" src="assets/audio/mezcla_voz_sfx.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
print("ok", TOTAL, START)
