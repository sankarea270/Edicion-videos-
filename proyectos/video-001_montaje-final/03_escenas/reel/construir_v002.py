"""Vídeo 1 de Habita.pe sobre el MONTAJE FINAL del usuario (brutos/video-001_montaje-final/final_9x16.mp4), v002.
v002 (19-12-2026): el usuario pide el vídeo COMPLETO hasta 0:59 (no termina en 0:29) con las mismas correcciones;
        el montaje sigue intacto de 0:31,5 a 0:59 y la imagen de cierre de Habita entra en 0:59. Voz de T1–T6
        (02_recursos/audio/voz_v002.py) y efectos en toda la segunda mitad (02_recursos/audio/mezcla_v002.py).
v001:
Pedido del usuario (18-12-2026), aplicado sobre su montaje:
- 0:07  toma de una casa que se vea bien (Mixkit 4029) en tarjeta, bajo «con fotos que no muestran su verdadero potencial».
- 0:19  en lugar del hombre en el sillón y la reunión estresada: tomas de marketing con pizarra (Mixkit 9069 y 8932),
        con los mismos rótulos del montaje rehechos («esperar compradores sin una / estrategia», «ni / seguimiento»).
- 0:21  transición nueva al presentador: golpe de zoom + destello verde; las tomas de marketing tapan el desenfoque del montaje (21.10–21.30).
- 0:27  sin la toma del celular: animación de métricas (vistas 12.4K, guardados 318, mensajes 27: las cifras de la
        tarjeta «Tu anuncio en Habita.pe» del propio montaje) que suben como un odómetro.
- 0:29  el vídeo termina tras «potenciales compradores» con la imagen de cierre de Habita (la de todos los vídeos).
- Audio nuevo: voz limpia reconstruida desde las tomas originales (02_recursos/audio/voz.py), música Mixkit
  «Motivating Mornings» y efectos de la carpeta «SFX 1» en el fotograma de cada animación (02_recursos/audio/mezcla_v001.py).
Cortes del montaje (detectados por diferencia de fotogramas): 7.00, 11.43, 14.60, 16.43, 19.60, 21.10, 27.30, 30.40, 31.53.
"""
import pathlib
R = pathlib.Path(__file__).resolve().parent
FIN = 59.0            # final del montaje del usuario: aquí entra la imagen de cierre
CIERRE = 3.5
TOTAL = round(FIN + CIERRE, 3)
SRC = "assets/video/fuente_0-31.6.mp4"
SRC2 = "assets/video/fuente_31.5-59.mp4"   # segunda mitad del montaje, sin cambios
CORTE2 = 31.5
AUDIO = "assets/audio/mezcla_v002.wav"

def letras(s):
    return "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c">&nbsp;</span>' for c in s)

def odometro(valor):
    """Cada cifra es una tira 0-9 repetida que gira hasta su valor (solo transformaciones: seguro al buscar fotograma)."""
    digs = [c for c in valor if c.isdigit()]
    out, k = [], 0
    for c in valor:
        if not c.isdigit():
            out.append(f'<span class="fx">{c}</span>'); continue
        pos = len(digs) - 1 - k
        v = 3 if pos == 0 else 2 if pos == 1 else 1
        p = 10 * (v - 1) + int(c)
        tira = "".join(f"<span>{d % 10}</span>" for d in range(10 * v))
        out.append(f'<span class="col"><span class="tira" data-p="{p}" data-k="{min(pos, 2)}">{tira}</span></span>')
        k += 1
    return "".join(out)

P_OJO = '<path d="M14 100 C50 44 150 44 186 100 C150 156 50 156 14 100 Z"/><circle cx="100" cy="100" r="30"/>'
P_GUARDA = '<path d="M56 26 L144 26 L144 176 L100 140 L56 176 Z"/>'
P_MSJ = '<path d="M30 40 L170 40 C176 40 180 44 180 50 L180 126 C180 132 176 136 170 136 L84 136 L46 168 L50 136 L30 136 C24 136 20 132 20 126 L20 50 C20 44 24 40 30 40 Z"/><path d="M56 78 L144 78 M56 102 L120 102"/>'
def fila(i, icon, label, valor, top):
    return (f'<div class="mrow" id="m{i}" style="top:{top}px"><div class="mi"><svg viewBox="0 0 200 200">{icon}</svg></div>'
            f'<div class="lb">{label}</div><div class="num">{odometro(valor)}</div><div class="sube">▲</div>'
            f'<div class="barra"><i></i></div></div>')

