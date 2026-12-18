"""Genera las composiciones HyperFrames del vídeo 1 (material V1): «3 errores al vender tu propiedad», versión v004.

v005 (pedido del usuario, 18-12-2026): 0:07 toma de una casa bonita (Mixkit 4029) en la tarjeta de «fotos»; 0:19 tomas de
marketing (pizarra: Mixkit 9069 y 8932) en lugar del reloj de arena; 0:21 entrada nueva del logo (barrido de luz verde que lo revela
y anillo); 0:24–0:28 animación de métricas (vistas, guardados, mensajes subiendo) en lugar de la toma del celular; el vídeo termina
en 0:29 con la tarjeta final (edl_v005.json, sin T4–T6); música Mixkit «Motivating Mornings» y efectos más exactos y altos (mezcla_v004).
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
      // métrica: la fila entra, la barra crece y cada cifra gira como un odómetro hasta su valor (solo transformaciones: seek seguro)
      const MET = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.35, ease: "expo.out", immediateRender: false }, a);
        tl.fromTo(sel + " svg *", { strokeDasharray: 600, strokeDashoffset: 600 }, { strokeDashoffset: 0, duration: 0.5, ease: "power2.out", immediateRender: false }, a + 0.05);
        tl.fromTo(sel + " .barra i", { scaleX: 0.04 }, { scaleX: 1, duration: b - a, ease: "power2.out", immediateRender: false }, a);
        document.querySelectorAll(sel + " .tira").forEach((el) => {
          tl.fromTo(el, { y: 0 }, { y: -96 * Number(el.dataset.p), duration: b - a - 0.15 * Number(el.dataset.k), ease: "power3.out", immediateRender: false }, a + 0.1); });
        tl.fromTo(sel + " .sube", { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }, b - 0.5); };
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


def MROW(id_, icon, label, value, top):
    """Fila de métrica con odómetro: cada cifra es una tira 0-9 repetida; las de la derecha dan más vueltas."""
    txt = f"{value:,}".replace(",", " ")
    cols, k = [], 0
    digs = [c for c in txt if c.isdigit()]
    for c in txt:
        if not c.isdigit():
            cols.append(f'<span class="fx" style="width:.28em">&nbsp;</span>'); continue
        pos = len(digs) - 1 - k  # 0 = unidades
        vueltas = min(3, pos == 0 and 3 or pos == 1 and 2 or 1)
        p = 10 * (vueltas - 1) + int(c) if vueltas > 1 else int(c)
        tira = "".join(f"<span>{d % 10}</span>" for d in range(10 * vueltas))
        cols.append(f'<span class="col"><span class="tira" data-p="{p}" data-k="{min(pos, 2)}">{tira}</span></span>')
        k += 1
    return (f'<div class="mrow" id="{id_}" style="top:{top}px"><svg viewBox="0 0 200 200">{icon}</svg>'
            f'<div class="lb">{label}</div><div class="num">{"".join(cols)}</div><div class="sube">▲</div>'
            f'<div class="barra"><i></i></div></div>')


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
P_OJO = '<path d="M14 100 C50 44 150 44 186 100 C150 156 50 156 14 100 Z"/><circle cx="100" cy="100" r="30"/>'
P_GUARDA = '<path d="M52 24 L148 24 L148 178 L100 140 L52 178 Z"/>'
P_MSJ = '<path d="M30 40 L170 40 C176 40 180 44 180 50 L180 126 C180 132 176 136 170 136 L84 136 L46 168 L50 136 L30 136 C24 136 20 132 20 126 L20 50 C20 44 24 40 30 40 Z"/><path d="M56 78 L144 78 M56 102 L120 102"/>'
CHECK = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="40"/><path d="M30 52 L45 66 L72 36"/></svg>'

E = json.loads((R.parent.parent / "edl_v005.json").read_text())["segmentos"]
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
    #s2-card { left: 90px; top: 1170px; width: 900px; height: 506px; }
    #s2-card .etq { position: absolute; left: 24px; bottom: 22px; padding: 10px 22px; border-radius: 30px; background: rgba(5,8,6,.6);
      font-family: "Inter Tight", sans-serif; font-weight: 700; font-size: 34px; color: #5ee28f; letter-spacing: -.01em; }
    #s2-card2 { left: 150px; top: 1180px; width: 780px; height: 520px; }
    #s2-mk1, #s2-mk2 { background: transparent; }
    .velo { position: absolute; inset: 0; opacity: 0; pointer-events: none;
      background: linear-gradient(90deg, rgba(5,8,6,.86) 0%, rgba(5,8,6,.68) 60%, rgba(5,8,6,.5) 100%); }
    .s2-gente { width: 150px; height: 150px; top: 1320px; }
    .tachado { position: absolute; height: 10px; border-radius: 5px; background: #ff5a4f; transform: scaleX(0); transform-origin: 0 50%;
      box-shadow: 0 0 16px rgba(255,90,79,.5); z-index: 9; }""", f"""
    <div class="oscuro"></div>
    <div class="reticula" id="s2-ret"></div>
    <div class="broll" id="s2-mk1" data-layout-allow-occlusion>{vid("s2-mk1-v", "assets/broll/mixkit_9069_v.mp4", 9.39, 2.75)}</div>
    <div class="broll" id="s2-mk2" data-layout-allow-occlusion>{vid("s2-mk2-v", "assets/broll/mixkit_8932_v.mp4", 11.7, 2.35)}</div>
    <div class="velo" id="s2-velo"></div>
    <div class="flash" id="s2-fl"></div>
    {NUM(1, "01")}{NUM(2, "02")}{NUM(3, "03")}
    {ico("s2-i1", P_CAMARA, "left:730px;top:300px;width:240px;height:240px")}
    {ico("s2-i2", P_ETIQUETA, "left:730px;top:300px;width:240px;height:240px")}
    {stk("s2-a1", "publicarla con", "fotos", 700, 230, cls="left")}
    {stk("s2-a2", "que no muestran su", "verdadero potencial", 990, 112, cls="left v")}
    <div class="card" id="s2-card">{vid("s2-cam", "assets/broll/mixkit_4029.mp4", 0.85, 3.7)}</div>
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
      tl.fromTo("#s2-card", {{ opacity: 0, y: 90, scale: 0.9, rotate: -4 }}, {{ opacity: 1, y: 0, scale: 1, rotate: -2, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0.85);
      tl.to("#s2-card", {{ rotate: 1, scale: 1.03, duration: 3.1, ease: "none" }}, 1.35);
      tl.fromTo("#s2-cam", {{ scale: 1.0 }}, {{ scale: 1.12, duration: 3.6, ease: "none", immediateRender: false }}, 0.85);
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
      // fondo: tomas de marketing (pizarra, reunión) con velo oscuro a la izquierda para leer el texto
      tl.fromTo("#s2-mk1", {{ opacity: 0, scale: 1.12, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out", immediateRender: false }}, 9.39);
      tl.to("#s2-mk1", {{ scale: 1.06, duration: 2.0, ease: "none" }}, 9.74);
      tl.fromTo("#s2-velo", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, immediateRender: false }}, 9.39);
      tl.fromTo("#s2-mk2", {{ opacity: 0, x: 140, filter: "blur(12px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: 0.3, ease: "expo.out", immediateRender: false }}, 11.7);
      tl.set("#s2-mk1", {{ opacity: 0 }}, 12.0);
      tl.to("#s2-mk2", {{ scale: 1.06, duration: 2.0, ease: "none" }}, 12.0);
      SM(tl, "#s2-c1", 9.84); BG(tl, "#s2-c1", 10.36);
      SM(tl, "#s2-c2", 10.99); BG(tl, "#s2-c2", 11.47);
      SM(tl, "#s2-c3", 11.92); BG(tl, "#s2-c3", 12.13);
      SM(tl, "#s2-c4", 12.75); BG(tl, "#s2-c4", 13.12);
      tl.to("#s2-t1", {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, 12.55);
      tl.to("#s2-t2", {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, 13.55);
      tl.to(["#s2-n3", "#s2-c1", "#s2-c2", "#s2-c3", "#s2-c4", "#s2-mk2", "#s2-velo", "#s2-t1", "#s2-t2"], {{ filter: "blur(16px)", opacity: 0, duration: 0.2, ease: "power2.in" }}, {round(D[2] - 0.2, 3)});""")

