"""Genera las composiciones HyperFrames del vídeo 3 (reel plan de referidos)."""
import json, pathlib

R = pathlib.Path("/home/user/Edicion-videos-/proyectos/video-003_material-v3/03_escenas/reel")
C = R / "compositions"
C.mkdir(exist_ok=True)

FONTS = """
    @font-face { font-family: "Anton"; src: url("assets/fonts/Anton-Regular.woff2") format("woff2"); font-weight: 400; font-style: normal; font-display: block; }
    @font-face { font-family: "Cormorant Garamond"; src: url("assets/fonts/CormorantGaramond-Italic.woff2") format("woff2"); font-weight: 300 700; font-style: italic; font-display: block; }
    @font-face { font-family: "Cormorant Garamond"; src: url("assets/fonts/CormorantGaramond-Roman.woff2") format("woff2"); font-weight: 300 700; font-style: normal; font-display: block; }"""

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #0e1a12; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video, .full video, video.full { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    /* Tipografía de la referencia 4: Anton (titular) + Cormorant Garamond Italic (conectores) */
    .big { position: absolute; left: 150px; width: 780px; text-align: center; font-family: "Anton", sans-serif; font-weight: 400;
      text-transform: uppercase; color: #fff; line-height: .9; letter-spacing: .005em; white-space: nowrap;
      text-shadow: 0 10px 40px rgba(0,0,0,.25); opacity: 0; }
    .it { position: absolute; font-family: "Cormorant Garamond", serif; font-style: italic; font-weight: 600; color: #fff;
      line-height: 1; letter-spacing: -0.005em; white-space: nowrap; text-shadow: 0 2px 16px rgba(0,0,0,.5); opacity: 0; }
    .photo-fill { background-size: cover; background-position: 50% 55%; -webkit-background-clip: text; background-clip: text;
      color: transparent; -webkit-text-fill-color: transparent; text-shadow: none; filter: drop-shadow(0 10px 30px rgba(0,0,0,.3)); }"""

JS_HELPERS = """
      const IN = (tl, sel, t, extra = {}) => tl.fromTo(sel, { opacity: 0, scale: 1.15, filter: "blur(10px)" },
        { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: false, ...extra }, t);
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.96, duration: 0.2, ease: "power3.in" }, t);
      const IT = (tl, sel, t) => tl.fromTo(sel, { opacity: 0, y: 12 }, { opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }, t);"""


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
    return f'<video id="{id_}" class="clip" data-start="{start}" data-duration="{dur}" src="{src}" data-hf-media-start-basis="local" muted playsinline {extra}></video>'


E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}

# ---------------------------------------------------------------- S1 · gancho
comp("s1", D[1], """
    #s1-it { left: 150px; width: 780px; top: 318px; text-align: center; font-size: 76px; text-shadow: 0 2px 18px rgba(0,0,0,.7), 0 1px 4px rgba(0,0,0,.6); }
    #s1-ganar { top: 396px; font-size: 200px; }
    #s1-dinero { top: 580px; font-size: 200px; }
    #s1-broll { opacity: 0; z-index: 6; }
    #s1-broll::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.05) 0%, rgba(0,0,0,.35) 40%, rgba(0,0,0,.35) 60%, rgba(0,0,0,.1) 100%); }
    #s1-su { left: 180px; top: 560px; font-size: 80px; z-index: 8; }
    #s1-prop { top: 620px; font-size: 126px; z-index: 7; }""", f"""
    <div class="cam" id="s1-cam">
      {vid("s1-v", "assets/video/seg01_T1.mp4", 0, D[1], 'data-track-index="0"')}
      </div>
    <div class="layer" id="s1-behind" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="big" id="s1-ganar">Ganar</div>
        <div class="big" id="s1-dinero">dinero</div>
    </div>
    <div class="cam" id="s1-cam2">{vid("s1-cut", "assets/video/seg01_T1_silueta.webm", 0.55, round(2.45-0.55, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="it" id="s1-it" data-layout-allow-overlap>¿Sabías que puedes</div>
    <div class="layer full" id="s1-broll">{vid("s1-vb", "assets/video/broll/b_listados.mp4", 3.40, round(D[1]-3.40, 4), 'data-track-index="2"')}</div>
    <div class="it" id="s1-su" data-layout-allow-overlap>vender su</div>
    <div class="big" id="s1-prop">propiedad?</div>""", """
      // Cámara: arranca cerca de la cara (miniatura) y se acerca despacio
      tl.fromTo(["#s1-cam", "#s1-cam2"], { scale: 1.22, transformOrigin: "540px 560px" }, { scale: 1.3, duration: 3.4, ease: "none" }, 0);
      IT(tl, "#s1-it", 0.0);
      IN(tl, "#s1-ganar", 0.86);
      IN(tl, "#s1-dinero", 1.16);
      OUT(tl, ["#s1-it", "#s1-ganar", "#s1-dinero"], 2.22);
      // «vender su propiedad?» sobre la plataforma real (listado de propiedades)
      tl.fromTo("#s1-broll", { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" }, 3.40);
      IT(tl, "#s1-su", 3.44);
      IN(tl, "#s1-prop", 3.80);""")

# ---------------------------------------------------------------- S2 · amigo, vecino, familiar
comp("s2", D[2], """
    .s2-w { left: 150px; width: 640px; text-align: left; top: 930px; font-size: 165px; }
    #s2-familiar { font-size: 135px; top: 960px; }
    .s2-c { left: 156px; top: 880px; font-size: 76px; z-index: 3; }
    #s2-casa { top: 318px; font-size: 230px; background-image: url("assets/img/casa-moderna-en-venta-en-san-sebastin-cu.jpg"); }
    #s2-o2 { left: 200px; top: 318px; font-size: 80px; }
    #s2-terreno { top: 360px; font-size: 160px; }
    #s2-una { left: 170px; top: 360px; font-size: 76px; }
    #s2-oport { top: 410px; font-size: 106px; }""", f"""
    <div class="cam" id="s2-cam">
      {vid("s2-v", "assets/video/seg02_T2.mp4", 0, D[2], 'data-track-index="0"')}
      </div>
    <div class="layer" id="s2-behind" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="it" id="s2-una">una</div>
        <div class="big" id="s2-oport">oportunidad</div>
    </div>
    <div class="cam" id="s2-cam2">{vid("s2-cut", "assets/video/seg02_T2_silueta.webm", 4.75, round(D[2]-4.75, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="it s2-c" id="s2-ese" data-layout-allow-overlap>ese</div>
    <div class="big s2-w" id="s2-amigo">amigo,</div>
    <div class="big s2-w" id="s2-vecino">vecino</div>
    <div class="it s2-c" id="s2-o" data-layout-allow-overlap>o</div>
    <div class="big s2-w" id="s2-familiar">familiar</div>
    <div class="big photo-fill" id="s2-casa">casa</div>
    <div class="it" id="s2-o2" data-layout-allow-overlap>o</div>
    <div class="big" id="s2-terreno">terreno</div>""", """
      tl.fromTo(["#s2-cam", "#s2-cam2"], { scale: 1.0, transformOrigin: "540px 620px" }, { scale: 1.05, duration: 4.7, ease: "none" }, 0);
      // amigo → vecino → familiar: una palabra cada vez, en la palabra exacta
      IT(tl, "#s2-ese", 0.45); IN(tl, "#s2-amigo", 0.66);
      tl.set(["#s2-ese", "#s2-amigo"], { opacity: 0 }, 1.20);
      IN(tl, "#s2-vecino", 1.20);
      tl.set("#s2-vecino", { opacity: 0 }, 1.64);
      IT(tl, "#s2-o", 1.64); IN(tl, "#s2-familiar", 1.70);
      OUT(tl, ["#s2-o", "#s2-familiar"], 2.40);
      // casa (rellena con una casa publicada en habita.pe) → o terreno
      IN(tl, "#s2-casa", 3.17);
      tl.set("#s2-casa", { opacity: 0 }, 3.50);
      IT(tl, "#s2-o2", 3.48); IN(tl, "#s2-terreno", 3.56);
      OUT(tl, ["#s2-o2", "#s2-terreno"], 4.22);
      // «una oportunidad»: punch-in y titular detrás de ella
      tl.set(["#s2-cam", "#s2-cam2"], { scale: 1.14, transformOrigin: "540px 600px" }, 4.74);
      tl.to(["#s2-cam", "#s2-cam2"], { scale: 1.18, duration: 1.5, ease: "none" }, 4.74);
      IT(tl, "#s2-una", 4.74); IN(tl, "#s2-oport", 4.88);""")

# ---------------------------------------------------------------- S3 · plan de referidos
comp("s3", D[3], """
    #s3-logo { position: absolute; left: 330px; top: 318px; width: 420px; height: 150px; background: #fff; border-radius: 26px;
      box-shadow: 0 18px 50px rgba(0,0,0,.22); opacity: 0; }
    #s3-logo img { position: absolute; left: 40px; top: 22px; width: 340px; height: auto; }
    #s3-nuestro { left: 180px; top: 318px; font-size: 80px; }
    #s3-plan { top: 370px; font-size: 140px; }
    #s3-ref { top: 494px; font-size: 140px; }""", f"""
    <div class="cam" id="s3-cam">
      {vid("s3-v", "assets/video/seg03_T3.mp4", 0, D[3], 'data-track-index="0"')}
      </div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="it" id="s3-nuestro">nuestro</div>
        <div class="big" id="s3-plan">plan de</div>
        <div class="big" id="s3-ref">referidos</div>
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", "assets/video/seg03_T3_silueta.webm", 1.95, round(D[3]-1.95, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div id="s3-logo"><img src="assets/img/logo-habita-2x.png" alt="Habita.pe"></div>""", """
      tl.fromTo(["#s3-cam", "#s3-cam2"], { scale: 1.04, transformOrigin: "540px 700px" }, { scale: 1.1, duration: D3, ease: "none" }, 0);
      // «en Habita.pe»: tarjeta blanca con el logo oficial
      tl.fromTo("#s3-logo", { opacity: 0, y: -30, scale: 0.94 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "expo.out" }, 0.56);
      tl.to("#s3-logo", { opacity: 0, y: -20, duration: 0.2, ease: "power3.in" }, 1.62);
      IT(tl, "#s3-nuestro", 1.66);
      IN(tl, "#s3-plan", 2.10);
      IN(tl, "#s3-ref", 2.43);""".replace("D3", str(D[3])))

# ---------------------------------------------------------------- S4 · cómo funciona (tarjeta)
comp("s4", D[4], """
    #s4-broll { opacity: 0; }
    #s4-card { position: absolute; left: 120px; top: 850px; width: 660px; background: rgba(227,242,232,.95); border-radius: 22px;
      box-shadow: 0 24px 70px rgba(0,0,0,.28); overflow: hidden; opacity: 0; }
    #s4-head { background: #cde8d6; padding: 30px 40px 24px; text-align: center; font-family: "Cormorant Garamond", serif; font-weight: 600;
      font-size: 44px; letter-spacing: .12em; color: #0e3b22; }
    .s4-row { display: flex; align-items: baseline; gap: 22px; padding: 22px 36px; border-top: 2px solid rgba(14,59,34,.12);
      font-family: "Cormorant Garamond", serif; font-weight: 600; font-size: 42px; line-height: 1.1; color: #0e3b22; opacity: 0; }
    .s4-row b { font-family: "Anton", sans-serif; font-weight: 400; font-size: 58px; color: #137a37; letter-spacing: .01em; }
    .s4-row i { font-style: italic; }""", f"""
    <div class="cam" id="s4-cam">
      {vid("s4-v", "assets/video/seg04_T4.mp4", 0, D[4], 'data-track-index="0"')}
    </div>
    <div class="layer full" id="s4-broll">{vid("s4-vb", "assets/video/broll/b_crm.mp4", 3.0, round(D[4]-3.0, 4), 'data-track-index="2"')}</div>
    <div id="s4-card">
      <div id="s4-head">PLAN DE REFERIDOS</div>
      <div class="s4-row" id="s4-r1"><b>01</b><span>Conéctanos con el propietario <i>interesado en vender</i></span></div>
      <div class="s4-row" id="s4-r2"><b>02</b><span>Nosotros nos encargamos <i>de todo el proceso</i></span></div>
    </div>""", f"""
      tl.fromTo("#s4-cam", {{ scale: 1.06, transformOrigin: "540px 700px" }}, {{ scale: 1.1, duration: 3.0, ease: "none" }}, 0);
      // tarjeta del plan (estilo tarjeta de la referencia)
      tl.fromTo("#s4-card", {{ opacity: 0, y: 120 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }}, 0.45);
      tl.fromTo("#s4-r1", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, 0.62);
      // «nosotros nos encargamos de todo el proceso»: la plataforma real (gestión de clientes)
      tl.fromTo("#s4-broll", {{ opacity: 0, scale: 1.08 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }}, 3.0);
      tl.to("#s4-r1", {{ opacity: 0.45, duration: 0.25 }}, 3.0);
      tl.fromTo("#s4-r2", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out" }}, 3.03);
      tl.to("#s4-card", {{ opacity: 0, y: 80, duration: 0.25, ease: "power3.in" }}, {round(D[4]-0.28, 3)});""")

# ---------------------------------------------------------------- S5 · comisión
comp("s5", D[5], """
    #s5-broll { opacity: 0; }
    #s5-broll::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.1), rgba(0,0,0,.4) 45%, rgba(0,0,0,.4) 60%, rgba(0,0,0,.1)); }
    #s5-conc { left: 200px; top: 560px; font-size: 80px; z-index: 8; }
    #s5-venta { top: 620px; font-size: 200px; z-index: 7; }
    #s5-una { left: 190px; top: 318px; font-size: 80px; }
    #s5-com { top: 370px; font-size: 150px; }""", f"""
    <div class="cam" id="s5-cam">
      {vid("s5-v", "assets/video/seg05_T5.mp4", 0, D[5], 'data-track-index="0"')}
      </div>
    <div class="layer" id="s5-behind" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="it" id="s5-una">una</div>
        <div class="big" id="s5-com">comisión</div>
    </div>
    <div class="cam" id="s5-cam2">{vid("s5-cut", "assets/video/seg05_T5_silueta.webm", 3.15, round(D[5]-3.15, 4), 'data-track-index="1" data-layout-allow-occlusion')}</div>
    <div class="layer full" id="s5-broll">{vid("s5-vb", "assets/video/broll/b_dashboard.mp4", 1.22, 1.26, 'data-track-index="2"')}</div>
    <div class="it" id="s5-conc" data-layout-allow-overlap>concretamos la</div>
    <div class="big" id="s5-venta">venta</div>""", """
      tl.fromTo(["#s5-cam", "#s5-cam2"], { scale: 1.04, transformOrigin: "540px 680px" }, { scale: 1.08, duration: 2.4, ease: "none" }, 0);
      // «concretamos la venta» sobre el panel real de la plataforma
      tl.fromTo("#s5-broll", { opacity: 0, scale: 1.08 }, { opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" }, 1.22);
      IT(tl, "#s5-conc", 1.26);
      IN(tl, "#s5-venta", 2.07);
      tl.set(["#s5-broll", "#s5-conc", "#s5-venta"], { opacity: 0 }, 2.48);
      // «tú recibes una comisión»: punch-in y titular detrás de ella
      tl.set(["#s5-cam", "#s5-cam2"], { scale: 1.16, transformOrigin: "540px 660px" }, 2.48);
      tl.to(["#s5-cam", "#s5-cam2"], { scale: 1.2, duration: 2.3, ease: "none" }, 2.48);
      IT(tl, "#s5-una", 3.12);
      IN(tl, "#s5-com", 3.32);""")

# ---------------------------------------------------------------- S6 · todos ganamos
comp("s6", D[6], """
    .s6-row { position: absolute; left: 120px; width: 660px; opacity: 0; }
    .s6-row .it { position: relative; display: block; font-size: 58px; opacity: 1; margin-bottom: 4px; }
    .s6-row .big { position: relative; display: block; left: 0; width: auto; text-align: left; font-size: 110px; opacity: 1; }
    #s6-r2 .big { font-size: 93px; }
    #s6-r1 { top: 720px; } #s6-r2 { top: 900px; } #s6-r3 { top: 1075px; }
    #s6-r3 .big { color: #3fd277; }
    #s6-wipe { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: #1f8a45; z-index: 9; }""", f"""
    <div class="cam" id="s6-cam">
      {vid("s6-v", "assets/video/seg06_T6.mp4", 0, D[6], 'data-track-index="0"')}
    </div>
    <div class="s6-row" id="s6-r1" data-layout-allow-overlap><span class="it">tú nos</span><span class="big">conectas,</span></div>
    <div class="s6-row" id="s6-r2" data-layout-allow-overlap><span class="it">nosotros nos</span><span class="big">encargamos</span></div>
    <div class="s6-row" id="s6-r3" data-layout-allow-overlap><span class="it">y todos</span><span class="big">ganamos.</span></div>
    <div id="s6-wipe"></div>""", f"""
      tl.fromTo("#s6-cam", {{ scale: 1.2, transformOrigin: "540px 580px" }}, {{ scale: 1.28, duration: {D[6]}, ease: "none" }}, 0);
      tl.fromTo("#s6-wipe", {{ y: 1940 }}, {{ y: 1940, duration: 0.01 }}, 0);
      [["#s6-r1", 0.76], ["#s6-r2", 2.07], ["#s6-r3", 2.62]].forEach(([id, t]) => {{
        tl.fromTo(id + " .it", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, t);
        tl.set(id, {{ opacity: 1 }}, t);
        tl.fromTo(id + " .big", {{ opacity: 0, scale: 1.15, filter: "blur(10px)", transformOrigin: "0% 60%" }},
          {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: false }}, t + 0.3);
      }});
      tl.to(["#s6-r1", "#s6-r2", "#s6-r3"], {{ opacity: 0, y: -40, duration: 0.22, ease: "power3.in", stagger: 0.03 }}, 3.62);
      // «¡Escríbenos aquí!» → el verde Habita sube desde abajo hacia el cierre
      tl.to("#s6-wipe", {{ y: 0, duration: 0.4, ease: "power3.in" }}, {round(D[6]-0.4, 3)});""")

# ---------------------------------------------------------------- S7 · cierre
comp("s7", 3.5, """
    #root { background: #1f8a45; }
    #s7-bg { position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 40%, #27a052 0%, #1f8a45 55%, #176b36 100%); }
    #s7-logo { position: absolute; z-index: 1; left: 290px; top: 500px; width: 500px; height: auto; opacity: 0; }
    #s7-esc { left: 150px; width: 780px; top: 790px; text-align: center; font-size: 88px; z-index: 1; }
    #s7-plan { left: 190px; width: 700px; top: 915px; font-size: 115px; line-height: .95; white-space: normal; z-index: 1; }
    #s7-url { position: absolute; z-index: 1; left: 150px; width: 780px; top: 1175px; text-align: center; font-family: "Cormorant Garamond", serif;
      font-weight: 600; font-size: 50px; letter-spacing: .2em; color: #fff; opacity: 0; }""", """
    <div id="s7-bg"></div>
    <img id="s7-logo" src="assets/img/logo-habita-blanco.png" alt="Habita.pe">
    <div class="it" id="s7-esc" data-layout-allow-overlap>Escríbenos</div>
    <div class="big" id="s7-plan">plan de<br>referidos</div>
    <div id="s7-url">HABITA.PE</div>""", """
      tl.fromTo("#s7-logo", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.5, ease: "expo.out" }, 0.1);
      IT(tl, "#s7-esc", 0.4);
      IN(tl, "#s7-plan", 0.6);
      tl.fromTo("#s7-url", { opacity: 0 }, { opacity: 1, duration: 0.4, ease: "power2.out" }, 1.0);""")

# ---------------------------------------------------------------- subtítulos (Cormorant Italic, frases cortas)
W = json.loads((R.parent.parent / "01_transcripcion/palabras_montaje.json").read_text())
CHUNKS = [  # (texto exacto de la voz, inicio, fin) — solo donde no hay titular con las mismas palabras
    ("simplemente", 1.54, 2.13), ("por conocer", 2.13, 2.73), ("a alguien que quiere", 2.73, 3.60),
    ("Así es,", 4.70, 5.40), ("que quiere vender su", 7.06, 8.20), ("puede ser", 8.84, 9.70), ("para ti.", 9.96, 10.80),
    ("Por eso, en Habita.pe", 10.98, 12.08), ("creamos", 12.10, 12.90),
    ("Solo tienes que", 14.28, 15.10),
    ("Y si gracias a tu referido", 19.55, 21.00), ("tú recibes", 21.97, 22.60), ("económica.", 23.43, 24.25),
    ("Así es,", 24.45, 25.08), ("¡Escríbenos aquí!", 28.04, 28.95),
]
body = "\n".join(f'    <div class="sub" data-t="{a},{b}">{t}</div>' for t, a, b in CHUNKS)
(C / "subtitulos.html").write_text(f"""<template>
  <style>{FONTS}
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    /* Subtítulos como en la referencia 4: serif cursiva blanca, 1–4 palabras. Zona segura x 120–780, y ≤ 1500 */
    .sub {{ position: absolute; left: 120px; width: 660px; top: 1160px; text-align: center; font-family: "Cormorant Garamond", serif;
      font-style: italic; font-weight: 600; font-size: 70px; line-height: 1.1; color: #fff; letter-spacing: -0.005em;
      text-shadow: 0 2px 14px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.4); opacity: 0; }}
  </style>
  <div id="root" data-composition-id="subs" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      document.querySelectorAll(".sub").forEach((g) => {{
        const [a, b] = g.dataset.t.split(",").map(Number);
        tl.fromTo(g, {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.18, ease: "power2.out", immediateRender: false }}, a);
        tl.to(g, {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, b - 0.1);
      }});
      window.__timelines["subs"] = tl;
    }})();
  </script>
</template>
""")

# ---------------------------------------------------------------- index
TOTAL = round(START[6] + D[6] + 3.5, 4)
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 7))
s7 = round(START[6] + D[6], 4)
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — Plan de referidos</title>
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
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{s7}" data-duration="3.5" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Subtítulos -->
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
print("ok", TOTAL)