ISO = (R / "assets/img/iso-habita.svg").read_text()

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Habita.pe — 3 errores al vender (montaje final, v002)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: block; }}
      @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-display: block; }}
      @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-400-normal.woff2") format("woff2"); font-weight: 400; font-display: block; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #070c09; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter Tight", sans-serif; }}
      .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
      .full video, video.full {{ object-fit: cover; }}
      #basew {{ transform-origin: 540px 700px; }}
      /* 0:07 · casa */
      #casa {{ position: absolute; left: 90px; top: 1110px; width: 900px; height: 506px; border-radius: 34px; overflow: hidden; opacity: 0; z-index: 5;
        box-shadow: 0 30px 80px rgba(0,0,0,.5), 0 0 0 3px rgba(255,255,255,.85); }}
      #casa video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      /* 0:17.5–0:21.1 · marketing */
      #mk {{ opacity: 0; z-index: 4; overflow: hidden; background: #070c09; }}
      #mk2w {{ opacity: 0; }}
      #velo {{ background: linear-gradient(180deg, rgba(0,0,0,0) 35%, rgba(0,0,0,.45) 52%, rgba(0,0,0,.55) 62%, rgba(0,0,0,.1) 80%); }}
      .rot {{ position: absolute; left: 0; width: 1080px; text-align: center; color: #fff; }}
      .rot.sm {{ font-weight: 600; font-size: 40px; letter-spacing: -.01em; text-shadow: 0 2px 12px rgba(0,0,0,.55); }}
      .rot.bg {{ font-weight: 800; font-size: 128px; letter-spacing: -.045em; line-height: 1; }}
      .rot .w, .rot .c {{ display: inline-block; opacity: 0; }}
      .verde .c {{ background: linear-gradient(180deg, #7cf2a9, #23a74f); -webkit-background-clip: text; background-clip: text; color: transparent;
        filter: drop-shadow(0 0 18px rgba(63,210,119,.55)); }}
      .blanco .c {{ text-shadow: 0 4px 22px rgba(0,0,0,.5); }}
      #flash {{ z-index: 30; opacity: 0; pointer-events: none;
        background: radial-gradient(70% 55% at 50% 42%, rgba(255,255,255,.95), rgba(94,226,143,.55) 55%, rgba(5,8,6,0) 90%); }}
      /* 0:27.3–0:30.4 · métricas */
      #met {{ opacity: 0; z-index: 6; overflow: hidden; }}
      #metbg {{ filter: blur(34px) brightness(.45) saturate(1.1); transform: scale(1.2); }}
      #tinte {{ background: radial-gradient(80% 50% at 50% 45%, rgba(35,167,79,.28), rgba(5,8,6,.55) 80%); }}
      .tarjeta {{ position: absolute; left: 110px; top: 560px; width: 860px; height: 820px; border-radius: 44px; background: #fff;
        box-shadow: 0 40px 100px rgba(0,0,0,.5); }}
      .tarjeta .cab {{ position: absolute; left: 52px; top: 46px; display: flex; align-items: center; gap: 22px; font-weight: 800; font-size: 46px;
        color: #0c2416; letter-spacing: -.02em; }}
      .tarjeta .cab svg {{ width: 64px; height: 64px; }}
      .tarjeta .linea {{ position: absolute; left: 52px; right: 52px; top: 140px; height: 2px; background: #e7efe9; }}
      .mrow {{ position: absolute; left: 52px; width: 756px; height: 200px; opacity: 0; }}
      .mrow .mi {{ position: absolute; left: 0; top: 18px; width: 120px; height: 120px; border-radius: 34px; background: #e6f8ec; }}
      .mrow .mi svg {{ position: absolute; left: 24px; top: 24px; width: 72px; height: 72px; overflow: visible; }}
      .mrow .mi svg * {{ fill: none; stroke: #23a74f; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }}
      .mrow .lb {{ position: absolute; left: 152px; top: 12px; font-weight: 600; font-size: 38px; color: #6b7c71; }}
      .mrow .num {{ position: absolute; left: 152px; top: 58px; height: 92px; overflow: hidden; display: flex; font-weight: 800; font-size: 88px;
        line-height: 92px; letter-spacing: -.03em; color: #0c2416; font-variant-numeric: tabular-nums; }}
      .mrow .col {{ display: block; height: 92px; overflow: hidden; }}
      .mrow .tira, .mrow .tira span, .mrow .fx {{ display: block; }}
      .mrow .tira span, .mrow .fx {{ height: 92px; }}
      .mrow .sube {{ position: absolute; right: 0; top: 62px; font-weight: 800; font-size: 50px; color: #23a74f; opacity: 0; }}
      .mrow .barra {{ position: absolute; left: 152px; top: 166px; width: 604px; height: 14px; border-radius: 7px; background: #edf3ef; overflow: hidden; }}
      .mrow .barra i {{ position: absolute; inset: 0; border-radius: 7px; background: linear-gradient(90deg, #23a74f, #5ee28f); transform-origin: 0 50%; }}
      /* cierre */
      #cierre {{ z-index: 20; background: #5cc3b5; }}
      #cierre img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Montaje del usuario (sin audio: el audio va remezclado aparte) -->
      <div class="full" id="basew" data-layout-allow-occlusion>
        <video id="base" class="clip full" data-start="0" data-duration="{CORTE2}" src="{SRC}" data-hf-media-start-basis="local" muted playsinline data-track-index="0"></video>
        <video id="base2" class="clip full" data-start="{CORTE2}" data-duration="{round(FIN - CORTE2, 3)}" src="{SRC2}" data-hf-media-start-basis="local" muted playsinline data-track-index="7"></video>
      </div>
      <!-- 0:07 · casa que se ve bien (Mixkit 4029, ilustrativa) -->
      <div id="casa" data-layout-allow-occlusion><video id="casa-v" class="clip" data-start="8.7" data-duration="2.75" src="assets/broll/mixkit_4029.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="1"></video></div>
      <!-- 0:17.5–0:21.1 · marketing (pizarra / reunión) con los rótulos del montaje rehechos -->
      <div class="full" id="mk" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="full" id="mk1w"><video id="mk1" class="clip full" data-start="17.5" data-duration="2.2" src="assets/broll/mixkit_9069_v.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="2"></video></div>
        <div class="full" id="mk2w"><video id="mk2" class="clip full" data-start="19.6" data-duration="1.75" src="assets/broll/mixkit_8932_v.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="3"></video></div>
        <div class="full" id="velo"></div>
        <div class="rot sm" id="r1" style="top:1050px"><span class="w">esperar</span> <span class="w">compradores</span> <span class="w">sin</span> <span class="w">una</span></div>
        <div class="rot bg verde" id="r2" style="top:1112px">{letras("estrategia")}</div>
        <div class="rot sm" id="r3" style="top:1050px"><span class="w">ni</span></div>
        <div class="rot bg blanco" id="r4" style="top:1112px">{letras("seguimiento")}</div>
      </div>
      <!-- 0:27.3–0:30.4 · métricas del anuncio -->
      <div class="full" id="met" data-layout-allow-occlusion data-layout-allow-overlap>
        <video id="metbg" class="clip full" data-start="27.3" data-duration="3.1" data-media-start="27.3" src="{SRC}" muted playsinline data-track-index="4"></video>
        <div class="full" id="tinte"></div>
        <div class="tarjeta" id="tarj">
          <div class="cab">{ISO}<span>Tu anuncio en Habita.pe</span></div>
          <div class="linea"></div>
          {fila(1, P_OJO, "vistas", "12.4K", 190)}
          {fila(2, P_GUARDA, "guardados", "318", 400)}
          {fila(3, P_MSJ, "mensajes", "27", 610)}
        </div>
      </div>
      <div class="full" id="flash"></div>
      <!-- 0:59 · cierre: imagen de Habita (la de todos los vídeos) -->
      <div class="full clip" id="cierre" data-start="{FIN}" data-duration="{CIERRE}" data-track-index="5">
        <img id="cierre-img" data-layout-allow-overflow src="assets/img/cierre-habita-usuario.png" alt="Habita.pe · Vende rápido, compra inteligente · 917 442 678 · www.habita.pe">
      </div>
      <audio id="audio" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // 0:07 · casa: sube con leve giro y zoom lento
      tl.fromTo("#casa", {{ opacity: 0, y: 120, scale: 0.9, rotate: -3, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, scale: 1, rotate: -1.5, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 8.7);
      tl.to("#casa", {{ rotate: 1, duration: 2.2, ease: "none" }}, 9.2);
      tl.fromTo("#casa-v", {{ scale: 1 }}, {{ scale: 1.12, duration: 2.75, ease: "none", immediateRender: false }}, 8.7);
      tl.to("#casa", {{ opacity: 0, y: 40, scale: 0.94, filter: "blur(10px)", duration: 0.18, ease: "power2.in" }}, 11.25);
      // 0:17.5 · marketing: entra con zoom que se asienta y desenfoque (como los cortes del montaje)
      tl.fromTo("#mk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.12, immediateRender: false }}, 17.5);
      tl.fromTo("#mk1w", {{ scale: 1.14, filter: "blur(16px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: false }}, 17.5);
      tl.to("#mk1w", {{ scale: 1.06, duration: 1.75, ease: "none" }}, 17.85);
      tl.fromTo("#mk2w", {{ opacity: 0, scale: 1.14, filter: "blur(16px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }}, 19.6);
      tl.to("#mk2w", {{ scale: 1.06, duration: 1.2, ease: "none" }}, 19.9);
      [17.75, 17.95, 18.25, 18.45].forEach((t, i) => tl.fromTo(`#r1 .w:nth-child(${{i + 1}})`, {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.25, ease: "power3.out", immediateRender: false }}, t));
      tl.fromTo("#r2 .c", {{ opacity: 0, y: 40, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.36, ease: "back.out(1.6)", stagger: 0.03, immediateRender: false }}, 19.15);
      tl.to(["#r1", "#r2"], {{ opacity: 0, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }}, 20.05);
      tl.fromTo("#r3 .w", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.22, ease: "power3.out", immediateRender: false }}, 20.25);
      tl.fromTo("#r4 .c", {{ opacity: 0, y: 40, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.32, ease: "back.out(1.6)", stagger: 0.025, immediateRender: false }}, 20.42);
      tl.to("#mk", {{ scale: 1.12, filter: "blur(10px)", duration: 0.14, ease: "power2.in" }}, 21.16);
      tl.set("#mk", {{ opacity: 0 }}, 21.3);
      // 0:21 · transición nueva: golpe de zoom que se asienta + destello verde (tapa el desenfoque del montaje)
      tl.fromTo("#flash", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 21.28);
      tl.fromTo("#basew", {{ scale: 1.16 }}, {{ scale: 1, duration: 0.45, ease: "expo.out", immediateRender: false }}, 21.28);
      // 0:27.3 · métricas
      tl.fromTo("#met", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: false }}, 27.3);
      tl.fromTo("#tarj", {{ y: 140, scale: 0.9, opacity: 0, filter: "blur(12px)" }}, {{ y: 0, scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 27.3);
      tl.fromTo("#tarj .cab svg", {{ rotate: -90, scale: 0.4 }}, {{ rotate: 0, scale: 1, duration: 0.5, ease: "back.out(2)", immediateRender: false }}, 27.42);
      const MET = (sel, a, b) => {{
        tl.fromTo(sel, {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "expo.out", immediateRender: false }}, a);
        tl.fromTo(sel + " svg *", {{ strokeDasharray: 600, strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, a + 0.05);
        tl.fromTo(sel + " .barra i", {{ scaleX: 0.04 }}, {{ scaleX: 1, duration: b - a, ease: "power2.out", immediateRender: false }}, a);
        document.querySelectorAll(sel + " .tira").forEach((el) => {{
          tl.fromTo(el, {{ y: 0 }}, {{ y: -92 * Number(el.dataset.p), duration: b - a - 0.15 * Number(el.dataset.k), ease: "power3.out", immediateRender: false }}, a + 0.08); }});
        tl.fromTo(sel + " .sube", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, b - 0.35); }};
      MET("#m1", 27.6, 29.6); MET("#m2", 27.85, 29.75); MET("#m3", 28.1, 29.9);
      tl.to("#tarj", {{ scale: 1.03, duration: 0.6, ease: "sine.inOut" }}, 29.6);
      tl.to("#met", {{ opacity: 0, scale: 1.08, filter: "blur(14px)", duration: 0.18, ease: "power2.in" }}, 30.24);
      // 0:59 · cierre con la imagen de Habita
      tl.fromTo("#cierre-img", {{ scale: 1.14, filter: "blur(16px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, {FIN});
      tl.to("#cierre-img", {{ scale: 1.035, duration: {CIERRE - 0.45}, ease: "none" }}, {FIN + 0.45});
      tl.fromTo("#flash", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, {FIN});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
(R / "index.html").write_text(html)
print("ok", TOTAL)