# ---------------------------------------------------------------- S3 · Habita.pe: vídeos, anuncios, promoción (T3, de pie, plano medio)
# Voz (local): En[0.12] Habita.pe[0.24] creamos[1.39] videos[2.29] profesionales[2.84] lanzamos[3.87] anuncios[4.54] segmentados[5.07]
#   y[6.15] promocionamos[6.28] tu[6.94] propiedad[7.06] para[7.63] llegar[7.98] a[8.34] potenciales[8.49] compradores[9.27]
# Silueta: 2.10–4.00. Cabeza en y≈365, pelo desde y≈250.
comp("s3", D[3], """
    #s3-cam, #s3-cam2 { transform-origin: 540px 420px; }
    #s3-glow { top: 40px; }
    #s3-logo { position: absolute; left: 240px; top: 1300px; width: 600px; height: 195px; object-fit: contain; opacity: 0; z-index: 8;
      filter: drop-shadow(0 6px 24px rgba(0,0,0,.45)); }
    #s3-lw { position: absolute; left: 240px; top: 1300px; width: 600px; height: 195px; z-index: 8; }
    #s3-lw #s3-logo { left: 0; top: 0; }
    #s3-luz { position: absolute; top: 1270px; left: 0; width: 70px; height: 255px; z-index: 9; opacity: 0; border-radius: 35px;
      background: linear-gradient(90deg, rgba(94,226,143,0), rgba(220,255,230,.95), rgba(94,226,143,0)); filter: blur(6px); }
    #s3-anillo { position: absolute; left: 290px; top: 1148px; width: 500px; height: 500px; border-radius: 50%; z-index: 7; opacity: 0;
      border: 6px solid #3fd277; box-shadow: 0 0 40px rgba(63,210,119,.6), inset 0 0 40px rgba(63,210,119,.35); }
    #s3-met { position: absolute; inset: 0; opacity: 0; z-index: 7; overflow: hidden; }
    .mpanel { position: absolute; left: 90px; top: 700px; width: 900px; height: 900px; border-radius: 44px;
      background: rgba(10,18,13,.72); border: 2px solid rgba(255,255,255,.14); box-shadow: 0 40px 90px rgba(0,0,0,.55); }
    .mrow { position: absolute; left: 50px; width: 800px; height: 210px; opacity: 0; font-family: "Inter Tight", sans-serif; color: #fff; }
    .mrow svg { position: absolute; left: 0; top: 20px; width: 120px; height: 120px; overflow: visible; }
    .mrow svg * { fill: none; stroke: #3fd277; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }
    .mrow .lb { position: absolute; left: 150px; top: 14px; font-weight: 500; font-size: 44px; color: rgba(255,255,255,.72); }
    .mrow .num { position: absolute; left: 150px; top: 66px; height: 96px; overflow: hidden; font-weight: 800; font-size: 92px; line-height: 96px;
      letter-spacing: -.03em; display: flex; font-variant-numeric: tabular-nums; }
    .mrow .num .col { display: block; height: 96px; overflow: hidden; }
    .mrow .num .tira { display: block; }
    .mrow .num .tira span, .mrow .num .fx { display: block; height: 96px; }
    .mrow .sube { position: absolute; right: 0; top: 72px; font-weight: 800; font-size: 46px; color: #5ee28f; opacity: 0; }
    .mrow .barra { position: absolute; left: 150px; top: 180px; width: 650px; height: 12px; border-radius: 6px; background: rgba(255,255,255,.12); overflow: hidden; }
    .mrow .barra i { position: absolute; inset: 0; border-radius: 6px; background: linear-gradient(90deg, #23a74f, #5ee28f); transform-origin: 0 50%; }
    #s3-en { position: absolute; left: 240px; top: 1240px; width: 600px; text-align: center; font-family: "Inter Tight", sans-serif; font-weight: 300;
      font-size: 60px; color: #fff; opacity: 0; z-index: 8; text-shadow: 0 0 26px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.55); }""", f"""
    <div class="cam" id="s3-cam">{vid("s3-v", V(3), 0, D[3], 'data-track-index="0"')}</div>
    <div class="layer" id="s3-behind" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="glow" id="s3-glow"></div>
      {stk("s3-a", "creamos", "Videos", 90, 290)}
    </div>
    <div class="cam" id="s3-cam2">{vid("s3-cut", SIL(3), 2.10, 1.90, 'data-track-index="1" data-layout-allow-occlusion')}</div>
    {broll("s3-br1", "mixkit_44644", 3.00, 3.75, top=330)}
    <div id="s3-met" data-layout-allow-occlusion data-layout-allow-overlap>
      <div class="oscuro"></div><div class="reticula" id="s3-ret"></div>
      <div class="mpanel"></div>
      {MROW("s3-m1", P_OJO, "vistas", 12480, 760)}
      {MROW("s3-m2", P_GUARDA, "guardados", 1260, 1040)}
      {MROW("s3-m3", P_MSJ, "mensajes", 318, 1320)}
    </div>
    {broll("s3-br3", "mixkit_36087", 8.40, 10.20, top=300)}
    <div id="s3-en">en</div>
    <div id="s3-anillo"></div>
    <div id="s3-lw"><img id="s3-logo" src="assets/img/logo-habita-blanco-recorte.png" alt="Habita.pe"></div>
    <div id="s3-luz"></div>
    {stk("s3-a2", "", "profesionales", 1240, 150, cls="v", bar=True)}
    {ico("s3-i1", P_VIDEO, "left:440px;top:1480px;width:200px;height:200px;z-index:8")}
    {stk("s3-b", "lanzamos", "anuncios", 170, 190)}
    {stk("s3-b2", "", "segmentados", 420, 130, cls="v", bar=True)}
    {ico("s3-i2", P_DIANA, "left:800px;top:150px;width:170px;height:170px;z-index:8")}
    {stk("s3-c", "promocionamos", "tu propiedad", 200, 150)}
    {stk("s3-d", "para llegar a", "potenciales", 1180, 175)}
    {stk("s3-d2", "", "compradores", 1400, 160, cls="v", bar=True)}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", "540px 420px", 1.08);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.14, duration: 6.0, ease: "none" }}, 0.34);
      tl.fromTo("#s3-en", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out", immediateRender: false }}, 0.12);
      // logo: un barrido de luz verde lo revela de izquierda a derecha, anillo que se expande y leve flotación
      tl.set("#s3-logo", {{ opacity: 1 }}, 0.2);
      tl.fromTo("#s3-lw", {{ clipPath: "inset(0% 100% 0% 0%)", scale: 0.92 }}, {{ clipPath: "inset(0% 0% 0% 0%)", scale: 1, duration: 0.42, ease: "power3.inOut", immediateRender: false }}, 0.2);
      tl.fromTo("#s3-luz", {{ opacity: 1, x: 200 }}, {{ opacity: 1, x: 860, duration: 0.42, ease: "power3.inOut", immediateRender: false }}, 0.2);
      tl.to("#s3-luz", {{ opacity: 0, duration: 0.12 }}, 0.6);
      tl.fromTo("#s3-anillo", {{ opacity: 0.9, scale: 0.3 }}, {{ opacity: 0, scale: 1.25, duration: 0.6, ease: "expo.out", immediateRender: false }}, 0.62);
      tl.fromTo("#s3-lw", {{ y: 0 }}, {{ y: -10, scale: 1.04, duration: 0.6, ease: "sine.inOut", immediateRender: false }}, 0.64);
      FADE(tl, ["#s3-lw", "#s3-en"], 1.25);
      SM(tl, "#s3-a", 1.39);
      GLOW(tl, "#s3-glow", 2.29, 1.4);
      BG(tl, "#s3-a", 2.29, 0.05);
      BG(tl, "#s3-a2", 2.84, 0.02);
      DRAW(tl, "#s3-i1", 3.0, 0.5);
      KO(tl, "#s3-a", 3.72); KO(tl, "#s3-a2", 3.72); FADE(tl, "#s3-i1", 3.72);
      // 3.87–7.58 · métricas subiendo (vistas, guardados, mensajes) mientras dice «lanzamos anuncios… promocionamos tu propiedad»
      tl.fromTo("#s3-met", {{ opacity: 0, scale: 1.08, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.32, ease: "expo.out", immediateRender: false }}, 3.82);
      tl.fromTo("#s3-ret", {{ y: 0 }}, {{ y: 120, duration: 3.8, ease: "none", immediateRender: false }}, 3.82);
      SM(tl, "#s3-b", 3.87); BG(tl, "#s3-b", 4.54);
      BG(tl, "#s3-b2", 5.07, 0.02);
      DRAW(tl, "#s3-i2", 4.9, 0.6);
      MET(tl, "#s3-m1", 4.60, 7.40); MET(tl, "#s3-m2", 4.85, 7.40); MET(tl, "#s3-m3", 5.10, 7.40);
      KO(tl, "#s3-b", 6.0); KO(tl, "#s3-b2", 6.0); FADE(tl, "#s3-i2", 6.0);
      SM(tl, "#s3-c", 6.28); BG(tl, "#s3-c", 7.06);
      KO(tl, "#s3-c", 7.55);
      tl.to("#s3-met", {{ opacity: 0, scale: 0.96, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, 7.5);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.14, duration: 0.35, ease: "expo.out" }}, 7.63);
      SM(tl, "#s3-d", 7.63); BG(tl, "#s3-d", 8.49);
      BG(tl, "#s3-d2", 9.27, 0.025);
      BR(tl, "#s3-br1", 3.00, 3.75); BR(tl, "#s3-br3", 8.40, 10.20);""")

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
FIN_VOZ = round(START[3] + D[3], 4)
TOTAL = round(FIN_VOZ + CIERRE, 4)
AUDIO = "assets/audio/mezcla_v004.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{START[i]}" data-duration="{D[i]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 4))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Reel Habita.pe — 3 errores al vender (material V1, v005)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #070c09; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Escenas: una por toma (EDL: ../../edl.json). Generado por construir_v005.py -->
{scenes}
      <div id="s7" data-composition-id="s7" data-composition-src="compositions/s7.html" data-start="{FIN_VOZ}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
      <!-- Voz + música Mixkit «Motivating Mornings» (bajo la voz) + efectos de la carpeta «SFX 1» -->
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
