"""Genera las composiciones HyperFrames del vídeo 1 (material V1): «3 errores al vender tu propiedad», versión v004.

v004: el 3 de «estos tres errores» ya no va detrás de la cabeza (el verde se colaba sobre la cara): va junto a «errores», delante del cuerpo; efectos y música −2 dB (mezcla_v003). v003: igual que v002 con el espacio de los titulares grandes ensanchado («y un» se leía «yun»). v002: tomas de apoyo de Mixkit (02_recursos/broll/FUENTES.md) acordes a lo que dice la voz, cierre con la imagen del usuario
(cierre-habita-usuario.png, la misma de todos los vídeos), música del usuario y efectos igualados (mezcla_v002).

Método (el mismo de los vídeos 2 y 3): EDL por transcripción palabra a palabra (../../edl.json,
../../01_transcripcion/palabras_montaje.json), siluetas rembg para los titulares que van detrás de la persona,
efectos de la carpeta Drive «SFX 1» y del usuario. Música: la enviará el usuario (todavía sin música).
El color de las tomas no se toca (el usuario las sube etalonadas): ningún filtro ni velo sobre la imagen.

Estilo (referencias 6 y 7 de Pinterest):
- Referencia 7: grotesca compacta (Inter Tight). Pares de palabras: una pequeña y fina arriba a la derecha y una grande y
  negrita debajo («Hay / Casas»). Las letras entran estiradas y desenfocadas una a una y salen igual; una barra verde corta
  subraya la palabra clave.
- Referencia 6: titulares gigantes detrás de la cabeza (siluetas), halos de luz, iconos de línea que se dibujan, burbuja de
  mensaje, zoom con desenfoque y destello en cada corte.
- Verde Habita (#23A74F) como único acento. Tramo sin imagen (T2, solo voz): escenas gráficas oscuras con números grandes.
Datos: solo lo que dice el guion; contacto del cierre = tarjeta del cliente (vídeo 3). Imágenes: material de habita.pe.
"""
import json, pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

GREEN = "#23A74F"

FONTS = "".join(
    f'\n    @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-{w}-normal.woff2") format("woff2"); font-weight: {w}; font-style: normal; font-display: block; }}'
    for w in (300, 400, 600, 800, 900))

BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; background: #070c09; }
    .cam { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .cam video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .layer { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    /* Referencia 7: bloque de dos palabras (pequeña arriba a la derecha, grande debajo) */
    .stk { position: absolute; left: 60px; width: 960px; text-align: center; font-family: "Inter Tight", sans-serif; color: #fff; }
    .stk .in { display: inline-block; position: relative; text-align: left; }
    .stk .sm { display: block; text-align: right; font-weight: 300; font-size: 60px; line-height: 1; letter-spacing: -0.02em; opacity: 0;
      margin-bottom: -6px; padding-right: 6px; white-space: nowrap;
      text-shadow: 0 0 26px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.5); }
    .stk .bg { display: block; font-weight: 800; line-height: .9; letter-spacing: -0.055em; white-space: nowrap;
      text-shadow: 0 8px 34px rgba(0,0,0,.42), 0 2px 8px rgba(0,0,0,.35); }
    .stk .c { display: inline-block; opacity: 0; }
    .stk .bar { position: absolute; left: 4px; bottom: -22px; width: 34%; height: 14px; border-radius: 3px; background: """ + GREEN + """;
      transform: scaleX(0); transform-origin: 0 50%; box-shadow: 0 0 18px rgba(35,167,79,.55); }
    .stk.left { text-align: left; left: 90px; }
    .stk .bg.v { color: #5ee28f; }
    .glow { position: absolute; width: 980px; height: 520px; left: 50px; border-radius: 50%; opacity: 0; pointer-events: none;
      background: radial-gradient(closest-side, rgba(255,255,255,.42), rgba(143,245,180,.22) 45%, rgba(63,210,119,0) 100%); filter: blur(12px); }
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0;
      background: radial-gradient(70% 55% at 50% 42%, rgba(255,255,255,.95), rgba(190,255,215,.45) 45%, rgba(35,167,79,0) 80%); }
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 14px rgba(0,0,0,.5)); }
    .ico path, .ico circle, .ico rect, .ico line, .ico polyline { fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
    .ico .acc { stroke: #3fd277; }
    .ico .fill { fill: #3fd277; stroke: none; }
    /* Fondo de los tramos sin imagen: negro cinematográfico con halos verdes y una retícula muy fina */
    .oscuro { position: absolute; inset: 0; background:
      radial-gradient(60% 34% at 85% 8%, rgba(35,167,79,.42), rgba(35,167,79,0) 70%),
      radial-gradient(60% 34% at 10% 96%, rgba(35,167,79,.32), rgba(35,167,79,0) 70%), #050806; }
    .reticula { position: absolute; inset: -200px; opacity: .10;
      background-image: linear-gradient(rgba(255,255,255,.5) 1px, transparent 1px), linear-gradient(90deg, rgba(255,255,255,.5) 1px, transparent 1px);
      background-size: 120px 120px; }
    .pill { position: absolute; left: 110px; width: 860px; height: 128px; border-radius: 64px; opacity: 0;
      background: rgba(8,14,10,.55); border: 2px solid rgba(255,255,255,.22); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
      box-shadow: 0 18px 50px rgba(0,0,0,.35); font-family: "Inter Tight", sans-serif; color: #fff; }
    .pill .tx { position: absolute; left: 132px; top: 0; height: 128px; line-height: 128px; font-weight: 600; font-size: 54px; letter-spacing: -0.03em; white-space: nowrap; }
    .pill .tx b { font-weight: 800; color: #5ee28f; }
    .pill svg { position: absolute; left: 26px; top: 18px; width: 92px; height: 92px; }
    .pill svg path, .pill svg circle { fill: none; stroke: #3fd277; stroke-width: 14; stroke-linecap: round; stroke-linejoin: round; }
    .card { position: absolute; border-radius: 30px; overflow: hidden; opacity: 0;
      box-shadow: 0 30px 80px rgba(0,0,0,.5), 0 0 0 2px rgba(255,255,255,.25); }
    .card img, .card video { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    /* Tomas de apoyo (Mixkit): verticales a pantalla completa; horizontales nítidas arriba sobre su copia desenfocada */
    .broll { position: absolute; inset: 0; opacity: 0; overflow: hidden; background: #050806; }
    .broll video { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    .broll .bgv { filter: blur(34px) brightness(.5); transform: scale(1.25); }
    .broll .fgv { height: 608px; box-shadow: 0 30px 80px rgba(0,0,0,.5); }"""

JS_HELPERS = """
      // Referencia 7: la palabra pequeña entra deslizando; las letras grandes entran una a una, estiradas y desenfocadas
      const SM = (tl, sel, t) => tl.fromTo(sel + " .sm", { opacity: 0, x: 40, filter: "blur(8px)" },
        { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.32, ease: "power3.out", immediateRender: false }, t);
      const BG = (tl, sel, t, st = 0.028) => { tl.fromTo(sel + " .c", { opacity: 0, x: -36, scaleX: 1.9, filter: "blur(12px)" },
        { opacity: 1, x: 0, scaleX: 1, filter: "blur(0px)", duration: 0.34, ease: "expo.out", stagger: st, immediateRender: false }, t);
        tl.fromTo(sel + " .bar", { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "expo.out", immediateRender: false }, t + 0.22); };
      const KO = (tl, sel, t) => { tl.to(sel + " .c", { opacity: 0, x: 40, scaleX: 1.6, filter: "blur(12px)", duration: 0.18, ease: "power2.in", stagger: 0.015 }, t);
        tl.to([sel + " .sm", sel + " .bar"], { opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }, t); };
      const GLOW = (tl, sel, t, d = 1.2) => { tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.35, ease: "expo.out", immediateRender: false }, t);
        tl.to(sel, { opacity: 0, duration: 0.3 }, t + d); };
      const DRAW = (tl, sel, t, d = 0.55) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 1200, strokeDashoffset: 1200 }, { strokeDashoffset: 0, duration: d, ease: "power2.inOut", stagger: 0.08, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.85, rotate: -8 }, { scale: 1, rotate: 0, duration: 0.5, ease: "back.out(1.7)", immediateRender: false }, t); };
      const FADE = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.94, filter: "blur(10px)", duration: 0.2, ease: "power3.in" }, t);
      // Referencia 6: cada corte entra con zoom que se asienta, desenfoque y destello
      const ENTER = (tl, cams, flash, o, s0) => {
        tl.fromTo(cams, { scale: s0 + 0.14, filter: "blur(16px)", transformOrigin: o }, { scale: s0, filter: "blur(0px)", duration: 0.34, ease: "expo.out", immediateRender: false }, 0);
        tl.fromTo(flash, { opacity: 0.85 }, { opacity: 0, duration: 0.32, ease: "power2.out", immediateRender: false }, 0); };
      // Toma de apoyo: entra con zoom que se asienta y desenfoque (referencia 6) y sale en corte
      const BR = (tl, sel, a, b) => { tl.fromTo(sel, { opacity: 0, scale: 1.12, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }, a);
        tl.to(sel, { scale: 1.05, duration: b - a - 0.3, ease: "none" }, a + 0.3); tl.set(sel, { opacity: 0 }, b); };
      const PILL = (tl, sel, t) => { tl.fromTo(sel, { opacity: 0, x: -60, filter: "blur(10px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }, t);
        tl.fromTo(sel + " svg path", { strokeDasharray: 300, strokeDashoffset: 300 }, { strokeDashoffset: 0, duration: 0.4, ease: "power2.out", immediateRender: false }, t + 0.15); };"""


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


def stk(id_, sm, bg, top, size=170, cls="", bar=False, z=8, smsize=None):
    """Bloque de la referencia 7: palabra pequeña (sm) sobre palabra grande (bg), letras sueltas para animarlas."""
    letters = "".join((f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.34em">&nbsp;</span>') for c in bg)
    sm_html = f'<div class="sm"{f" style=\"font-size:{smsize}px\"" if smsize else ""}>{sm}</div>' if sm else ""
    bg_cls = "bg v" if "v" in cls.split() else "bg"
    outer = " ".join(c for c in cls.split() if c != "v")
    return (f'<div class="stk {outer}" id="{id_}" style="top:{top}px;z-index:{z}" data-layout-allow-overlap data-layout-allow-occlusion>'
            f'<div class="in">{sm_html}<div class="{bg_cls}" style="font-size:{size}px">{letters}</div>'
            f'{"<div class=\"bar\"></div>" if bar else ""}</div></div>')


def broll(id_, clip, a, b, top=None):
    """Toma de apoyo de Mixkit entre a y b (tiempo local). top=None: vertical a pantalla completa; si no, horizontal en top."""
    src = f"assets/broll/{clip}.mp4"; d = round(b - a + 0.1, 3)
    v = lambda vid_id, cls, st="": (f'<video id="{vid_id}" class="clip {cls}" data-start="{a}" data-duration="{d}" src="{src}" '
                                    f'data-hf-media-start-basis="local" muted playsinline style="{st}"></video>')
    if top is None:
        return f'<div class="broll" id="{id_}" data-layout-allow-occlusion>{v(id_ + "-v", "")}</div>'
    return f'<div class="broll" id="{id_}" data-layout-allow-occlusion>{v(id_ + "-b", "bgv")}{v(id_ + "-f", "fgv", f"top:{top}px")}</div>'


def ico(id_, paths, st):
    return f'<svg class="ico" id="{id_}" viewBox="0 0 200 200" style="{st}">{paths}</svg>'


P_CAMARA = ('<rect class="dr" x="22" y="58" width="156" height="110" rx="18"/><path class="dr" d="M70 58 L82 36 L118 36 L130 58"/>'
            '<circle class="dr" cx="100" cy="112" r="32"/><path class="dr acc" d="M30 180 L174 30"/>')
P_ETIQUETA = ('<path class="dr" d="M108 24 L176 24 L176 92 L96 172 L28 104 Z"/><circle class="dr acc" cx="146" cy="54" r="12"/>'
              '<path class="dr acc" d="M84 92 C84 78 108 76 108 92 C108 104 94 104 94 118 M94 136 L94 138"/>')
P_GENTE = ('<circle class="dr" cx="70" cy="66" r="24"/><path class="dr" d="M26 160 C26 122 46 104 70 104 C94 104 114 122 114 160"/>'
           '<circle class="dr acc" cx="140" cy="74" r="20"/><path class="dr acc" d="M122 116 C128 112 134 110 140 110 C160 110 176 126 176 156"/>')
P_RELOJ = ('<path class="dr" d="M56 24 L144 24 M56 176 L144 176"/><path class="dr" d="M64 24 C64 70 136 70 136 100 C136 130 64 130 64 176"/>'
           '<path class="dr" d="M136 24 C136 70 64 70 64 100 C64 130 136 130 136 176"/><path class="dr acc" d="M80 160 L120 160"/>')
P_VIDEO = ('<rect class="dr" x="18" y="52" width="120" height="96" rx="16"/><path class="dr acc" d="M138 88 L182 62 L182 138 L138 112"/>'
           '<path class="dr acc" d="M66 80 L94 100 L66 120 Z"/>')
P_DIANA = ('<circle class="dr" cx="96" cy="104" r="72"/><circle class="dr" cx="96" cy="104" r="42"/><circle class="dr acc" cx="96" cy="104" r="12"/>'
           '<path class="dr acc" d="M96 104 L170 30 M146 30 L170 30 L170 54"/>')
P_CHIP = ('<rect class="dr" x="56" y="56" width="88" height="88" rx="14"/><path class="dr acc" d="M100 78 L106 94 L122 100 L106 106 L100 122 L94 106 L78 100 L94 94 Z"/>'
          '<path class="dr" d="M80 56 L80 30 M120 56 L120 30 M80 144 L80 170 M120 144 L120 170 M56 80 L30 80 M56 120 L30 120 M144 80 L170 80 M144 120 L170 120"/>')
P_PIN = '<path class="dr" d="M100 182 C100 182 40 120 40 80 C40 46 68 20 100 20 C132 20 160 46 160 80 C160 120 100 182 100 182 Z"/><circle class="dr acc" cx="100" cy="80" r="22"/>'
P_MENSAJE = ('<path class="dr" d="M30 40 L170 40 C176 40 180 44 180 50 L180 126 C180 132 176 136 170 136 L84 136 L46 168 L50 136 L30 136 C24 136 20 132 20 126 L20 50 C20 44 24 40 30 40 Z"/>'
             '<path class="dr acc" d="M56 78 L144 78 M56 102 L120 102"/>')
P_GRAF_BAJA = '<path class="dr" d="M30 30 L30 170 L176 170"/><polyline class="dr acc" points="48,60 88,104 118,88 168,146"/><path class="dr acc" d="M138 146 L168 146 L168 116"/>'
CHECK = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40"/><path d="M30 52 L45 66 L72 36"/></svg>'

E = json.loads((R.parent.parent / "edl.json").read_text())["segmentos"]
D = {s["seg"]: s["duracion"] for s in E}
START = {s["seg"]: s["inicio"] for s in E}
CIERRE = 3.5
V = lambda n: f"assets/video/seg{n:02d}_T{n}.mp4"
SIL = lambda n: f"assets/video/seg{n:02d}_T{n}_silueta.webm"

# ---------------------------------------------------------------- S1 · gancho (T1, de pie, plano entero)
# Voz (local): ¿Tu[0.14] propiedad[0.27] lleva[0.55] meses[0.83] en[1.38] venta[1.55] y[1.98] nadie[2.16] la[2.74] compra?[2.94]
#              Quizá[3.33] estés[3.49] cometiendo[3.84] estos[4.59] tres[5.04] errores[5.42]
# Silueta: 0.0–6.2 (toda la toma). Cabeza en x≈520, y≈460 del cuadro original.
comp("s1", D[1], """
    #s1-cam, #s1-cam2 { transform-origin: 520px 470px; }
    #s1-glow { top: 170px; }
        #s1-3 { position: absolute; z-index: 9; right: 70px; width: 420px; top: 690px; text-align: right; font-family: "Inter Tight", sans-serif; font-weight: 900;
      font-size: 430px; line-height: 1; letter-spacing: -0.06em; color: #5ee28f; opacity: 0;
      text-shadow: 0 0 60px rgba(63,210,119,.45), 0 12px 40px rgba(0,0,0,.35); }""", f"""
    <div class="cam" id="s1-cam">{vid("s1-v", V(1), 0, D[1], 'data-track-index="0"')}</div>
    <div class="layer" id="s1-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s1-glow"></div>
      {stk("s1-a", "¿tu", "Propiedad", 250, 205)}
    </div>
    <div class="cam" id="s1-cam2">{vid("s1-cut", SIL(1), 0, D[1], 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {stk("s1-b", "lleva meses", "en venta", 1130, 190)}
    {stk("s1-c", "y nadie", "la compra?", 1130, 175, bar=True)}
    {stk("s1-d", "", "quizá estés cometiendo", 300, 84)}
    {stk("s1-e", "estos", "errores", 1150, 200, bar=True)}
    <div id="s1-3">3</div>
    <div class="flash" id="s1-fl"></div>""", f"""
      // plano entero recortado a plano medio-largo; la cámara avanza despacio
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.32 }}, {{ scale: 1.42, duration: 4.5, ease: "none" }}, 0);
      GLOW(tl, "#s1-glow", 0.14, 1.0);
      SM(tl, "#s1-a", 0.10); BG(tl, "#s1-a", 0.27);
      KO(tl, "#s1-a", 1.32);
      SM(tl, "#s1-b", 0.55); BG(tl, "#s1-b", 1.38);
      KO(tl, "#s1-b", 1.92);
      SM(tl, "#s1-c", 1.98); BG(tl, "#s1-c", 2.74);
      KO(tl, "#s1-c", 3.25);
      BG(tl, "#s1-d", 3.33, 0.04);
      KO(tl, "#s1-d", 4.45);
      // «estos tres errores»: golpe de zoom y un 3 verde junto a «errores», delante del cuerpo y lejos de la cara (v004)
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.62, duration: 0.3, ease: "expo.out" }}, 4.55);
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.68, duration: {round(D[1] - 4.85, 3)}, ease: "none" }}, 4.85);
      tl.fromTo("#s1-fl", {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 4.55);
      SM(tl, "#s1-e", 4.59);
      tl.fromTo("#s1-3", {{ opacity: 0, scale: 1.4, filter: "blur(24px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 5.04);
      BG(tl, "#s1-e", 5.42);
      // salida: desenfoque y destello hacia las escenas gráficas
      tl.to(["#s1-cam", "#s1-cam2", "#s1-behind", "#s1-e", "#s1-3"], {{ filter: "blur(18px)", duration: 0.22, ease: "power2.in" }}, {round(D[1] - 0.22, 3)});
      tl.to("#s1-fl", {{ opacity: 1, duration: 0.22, ease: "power2.in" }}, {round(D[1] - 0.22, 3)});""")

# ---------------------------------------------------------------- S2 · los tres errores (T2 solo voz: escenas gráficas oscuras)
# Voz (local): Primero[0.13] publicarla[0.68] con[1.41] fotos[1.65] que[1.96] no muestran[2.17] su[2.77] verdadero[2.95] potencial[3.57]
#   Segundo[4.70] ponerle[5.33] un[5.65] precio[5.74] sin[6.08] analizar[6.26] el[6.67] mercado[7.07] alejando[7.51] a posibles[7.86]
#   compradores[8.54] · Y tercero[9.39] esperar[9.84] compradores[10.36] sin[10.99] una[11.39] estrategia[11.47] de[11.92]
#   publicidad[12.13] ni[12.75] seguimiento[13.12]
NUM = lambda i, n: stk(f"s2-n{i}", "error", n, 250, 330, cls="left", bar=True, smsize=56)
comp("s2", D[2], """
    #s2-ret { animation: none; }
    .s2-ico { width: 230px; height: 230px; left: 760px; top: 320px; }
    #s2-card { left: 150px; top: 1180px; width: 780px; height: 520px; }
    #s2-card2 { left: 150px; top: 1180px; width: 780px; height: 520px; }
    #s2-hg { background: transparent; }
    .s2-gente { width: 150px; height: 150px; top: 1320px; }
    .tachado { position: absolute; height: 10px; border-radius: 5px; background: #ff5a4f; transform: scaleX(0); transform-origin: 0 50%;
      box-shadow: 0 0 16px rgba(255,90,79,.5); z-index: 9; }""", f"""
    <div class="oscuro"></div>
    <div class="reticula" id="s2-ret"></div>
    {broll("s2-hg", "mixkit_28901", 9.39, 13.97)}
    <div class="flash" id="s2-fl"></div>
    {NUM(1, "01")}{NUM(2, "02")}{NUM(3, "03")}
    {ico("s2-i1", P_CAMARA, "left:730px;top:300px;width:240px;height:240px")}
    {ico("s2-i2", P_ETIQUETA, "left:730px;top:300px;width:240px;height:240px")}
    {stk("s2-a1", "publicarla con", "fotos", 700, 230, cls="left")}
    {stk("s2-a2", "que no muestran su", "verdadero potencial", 990, 112, cls="left v")}
    <div class="card" id="s2-card">{vid("s2-cam", "assets/broll/mixkit_2374.mp4", 2.17, 2.6)}</div>
    <div class="card" id="s2-card2">{vid("s2-calc", "assets/broll/mixkit_34125.mp4", 5.33, 2.4)}</div>
    {stk("s2-b1", "ponerle un", "precio", 700, 230, cls="left")}
    {stk("s2-b2", "sin analizar el", "mercado", 990, 150, cls="left v")}
    {stk("s2-b3", "alejando a posibles", "compradores", 1640, 96, cls="left")}
    {"".join(ico(f"s2-p{k}", P_GENTE, f"left:{560 + k * 150}px") for k in range(3)).replace('class="ico"', 'class="ico s2-gente"')}
    {stk("s2-c1", "esperar", "compradores", 700, 158, cls="left")}
    {stk("s2-c2", "sin una", "estrategia", 990, 150, cls="left v")}
    {stk("s2-c3", "de", "publicidad", 1300, 120, cls="left")}
    {stk("s2-c4", "ni", "seguimiento", 1500, 120, cls="left")}
    <div class="tachado" id="s2-t1" style="left:96px;top:1408px;width:600px"></div>
    <div class="tachado" id="s2-t2" style="left:96px;top:1608px;width:700px"></div>""", f"""
      tl.fromTo("#s2-fl", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s2-ret", {{ y: 0 }}, {{ y: 120, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      // 01 · fotos que no muestran su verdadero potencial
      SM(tl, "#s2-n1", 0.0); BG(tl, "#s2-n1", 0.13, 0.06);
      DRAW(tl, "#s2-i1", 0.5, 0.6);
      SM(tl, "#s2-a1", 0.68); BG(tl, "#s2-a1", 1.65);
      SM(tl, "#s2-a2", 1.96); BG(tl, "#s2-a2", 2.95, 0.02);
      tl.fromTo("#s2-card", {{ opacity: 0, y: 80, rotate: -4 }}, {{ opacity: 1, y: 0, rotate: -2, duration: 0.5, ease: "expo.out", immediateRender: false }}, 2.17);
      tl.to("#s2-card", {{ rotate: 1, duration: 2.0, ease: "none" }}, 2.67);
      KO(tl, "#s2-n1", 4.45); KO(tl, "#s2-a1", 4.45); KO(tl, "#s2-a2", 4.45); FADE(tl, ["#s2-i1", "#s2-card"], 4.45);
      tl.fromTo("#s2-fl", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 4.68);
      // 02 · precio sin analizar el mercado, alejando a posibles compradores
      SM(tl, "#s2-n2", 4.62); BG(tl, "#s2-n2", 4.70, 0.06);
      DRAW(tl, "#s2-i2", 5.1, 0.6);
      SM(tl, "#s2-b1", 5.33); BG(tl, "#s2-b1", 5.74);
      SM(tl, "#s2-b2", 6.08); BG(tl, "#s2-b2", 7.07);
      tl.fromTo("#s2-card2", {{ opacity: 0, y: 80, rotate: 4 }}, {{ opacity: 1, y: 0, rotate: 2, duration: 0.5, ease: "expo.out", immediateRender: false }}, 5.33);
      tl.to("#s2-card2", {{ rotate: -1, duration: 1.6, ease: "none" }}, 5.83);
      FADE(tl, "#s2-card2", 7.45);
      SM(tl, "#s2-b3", 7.51); BG(tl, "#s2-b3", 8.54);
      [0, 1, 2].forEach((k) => {{ DRAW(tl, "#s2-p" + k, 7.86 + k * 0.08, 0.45);
        tl.to("#s2-p" + k, {{ x: 120 + k * 60, opacity: 0, filter: "blur(6px)", duration: 1.0, ease: "power2.in" }}, 8.3 + k * 0.08); }});
      KO(tl, "#s2-n2", 9.15); KO(tl, "#s2-b1", 9.15); KO(tl, "#s2-b2", 9.15); KO(tl, "#s2-b3", 9.15); FADE(tl, "#s2-i2", 9.15);
      tl.fromTo("#s2-fl", {{ opacity: 0.6 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 9.37);
      // 03 · esperar compradores sin estrategia de publicidad ni seguimiento
      SM(tl, "#s2-n3", 9.30); BG(tl, "#s2-n3", 9.39, 0.06);
      // fondo: reloj de arena real (Mixkit) atenuado detrás del texto
      tl.fromTo("#s2-hg", {{ opacity: 0 }}, {{ opacity: 0.5, duration: 0.5, ease: "power2.out", immediateRender: false }}, 9.39);
      SM(tl, "#s2-c1", 9.84); BG(tl, "#s2-c1", 10.36);
      SM(tl, "#s2-c2", 10.99); BG(tl, "#s2-c2", 11.47);
      SM(tl, "#s2-c3", 11.92); BG(tl, "#s2-c3", 12.13);
      SM(tl, "#s2-c4", 12.75); BG(tl, "#s2-c4", 13.12);
      tl.to("#s2-t1", {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, 12.55);
      tl.to("#s2-t2", {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, 13.55);
      tl.to(["#s2-n3", "#s2-c1", "#s2-c2", "#s2-c3", "#s2-c4", "#s2-hg", "#s2-t1", "#s2-t2"], {{ filter: "blur(16px)", opacity: 0, duration: 0.2, ease: "power2.in" }}, {round(D[2] - 0.2, 3)});""")

# ---------------------------------------------------------------- S3 · Habita.pe: vídeos, anuncios, promoción (T3, de pie, plano medio)
# Voz (local): En[0.12] Habita.pe[0.24] creamos[1.39] videos[2.29] profesionales[2.84] lanzamos[3.87] anuncios[4.54] segmentados[5.07]
#   y[6.15] promocionamos[6.28] tu[6.94] propiedad[7.06] para[7.63] llegar[7.98] a[8.34] potenciales[8.49] compradores[9.27]
# Silueta: 2.10–4.00. Cabeza en y≈365, pelo desde y≈250.
comp("s3", D[3], """
    #s3-cam, #s3-cam2 { transform-origin: 540px 420px; }
    #s3-glow { top: 40px; }
    #s3-logo { position: absolute; left: 240px; top: 1300px; width: 600px; height: 195px; object-fit: contain; opacity: 0; z-index: 8;
      filter: drop-shadow(0 6px 24px rgba(0,0,0,.45)); }
    #s3-en { position: absolute; left: 240px; top: 1240px; width: 600px; text-align: center; font-family: "Inter Tight", sans-serif; font-weight: 300;
      font-size: 60px; color: #fff; opacity: 0; z-index: 8; text-shadow: 0 0 26px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.55); }""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), 0, D[3], 'data-track-index="0"')}</div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s3-glow"></div>
      {stk("s3-a", "creamos", "Videos", 90, 290)}
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", SIL(3), 2.10, 1.90, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {broll("s3-br1", "mixkit_44644", 3.00, 3.75, top=330)}
    {broll("s3-br2", "mixkit_41185", 4.45, 5.95)}
    {broll("s3-br3", "mixkit_36087", 8.40, 10.20, top=300)}
    <div id="s3-en">en</div>
    <img id="s3-logo" src="assets/img/logo-habita-blanco-recorte.png" alt="Habita.pe">
    {stk("s3-a2", "", "profesionales", 1240, 150, cls="v", bar=True)}
    {ico("s3-i1", P_VIDEO, "left:440px;top:1480px;width:200px;height:200px;z-index:8")}
    {stk("s3-b", "lanzamos", "anuncios", 1180, 200)}
    {stk("s3-b2", "", "segmentados", 1420, 150, cls="v", bar=True)}
    {ico("s3-i2", P_DIANA, "left:770px;top:1000px;width:200px;height:200px;z-index:8")}
    {stk("s3-c", "promocionamos", "tu propiedad", 1200, 165)}
    {stk("s3-d", "para llegar a", "potenciales", 1180, 175)}
    {stk("s3-d2", "", "compradores", 1400, 160, cls="v", bar=True)}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", "540px 420px", 1.08);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.14, duration: 6.0, ease: "none" }}, 0.34);
      tl.fromTo("#s3-en", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 0.12);
      tl.fromTo("#s3-logo", {{ opacity: 0, scale: 1.3, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "back.out(1.5)", immediateRender: false }}, 0.24);
      tl.to("#s3-logo", {{ scale: 1.05, duration: 0.9, ease: "none" }}, 0.7);
      FADE(tl, ["#s3-logo", "#s3-en"], 1.25);
      SM(tl, "#s3-a", 1.39);
      GLOW(tl, "#s3-glow", 2.29, 1.4);
      BG(tl, "#s3-a", 2.29, 0.05);
      BG(tl, "#s3-a2", 2.84, 0.02);
      DRAW(tl, "#s3-i1", 3.0, 0.5);
      KO(tl, "#s3-a", 3.72); KO(tl, "#s3-a2", 3.72); FADE(tl, "#s3-i1", 3.72);
      SM(tl, "#s3-b", 3.87); BG(tl, "#s3-b", 4.54);
      BG(tl, "#s3-b2", 5.07, 0.02);
      DRAW(tl, "#s3-i2", 4.9, 0.6);
      KO(tl, "#s3-b", 6.0); KO(tl, "#s3-b2", 6.0); FADE(tl, "#s3-i2", 6.0);
      // «promocionamos tu propiedad»: golpe de zoom
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.34, duration: 0.3, ease: "expo.out" }}, 6.25);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.38, duration: 1.2, ease: "none" }}, 6.55);
      SM(tl, "#s3-c", 6.28); BG(tl, "#s3-c", 7.06);
      KO(tl, "#s3-c", 7.55);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.14, duration: 0.35, ease: "expo.out" }}, 7.63);
      SM(tl, "#s3-d", 7.63); BG(tl, "#s3-d", 8.49);
      BG(tl, "#s3-d2", 9.27, 0.025);
      BR(tl, "#s3-br1", 3.00, 3.75); BR(tl, "#s3-br2", 4.45, 5.95); BR(tl, "#s3-br3", 8.40, 10.20);""")

# ---------------------------------------------------------------- S4 · IA y CRM (T4, sentado en el banco)
# Voz (local): Además[0.12] usamos[0.68] Inteligencia[0.86] Artificial[1.87] y[2.59] un[2.67] CRM[2.99] para[3.58] poder[3.85]
#   gestionar[4.00] mejor[4.91] cada[5.33] oportunidad[5.41] de[6.00] venta[6.24]
# Silueta: 0.70–3.40. Cabeza en y≈710, pelo desde y≈575.
comp("s4", D[4], """
    #s4-cam, #s4-cam2 { transform-origin: 540px 700px; }
    #s4-glow { top: 330px; }
    #s4-crm { position: absolute; left: 0; width: 1080px; top: 300px; text-align: center; font-family: "Inter Tight", sans-serif; font-weight: 900;
      font-size: 400px; line-height: 1; letter-spacing: -0.06em; color: #fff; opacity: 0;
      text-shadow: 0 0 50px rgba(255,255,255,.25), 0 12px 40px rgba(0,0,0,.35); }""", f"""
    <div class="cam" id="s4-cam">{vid("s4-v", V(4), 0, D[4], 'data-track-index="0"')}</div>
    <div class="layer" id="s4-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s4-glow"></div>
      {stk("s4-a", "además, usamos", "Inteligencia", 360, 175, smsize=56)}
      <div id="s4-crm">CRM</div>
    </div>
    <div class="cam" id="s4-cam2">{vid("s4-cut", SIL(4), 0.70, 2.70, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {broll("s4-br", "mixkit_41183", 3.90, 5.30)}
    {stk("s4-a2", "", "Artificial", 1260, 175, cls="v", bar=True)}
    {ico("s4-i1", P_CHIP, "left:800px;top:1060px;width:180px;height:180px;z-index:8")}
    {stk("s4-yun", "", "y un", 1300, 90)}
    {stk("s4-b", "para gestionar mejor", "cada oportunidad", 1240, 118)}
    {stk("s4-b2", "", "de venta", 1440, 118, cls="v", bar=True)}
    <div class="flash" id="s4-fl"></div>""", f"""
      ENTER(tl, ["#s4-cam", "#s4-cam2"], "#s4-fl", "540px 700px", 1.06);
      tl.to(["#s4-cam", "#s4-cam2"], {{ scale: 1.12, duration: 2.6, ease: "none" }}, 0.34);
      SM(tl, "#s4-a", 0.12);
      GLOW(tl, "#s4-glow", 0.86, 1.3);
      BG(tl, "#s4-a", 0.86, 0.035);
      BG(tl, "#s4-a2", 1.87, 0.03);
      DRAW(tl, "#s4-i1", 1.95, 0.6);
      KO(tl, "#s4-a", 2.45); KO(tl, "#s4-a2", 2.45); FADE(tl, "#s4-i1", 2.45);
      BG(tl, "#s4-yun", 2.59, 0.05);
      tl.to(["#s4-cam", "#s4-cam2"], {{ scale: 1.3, duration: 0.3, ease: "expo.out" }}, 2.97);
      tl.fromTo("#s4-crm", {{ opacity: 0, scale: 1.5, filter: "blur(26px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }}, 2.99);
      tl.fromTo("#s4-fl", {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 2.99);
      FADE(tl, ["#s4-crm"], 3.30); KO(tl, "#s4-yun", 3.30);
      tl.to(["#s4-cam", "#s4-cam2"], {{ scale: 1.16, duration: 0.4, ease: "expo.out" }}, 3.55);
      SM(tl, "#s4-b", 3.58); BG(tl, "#s4-b", 5.33, 0.02);
      BR(tl, "#s4-br", 3.90, 5.30);
      BG(tl, "#s4-b2", 6.00, 0.03);""")

# ---------------------------------------------------------------- S5 · no basta con publicarla (T5, sentado, plano medio)
# Voz (local): Porque[0.00] para[0.69] poder[0.79] vender[1.14] tu[1.82] propiedad[1.90] no[2.76] basta[2.85] solo[3.35] con[3.54]
#   publicarla[3.74] necesitas[4.54] fijar[5.16] el[5.75] precio[5.92] correcto[6.21] llegar[6.77] a los[7.44] compradores[7.69]
#   adecuados[8.14] y[8.88] hacer[9.12] seguimiento[9.17] a[9.94] cada[10.15] interesado[10.23]
comp("s5", D[5], """
    #s5-cam { transform-origin: 540px 700px; }
    #s5-p1 { top: 1180px; } #s5-p2 { top: 1340px; } #s5-p3 { top: 1500px; }""", f"""
    <div class="cam" id="s5-cam">{vid("s5-v", V(5), 0, D[5], 'data-track-index="0"')}</div>
    {stk("s5-a", "porque para poder", "vender tu propiedad", 1200, 100)}
    {stk("s5-b", "no basta solo", "con publicarla", 1180, 150, bar=True)}
    {stk("s5-n", "", "necesitas", 300, 120)}
    <div class="pill" id="s5-p1">{CHECK}<div class="tx">fijar el <b>precio correcto</b></div></div>
    <div class="pill" id="s5-p2">{CHECK}<div class="tx">los <b>compradores adecuados</b></div></div>
    <div class="pill" id="s5-p3">{CHECK}<div class="tx"><b>seguimiento</b> a cada interesado</div></div>
    <div class="flash" id="s5-fl"></div>""", f"""
      ENTER(tl, "#s5-cam", "#s5-fl", "540px 700px", 1.06);
      tl.to("#s5-cam", {{ scale: 1.12, duration: 2.4, ease: "none" }}, 0.34);
      SM(tl, "#s5-a", 0.0); BG(tl, "#s5-a", 1.14, 0.025);
      KO(tl, "#s5-a", 2.60);
      // «no basta solo con publicarla»: golpe de zoom
      tl.to("#s5-cam", {{ scale: 1.36, duration: 0.3, ease: "expo.out" }}, 2.74);
      tl.to("#s5-cam", {{ scale: 1.4, duration: 1.5, ease: "none" }}, 3.04);
      SM(tl, "#s5-b", 2.76); BG(tl, "#s5-b", 3.54, 0.025);
      KO(tl, "#s5-b", 4.36);
      tl.to("#s5-cam", {{ scale: 1.1, duration: 0.4, ease: "expo.out" }}, 4.5);
      tl.to("#s5-cam", {{ scale: 1.16, duration: 6.4, ease: "none" }}, 4.9);
      BG(tl, "#s5-n", 4.54, 0.035);
      PILL(tl, "#s5-p1", 5.16);
      PILL(tl, "#s5-p2", 7.44);
      PILL(tl, "#s5-p3", 9.12);""")

# ---------------------------------------------------------------- S6 · Cusco, escríbenos (T6, de pie, plano medio)
# Voz (local): Así[0.19] que[0.28] si[0.43] quieres[0.51] vender[0.82] tu[1.40] propiedad[1.53] en[2.08] Cusco[2.18] escríbenos[2.92]
#   y[3.76] descubre[3.85] cómo[4.33] podemos[4.63] ayudarte[5.32]
# Silueta: 1.95–3.10. Cabeza en y≈560, pelo desde y≈385.
comp("s6", D[6], """
    #s6-cam, #s6-cam2 { transform-origin: 540px 560px; }
    #s6-glow { top: 160px; }""", f"""
    <div class="cam" id="s6-cam">{vid("s6-v", V(6), 0, D[6], 'data-track-index="0"')}</div>
    <div class="layer" id="s6-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s6-glow"></div>
      {stk("s6-b", "en", "Cusco", 170, 300, cls="v")}
    </div>
    <div class="cam" id="s6-cam2">{vid("s6-cut", SIL(6), 1.95, 1.15, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {broll("s6-br", "mixkit_4915", 2.90, 3.70, top=330)}
    {ico("s6-pin", P_PIN, "left:800px;top:700px;width:170px;height:170px;z-index:8")}
    {stk("s6-a", "así que si quieres", "vender tu propiedad", 1220, 100)}
    {stk("s6-c", "", "escríbenos", 1220, 190, bar=True)}
    {ico("s6-msg", P_MENSAJE, "left:780px;top:1040px;width:190px;height:190px;z-index:8")}
    {stk("s6-d", "y descubre cómo", "podemos ayudarte", 1220, 108, cls="v", bar=True)}
    <div class="flash" id="s6-fl"></div>""", f"""
      ENTER(tl, ["#s6-cam", "#s6-cam2"], "#s6-fl", "540px 560px", 1.1);
      tl.to(["#s6-cam", "#s6-cam2"], {{ scale: 1.18, duration: 1.6, ease: "none" }}, 0.34);
      SM(tl, "#s6-a", 0.19); BG(tl, "#s6-a", 0.82, 0.025);
      KO(tl, "#s6-a", 1.95);
      tl.to(["#s6-cam", "#s6-cam2"], {{ scale: 1.3, duration: 0.3, ease: "expo.out" }}, 2.05);
      SM(tl, "#s6-b", 2.08);
      GLOW(tl, "#s6-glow", 2.18, 0.8);
      BG(tl, "#s6-b", 2.18, 0.05);
      DRAW(tl, "#s6-pin", 2.3, 0.5);
      KO(tl, "#s6-b", 2.86); FADE(tl, "#s6-pin", 2.86);
      tl.to(["#s6-cam", "#s6-cam2"], {{ scale: 1.16, duration: 0.35, ease: "expo.out" }}, 2.9);
      BG(tl, "#s6-c", 2.92, 0.03);
      DRAW(tl, "#s6-msg", 3.0, 0.55);
      KO(tl, "#s6-c", 3.66); FADE(tl, "#s6-msg", 3.66);
      BR(tl, "#s6-br", 2.90, 3.70);
      SM(tl, "#s6-d", 3.80); BG(tl, "#s6-d", 4.63, 0.025);
      tl.to(["#s6-cam", "#s6-cam2"], {{ scale: 1.22, duration: {round(D[6] - 3.8, 3)}, ease: "none" }}, 3.8);
      tl.to("#s6-fl", {{ opacity: 1, duration: 0.22, ease: "power2.in" }}, {round(D[6] - 0.22, 3)});""")

# ---------------------------------------------------------------- S7 · cierre: imagen del usuario (la misma de todos los vídeos)
comp("s7", CIERRE, """
    #root { background: #5cc3b5; }
    #s7-img { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }""", """
    <img id="s7-img" data-layout-allow-overflow src="assets/img/cierre-habita-usuario.png" alt="Habita.pe · Vende rápido, compra inteligente · 917 442 678 · www.habita.pe">
    <div class="flash" id="s7-fl"></div>""", f"""
      tl.fromTo("#s7-img", {{ scale: 1.14, filter: "blur(16px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s7-img", {{ scale: 1.035, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      tl.fromTo("#s7-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.4, ease: "power2.out", immediateRender: false }}, 0);""")

# ---------------------------------------------------------------- index
FIN_VOZ = round(START[6] + D[6], 4)
TOTAL = round(FIN_VOZ + CIERRE, 4)
AUDIO = "assets/audio/mezcla_v003.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 7))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — 3 errores al vender (material V1, v004)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #070c09; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v004.py -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música del usuario (atenuada bajo la voz) + efectos de la carpeta «SFX 1» igualados -->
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
