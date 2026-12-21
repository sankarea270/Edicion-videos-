"""High Academy · vídeo 2 «Capo de capos en historia» (profe Miguel Monroy), v011.

v011 (pedido del cliente sobre v010: «agrega efectos de sonido, cambia el meme de "lo logró, señor" por uno más acorde, también
efectos de cámara, animaciones y efectos avanzados modernos, no robóticos, diseño profesional»):
- Meme 1 sin la toma ajena que se colaba al final (último cuadro de Derbez congelado). Meme 2 nuevo (edl_v011.json, montar_v011.py): tras «…asegures tu ingreso a la UNSAAC», «El futuro es hoy, ¿oíste, viejo?».
- Cámara orgánica: las tomas del profe flotan como cámara en mano (deriva suave por suma de senos, determinista), el arranque
  enfoca (rack focus) y los golpes de zoom tiemblan amortiguándose (no un vaivén mecánico).
- Transiciones variadas con motivo: whip pan (barrido de cámara con desenfoque de movimiento) al ir y volver de los memes,
  zoom a través de la tarjeta del meme 1 hacia T2, y franjas de la marca en T2→meme 2 y hacia el cierre.
- Fugas de luz cálidas en las entradas y en los golpes; viñeta y grano fino de cine sobre las tomas del profe.
- Subtítulos que giran en 3D palabra a palabra y salen desenfocándose; tarjetas de meme que flotan.

v010 (pedido del cliente: «efectos más modernos… mezclando con el estilo del vídeo 1, moderno llamativo», referencia ref04
[Pinterest 935904366338892377]; «los memes ponlos acordes al caso»; música del usuario):
- Memes de la recopilación de YouTube que entregó el usuario (edl_v010.json, montar_v010.py), con frase completa y sin groserías:
  tras «…la academia más exclusiva del Cusco», Derbez «¡Ah, caray! Eso sí me interesa.»; tras «…tu ingreso a la UNSAAC»,
  Megamente «¡Lo logró, señor! ¿Lo logré?».
- Se mantiene el estilo del vídeo 1 (Poppins, subtítulos blancos a la altura del ombligo con palabra clave amarilla, palabras
  grandes detrás de la cabeza, logo, escudo, cierre). De ref04 se toma el movimiento moderno:
  · subtítulos cinéticos palabra a palabra con pesos mezclados (palabras de enlace más finas y pequeñas, clave en 900);
  · palabra roja en cursiva con glitch (separación RGB entrecortada) en «exclusiva», «UNSAAC» y EXCLUSIVOS;
  · icono del logo junto a la palabra («a la academia» + estrella de High Academy);
  · memes como tarjetas 3D con brillo que barre, sobre fondo oscuro con grano (cortes a planos oscuros con grano de ref04),
    con su frase en subtítulo cinético;
  · transiciones con franjas de los colores de la marca que barren la pantalla (en lugar del destello blanco).
- Audio mezcla_v010.wav (música del usuario, efectos modernos sintetizados y sincronizados, memes solo con sus voces).

v009 (pedido del cliente: «con esta referencia [Pinterest, REFERENCIAS/ref03], pero fiel al estilo del vídeo 1; cambia las
tomas de memes: memes peruanos sin groserías pero divertidos»):
- Memes nuevos (edl_v009.json, montar_v009.py): policía «¿Usted cree que esto es una payasada?» (fila de payasos) y
  «Al fondo hay sitio» «¡Señor Peter, a bailar!» (el mayordomo bailando).
- Aspecto idéntico al vídeo 1 (tipografía, colores, subtítulos blancos con palabra clave amarilla, titulares sin borde, sin
  resplandor ni fondos). De la referencia se toma SOLO el movimiento:
  · palabras grandes detrás de la cabeza: entran barridas con desenfoque de movimiento y las letras que faltan se completan
    (como «p_wer → power» de la referencia); salen barridas hacia el otro lado;
  · cortes: barrido lateral con desenfoque al entrar cada toma y destello de luz al salir (transiciones de la referencia);
  · memes: entran barridos desde el lado, con desenfoque, y un golpe corto.
- Audio mezcla_v009.wav (memes solo con sus voces; música del reel de vuelta en «¡a bailar!»).

v008: = v007 con los memes cortados en frases completas (edl_v008.json): niño «¿Qué pasa, causa? ¡Gaaa!» y «¡Papi! ¿Qué haces aquí?».

v007: imagen idéntica a v006; audio mezcla_v007.wav (memes solo con sus voces, sin música de fondo; pedido del cliente).

v006 (pedido del cliente: «mantén el estilo del vídeo 1 entregado, la tipografía y más; solo cambia los colores a unos que
contrasten para no perderse»): todo idéntico al vídeo 1 (CSS base igual: subtítulos blancos con palabra clave amarilla y sombra,
titulares sin borde, sin resplandor ni fondos). Solo cambian de color los dos titulares que se perdían en la lona morada:
DE CAPOS azul → MARRÓN de la marca (#8F331E) y EXCLUSIVOS morado → ROJO de la marca (#E51D27). CAPO (rojo) y AMAUTA (verde) ya se
leían y no se tocan. Elección medida sobre el fondo real de cada titular (ΔE2000 y contraste de luminancia por píxel de letra).
Memes de v005 (distintos al vídeo 1). Audio mezcla_v005.wav.

v003 (pedido del cliente): vuelve el estilo del vídeo 1 de High Academy (el de v001), con memes, música y efectos del vídeo 2
(efectos de v002, al pulso de la música y afinados). Los momentos fuertes se movieron a los golpes de la música (ritmo.py):
CAPO 1.227, DE CAPOS 1.483, acercamientos 3.271 / 3.536 / 2.828, estrella 5.23, check 5.858, escudo 6.368, EXCLUSIVOS 2.828.
Tipografía idéntica al vídeo 1 (pedido del cliente): titulares detrás de la cabeza SIN borde blanco y subtítulos solo con sombra.
Tiempos de T3 corregidos con Parakeet + energía («no» 1.19, «pero» 2.3).

v001: Genera compositions/ e index.html.

Mismo estilo de marca que el vídeo 1 (aprobado en v005): plano entero, subtítulos blancos Poppins a la altura del ombligo
con palabra clave en amarillo, palabras grandes detrás de la cabeza (ahora con contorno blanco para leerse sobre la lona
morada), logo de High Academy sin disco blanco, escudo de la UNSAAC arriba cuando la voz dice «UNSAAC» (abajo solo texto),
memes peruanos del usuario distintos a los del vídeo 1 y cierre del cliente de 6 s.
Regla del cliente: la misma palabra no se repite arriba y abajo a la vez.
El color de las tomas no se toca. Datos: solo lo que dice la voz y la imagen de cierre.
Montaje: ../../edl.json (montar_edl.py). Palabras: ../../01_transcripcion/palabras_montaje.json.
"""
import pathlib

R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)

AZUL, VERDE, ROJO, AMARILLO, MORADO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E", "#610074"
MARRON = "#8F331E"   # marrón del logo (MARCA.md)
import json as _json
EDL = _json.loads((R.parent.parent / "edl_v011.json").read_text())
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
      white-space: nowrap; opacity: 0; text-shadow: 0 10px 30px rgba(0,0,0,.18); }
    .tras .c { display: inline-block; }
    /* subtítulo a la altura del ombligo */
    .sub { position: absolute; left: 60px; width: 960px; top: 1150px; text-align: center; color: #fff; font-weight: 800; font-size: 74px;
      line-height: 1.05; letter-spacing: -0.01em; opacity: 0;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55); }
    .sub b { color: """ + AMARILLO + """; font-weight: 900; font-size: 1.1em; }
    /* v010 (ref04): palabra a palabra, pesos mezclados, palabra roja en cursiva con glitch, icono del logo junto a la palabra */
    .sub .w { display: inline-block; margin: 0 .11em; }
    .sub .l { font-weight: 600; font-size: .8em; }
    .sub i { display: inline-block; color: """ + ROJO + """; font-style: italic; font-weight: 900; font-size: 1.2em; letter-spacing: -0.02em;
      text-shadow: 0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55); }
    .sub .mini { height: 1.2em; width: auto; vertical-align: -0.24em; margin-left: .12em; }
    /* v011: cámara en mano, fugas de luz, viñeta y grano de cine */
    .hh { position: absolute; inset: 0; transform: scale(1.04); }
    .leak { position: absolute; left: -300px; top: -200px; width: 1680px; height: 2320px; z-index: 35; pointer-events: none; opacity: 0; mix-blend-mode: screen;
      background: radial-gradient(circle at 28% 36%, rgba(255,176,72,.9) 0%, rgba(255,140,50,0) 30%), radial-gradient(circle at 72% 62%, rgba(229,29,39,.55) 0%, rgba(229,29,39,0) 34%), radial-gradient(circle at 50% 20%, rgba(249,209,78,.5) 0%, rgba(249,209,78,0) 26%); }
    .cine { position: absolute; inset: 0; z-index: 30; pointer-events: none; background: radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 58%, rgba(0,0,0,.26) 100%); }
    .gr2 { position: absolute; left: -80px; top: -80px; width: 1240px; height: 2080px; z-index: 31; pointer-events: none; opacity: .07; mix-blend-mode: overlay;
      background: url("assets/img/grano_v010.png"); background-size: 540px 960px; }
    .sub { perspective: 700px; }
    .sub .w { transform-origin: 50% 100%; }
    .franjas { position: absolute; inset: 0; z-index: 40; pointer-events: none; overflow: hidden; }
    .franjas span { position: absolute; top: -120px; width: 362px; height: 2160px; transform: skewX(-12deg) scaleX(0); }
    .flash { position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }
    .barra { position: absolute; left: 0; width: 1080px; height: 0; background: #000; z-index: 25; }
    .ico { position: absolute; overflow: visible; opacity: 0; filter: drop-shadow(0 4px 12px rgba(0,0,0,.35)); z-index: 12; }
    .ico path, .ico circle, .ico rect, .ico polyline { fill: none; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }
    .sticker { position: absolute; z-index: 14; padding: 14px 34px 18px; border-radius: 18px; font-weight: 900; white-space: nowrap; opacity: 0;
      box-shadow: 0 12px 0 rgba(0,0,0,.85); border: 6px solid #111; }"""

JS = """
      // entrada de cada toma: zoom que se asienta con un destello corto
      // v009 (referencia): la toma entra barrida desde la derecha con desenfoque de movimiento y se asienta
      // v010: sin destello blanco; las franjas de la marca destapan la toma (FR_IN)
      const ENTER = (tl, cams, fl, s0) => {
        tl.fromTo(cams, { x: 90, scale: s0 + 0.18, filter: "blur(18px) brightness(1.25)" }, { x: 0, scale: s0, filter: "blur(0px) brightness(1)", duration: 0.34, ease: "expo.out", immediateRender: false }, 0); };
      // v010: franjas de colores de la marca que tapan (al final de la escena) y destapan (al empezar la siguiente)
      const FR_OUT = (tl, sel, t) => tl.fromTo(sel + " span", { scaleX: 0, skewX: -12, transformOrigin: "0% 50%" }, { scaleX: 1.02, skewX: -12, duration: 0.18, ease: "power3.in", stagger: 0.025, immediateRender: false }, t);
      const FR_IN = (tl, sel) => tl.fromTo(sel + " span", { scaleX: 1.02, skewX: -12, transformOrigin: "100% 50%" }, { scaleX: 0, skewX: -12, duration: 0.24, ease: "power3.out", stagger: 0.03, immediateRender: false }, 0);
      // v010 (ref04): glitch de separación RGB, entrecortado, que se limpia
      const SOMBRA = "0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55)";
      const GLITCH = (tl, sel, t, base) => {
        tl.fromTo(sel, { skewX: -16, textShadow: "-9px 0 0 rgba(0,229,255,.9), 9px 0 0 rgba(255,0,90,.9)" }, { skewX: 0, textShadow: base || SOMBRA, duration: 0.36, ease: "steps(7)", immediateRender: false }, t);
        tl.fromTo(sel, { x: -12 }, { x: 0, duration: 0.3, ease: "steps(5)", immediateRender: false }, t); };
      // subtítulo: entra con un pequeño salto y sale rápido
      // v010 (ref04): subtítulo cinético, palabra a palabra (sube con desenfoque y rebote), sale hacia arriba
      // v011: cada palabra gira en 3D desde abajo y sale desenfocándose hacia arriba
      const SUB = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.01, immediateRender: false }, a);
        const n = document.querySelectorAll(sel + " .w").length, each = Math.min(0.06, (b - a) * 0.12);
        const dd = Math.max(0.1, Math.min(0.4, (b - a) - 0.2 - each * (n - 1)));   // frases muy cortas: entrada más rápida, sin pisar la salida
        tl.fromTo(sel + " .w", { opacity: 0, y: 34, rotationX: -80, filter: "blur(6px)" }, { opacity: 1, y: 0, rotationX: 0, filter: "blur(0px)", duration: dd, ease: "power3.out", stagger: each, immediateRender: false }, a);
        tl.to(sel + " .w", { opacity: 0, y: -16, filter: "blur(6px)", duration: 0.12, ease: "power2.in", stagger: 0.015 }, Math.max(a + dd + each * (n - 1), b - 0.16)); };
      // v011: fuga de luz cálida que cruza la pantalla
      const LEAK = (tl, sel, t, d) => { d = d || 0.9;
        tl.fromTo(sel, { opacity: 0, x: -260, rotate: -8 }, { opacity: 0.6, x: -40, rotate: -3, duration: d * 0.35, ease: "power2.out", immediateRender: false }, t);
        tl.to(sel, { opacity: 0, x: 240, rotate: 4, duration: d * 0.65, ease: "sine.in" }, t + d * 0.35); };
      // palabra detrás de la cabeza: letras que caen y rebotan
      // v009 (referencia): la palabra entra barrida con desenfoque de movimiento con letras que faltan («p_w_r»)
      // y las que faltan caen enseguida y la completan; sale barrida hacia la derecha
      const TRAS = (tl, sel, a, b) => {
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .c:nth-child(odd)", { opacity: 0, x: -160, scaleX: 1.7, filter: "blur(16px)" }, { opacity: 1, x: 0, scaleX: 1, filter: "blur(0px)", duration: 0.28, ease: "expo.out", stagger: 0.018, immediateRender: false }, a);
        tl.fromTo(sel + " .c:nth-child(even)", { opacity: 0, y: -70, scale: 1.5 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2.4)", stagger: 0.03, immediateRender: false }, a + 0.17);
        tl.fromTo(sel, { x: 0, filter: "blur(0px)" }, { opacity: 0, x: 170, filter: "blur(14px)", duration: 0.18, ease: "power2.in", immediateRender: false }, b - 0.18); };
      // golpe de zoom tipo meme sobre la cara, con temblor
      const MEME = (tl, cams, origin, a, s0, s1, d) => {
        tl.set(cams, { transformOrigin: origin }, a);
        tl.to(cams, { scale: s1, duration: 0.16, ease: "expo.out" }, a);
        // v011: temblor que se amortigua (con un leve giro), no un vaivén mecánico
        [[13, 0.7], [-10, -0.5], [7, 0.32], [-4, -0.18], [2, 0.08], [0, 0]].forEach(([x, r], k) =>
          tl.to(cams, { x: x, rotation: r, duration: 0.05 + k * 0.012, ease: "sine.inOut" }, a + 0.04 + k * (0.05 + k * 0.006)));
        tl.to(cams, { scale: s0, duration: 0.42, ease: "power3.inOut" }, a + d); };
      const DRAW = (tl, sel, t) => { tl.set(sel, { opacity: 1 }, t);
        tl.fromTo(sel + " .dr", { strokeDasharray: 900, strokeDashoffset: 900 }, { strokeDashoffset: 0, duration: 0.45, ease: "power2.out", stagger: 0.06, immediateRender: false }, t);
        tl.fromTo(sel, { scale: 0.6, rotate: -12 }, { scale: 1, rotate: 0, duration: 0.45, ease: "back.out(2)", immediateRender: false }, t); };
      const OUT = (tl, sel, t) => tl.to(sel, { opacity: 0, scale: 0.8, duration: 0.15, ease: "power2.in" }, t);"""


def comp(cid, dur, css, body, js):
    if f'id="{cid}-cam"' in body:   # v011: toma del profe → cámara en mano
        a = body.index('<div class="cam"'); b = min(i for i in (body.find('<svg class="ico"'), body.find('<div class="sub"')) if i >= 0)
        pasos = max(8, int(dur * 12))
        body = (body[:a] + f'<div class="hh" id="{cid}-hh">' + body[a:b] + '</div>\n    <div class="cine"></div><div class="gr2" id="' + cid + '-g2"></div>\n    ' + body[b:])
        js = js + f'\n      tl.fromTo("#{cid}-g2", {{ x: 0, y: 0 }}, {{ x: -61, y: -47, duration: {dur}, ease: "steps({pasos})", immediateRender: false }}, 0);'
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


import re
ENLACE = {"si", "de", "la", "el", "en", "a", "y", "que", "para", "tu", "del", "te", "más", "no", "pero", "me", "lo", "soy", "eso", "sí", "ven"}

def sub(id_, html):
    """v010: cada palabra en su <span class="w"> (entrada palabra a palabra); las de enlace, más finas (.l)."""
    ws = []
    for tok in re.findall(r"(?:<[bi]>.*?</[bi]>|[^\s<])+|<img[^>]*>", html):
        plano = re.sub(r"<[^>]+>|[¡!¿?,.]", "", tok).lower()
        ws.append(f'<span class="w{" l" if plano in ENLACE and "<" not in tok else ""}">{tok}</span>')
    return f'<div class="sub" id="{id_}" style="z-index:20" data-layout-allow-overlap>{"".join(ws)}</div>'


COLS = [AZUL, VERDE, AMARILLO, ROJO, MORADO]

def franjas(n):
    return (f'<div class="franjas" id="s{n}-fr" data-layout-allow-overflow data-layout-ignore>' + "".join(f'<span data-layout-allow-overflow data-layout-ignore style="left:{-420 + i * 360}px;background:{c}"></span>' for i, c in enumerate(COLS))
            + f'</div><div class="leak" id="s{n}-lk"></div>')


import math
def mano(n, t0, t1):
    """v011: cámara en mano: deriva suave (suma de senos de frecuencias no múltiplos), un punto cada 0,3 s."""
    out, t = [], t0
    while t + 0.3 <= t1:
        u = t + 0.3
        x = 7 * math.sin(2 * math.pi * 0.37 * u + n) + 3.5 * math.sin(2 * math.pi * 0.91 * u + 2 * n)
        y = 5 * math.sin(2 * math.pi * 0.29 * u + 1.7 * n) + 2.5 * math.sin(2 * math.pi * 1.13 * u + 0.4)
        r = 0.22 * math.sin(2 * math.pi * 0.23 * u + 0.9 * n)
        out.append(f'tl.to("#s{n}-hh", {{ x: {x:.2f}, y: {y:.2f}, rotation: {r:.3f}, duration: 0.3, ease: "sine.inOut" }}, {t:.2f});')
        t = u
    return "\n      ".join(out)


SALE = {1: "whip", 2: "zoom", 3: "franjas", 4: "whip", 5: "franjas"}
def ENTRA(n, tipo):
    """v011: entrada de cada toma del profe, a juego con la salida de la escena anterior."""
    h = f'"#s{n}-hh"'
    if tipo == "zoom":
        return (f'tl.fromTo({h}, {{ scale: 1.8, filter: "blur(26px) brightness(1.35)" }}, {{ scale: 1.04, filter: "blur(0px) brightness(1)", duration: 0.48, ease: "expo.out", immediateRender: false }}, 0); '
                f'LEAK(tl, "#s{n}-lk", 0.02);')
    if tipo == "whip":
        return (f'tl.fromTo({h}, {{ x: 240, scaleX: 1.55, scaleY: 1.4, filter: "blur(28px) brightness(1.12)" }}, {{ x: 0, scaleX: 1.04, scaleY: 1.04, filter: "blur(0px) brightness(1)", duration: 0.4, ease: "expo.out", immediateRender: false }}, 0); '
                f'LEAK(tl, "#s{n}-lk", 0.0);')
    return f'FR_IN(tl, "#s{n}-fr");' 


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
# v009 (referencia): la toma sale con desenfoque y un destello de luz
def FL(n, tgt=None):
    tgt = tgt or f'"#s{n}-hh"'; tipo = SALE[n]; meme_ = "card" in tgt
    if tipo == "whip":
        return f'tl.fromTo({tgt}, {{ filter: "blur(0px) brightness(1)" }}, {{ x: {-1000 if meme_ else -230}, scaleX: 1.55, scaleY: 1.4, filter: "blur(28px) brightness(1.12)", duration: 0.24, ease: "power3.in", immediateRender: false }}, {round(D[n] - 0.24, 3)});'
    if tipo == "zoom":
        return f'tl.fromTo({tgt}, {{ filter: "blur(0px) brightness(1)" }}, {{ scale: 2.6, rotationY: 0, rotationX: 0, filter: "blur(24px) brightness(1.35)", duration: 0.26, ease: "power2.in", immediateRender: false }}, {round(D[n] - 0.26, 3)});'
    return (f'tl.fromTo({tgt}, {{ filter: "blur(0px) brightness(1)" }}, {{ filter: "blur(16px) brightness(1.2)", duration: 0.24, ease: "power2.in", immediateRender: false }}, {round(D[n] - 0.24, 3)});\n'
            f'      FR_OUT(tl, "#s{n}-fr", {round(D[n] - 0.28, 3)});')

def meme(n, frases, entra="franjas"):
    """v010 (ref04): meme como tarjeta 3D con brillo que barre, sobre su copia desenfocada y oscura con grano; su frase debajo."""
    subs = "\n    ".join(sub(f"s{n}-{chr(97 + k)}", h) for k, (h, a, b) in enumerate(frases))
    subjs = "\n      ".join(f'SUB(tl, "#s{n}-{chr(97 + k)}", {a}, {b});' for k, (h, a, b) in enumerate(frases))
    pasos = max(8, int(D[n] * 12))
    comp(f"s{n}", D[n], f"""
    #root {{ background: #0d0b10; }}
    #s{n}-bg {{ position: absolute; inset: 0; overflow: hidden; }}
    #s{n}-bg video {{ position: absolute; left: -90px; top: -60px; width: 1260px; height: 2040px; object-fit: cover; filter: blur(42px) brightness(.42) saturate(.85); }}
    #s{n}-gr {{ position: absolute; left: -80px; top: -80px; width: 1240px; height: 2080px; z-index: 3; opacity: .2; mix-blend-mode: overlay;
      background: url("assets/img/grano_v010.png"); background-size: 540px 960px; }}
    #s{n}-vi {{ position: absolute; inset: 0; z-index: 4; background: radial-gradient(ellipse at 50% 42%, rgba(0,0,0,0) 40%, rgba(0,0,0,.6) 100%); }}
    #s{n}-es {{ position: absolute; inset: 0; z-index: 6; perspective: 1500px; }}
    #s{n}-card {{ position: absolute; left: 70px; top: 420px; width: 940px; height: 705px; border-radius: 46px; overflow: hidden; opacity: 0;
      box-shadow: 0 46px 110px rgba(0,0,0,.65); }}
    #s{n}-card video {{ position: absolute; inset: 0; width: 940px; height: 705px; object-fit: cover; }}
    #s{n}-gl {{ position: absolute; top: -30%; left: -70%; width: 46%; height: 160%; z-index: 2;
      background: linear-gradient(100deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.42) 50%, rgba(255,255,255,0) 100%); transform: rotate(10deg); }}
    .sub {{ top: 1250px; }}""", f"""
    <div id="s{n}-bg">{vid(f"s{n}-vb", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}</div>
    <div id="s{n}-gr"></div><div id="s{n}-vi"></div>
    <div id="s{n}-es"><div id="s{n}-card">{vid(f"s{n}-vf", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])}<div id="s{n}-gl"></div></div></div>
    {subs}
    {franjas(n)}""", f"""
      {('FR_IN(tl, "#s%d-fr");' % n) if entra == "franjas" else ('tl.fromTo("#s%d-bg", { x: 260, filter: "blur(10px)" }, { x: 0, filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }, 0);' % n)}
      tl.fromTo("#s{n}-card", {{ opacity: 0, rotationY: -40, rotationX: 12, z: -500, x: {1000 if entra == "whip" else 260}, filter: "blur({26 if entra == "whip" else 0}px)" }}, {{ opacity: 1, rotationY: -6, rotationX: 3, z: 0, x: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 0.02);
      tl.fromTo("#s{n}-card", {{ y: 0 }}, {{ y: -14, duration: {round(D[n] - 0.6, 3)}, ease: "sine.inOut", immediateRender: false }}, 0.5);
      LEAK(tl, "#s{n}-lk", 0.1, 1.0);
      tl.to("#s{n}-card", {{ rotationY: 5, rotationX: -2, duration: {round(D[n] - 0.52 - 0.28, 3)}, ease: "sine.inOut" }}, 0.52);
      tl.fromTo("#s{n}-gl", {{ x: 0 }}, {{ x: 2000, duration: 0.8, ease: "power2.inOut", immediateRender: false }}, 0.3);
      tl.fromTo("#s{n}-gr", {{ x: 0, y: 0 }}, {{ x: -61, y: -47, duration: {D[n]}, ease: "steps({pasos})", immediateRender: false }}, 0);
      {subjs}
      {FL(n, f'"#s{n}-card"')}""")


P_CHECK = '<circle class="dr" cx="100" cy="100" r="84"/><polyline class="dr" points="58,104 88,134 146,70"/>'
P_LIBRO = ('<path class="dr" d="M100 52 C76 36 44 34 18 40 L18 160 C44 154 76 156 100 172 C124 156 156 154 182 160 L182 40 C156 34 124 36 100 52 Z"/>'
           '<path class="dr" d="M100 52 L100 172"/>')
P_ESTRELLA = '<path class="dr" d="M100 18 L122 74 L182 76 L134 112 L152 172 L100 136 L48 172 L66 112 L18 76 L78 74 Z"/>'

# ---------------------------------------------------------------- S2 · meme «¡Ah, caray! Eso sí me interesa.» (v010)
meme(2, [("¡Ah, <b>caray</b>!", 0.06, 0.98), ("Eso sí me <b>interesa</b>", 0.98, D[2])], "whip")

# ---------------------------------------------------------------- S4 · meme «El futuro es hoy, ¿oíste, viejo?» (v011)
meme(4, [("El <b>futuro</b> es <b>hoy</b>,", 0.08, 1.6), ("¿oíste, <b>viejo</b>?", 1.6, D[4])], "franjas")

# ---------------------------------------------------------------- S1 · T1 «Si quieres ser un capo de capos en historia, ven y únete a la academia más exclusiva del Cusco.»
comp("s1", D[1], "", f"""
    {cams(1, "s1")}
    {tras("s1-capo", "CAPO", 100, 290, ROJO)}
    {tras("s1-decapos", "DE CAPOS", 370, 120, MARRON)}
    {ico("s1-lib", P_LIBRO, "left:800px;top:930px;width:180px;height:180px", "#fff")}
    {ico("s1-est", P_ESTRELLA, "left:800px;top:930px;width:180px;height:180px", AMARILLO)}
    {sub("s1-a", "Si quieres ser")}
    {sub("s1-b", "en <b>historia</b>")}
    {sub("s1-c", "ven y <b>únete</b>")}
    {sub("s1-d", 'a la <b>academia</b> <img class="mini" src="assets/img/logo-high-academy_transparente.png" alt="">')}
    {sub("s1-e", "más <i>exclusiva</i>")}
    {sub("s1-f", "del <b>Cusco</b>")}
    {franjas(1)}""", f"""
      tl.fromTo("#s1-hh", {{ scale: 1.13, filter: "blur(12px)" }}, {{ scale: 1.04, filter: "blur(0px)", duration: 0.6, ease: "power3.out", immediateRender: false }}, 0);
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.0, transformOrigin: "540px 650px" }}, {{ scale: 1.05, duration: 3.0, ease: "sine.inOut" }}, 0);
      {mano(1, 0.6, D[1] - 0.3)}
      LEAK(tl, "#s1-lk", 3.27, 0.8);
      SUB(tl, "#s1-a", 0.04, 1.227);
      TRAS(tl, "#s1-capo", 1.227, 2.12); TRAS(tl, "#s1-decapos", 1.483, 2.12);
      SUB(tl, "#s1-b", 2.12, 3.05); DRAW(tl, "#s1-lib", 2.25); OUT(tl, "#s1-lib", 2.95);
      MEME(tl, ["#s1-cam", "#s1-cam2"], "540px 640px", 3.271, 1.05, 1.25, 0.45);
      SUB(tl, "#s1-c", 3.05, 4.0);
      SUB(tl, "#s1-d", 4.0, 4.75);
      tl.fromTo("#s1-d .mini", {{ rotate: -200, scale: 0.2 }}, {{ rotate: 0, scale: 1, duration: 0.45, ease: "back.out(2)", immediateRender: false }}, 4.08);
      SUB(tl, "#s1-e", 4.75, 5.75); GLITCH(tl, "#s1-e i", 4.8);
      DRAW(tl, "#s1-est", 5.23); tl.to("#s1-est", {{ rotate: 72, duration: 0.6, ease: "power1.inOut" }}, 5.57); OUT(tl, "#s1-est", 6.2);
      SUB(tl, "#s1-f", 5.75, {D[1]});
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.1, transformOrigin: "540px 650px", duration: 0.6, ease: "power2.inOut" }}, {round(D[1] - 0.6, 3)});
      {FL(1)}""")

# ---------------------------------------------------------------- S3 · T2 «Soy Miguel Monroy, el amauta de la historia. Ven, te espero para que asegures tu ingreso a la UNSAAC.»
comp("s3", D[3], """
    #s3-uns { position: absolute; left: 375px; top: 90px; width: 330px; height: 436px; object-fit: contain; opacity: 0; z-index: 2; }""", f"""
    {cams(3, "s3")}
    {tras("s3-amauta", "AMAUTA", 300, 230, VERDE)}
    <img id="s3-uns" src="assets/img/logo-unsaac.png" alt="UNSAAC" data-layout-allow-occlusion>
    {ico("s3-ok", P_CHECK, "left:800px;top:930px;width:180px;height:180px", "#3fdc7f")}
    {sub("s3-a", "Soy <b>Miguel Monroy</b>")}
    {sub("s3-b", "el")}
    {sub("s3-c", "de la <b>historia</b>")}
    {sub("s3-d", "<b>Ven</b>, te espero")}
    {sub("s3-e", "para que asegures")}
    {sub("s3-f", "tu <b>ingreso</b>")}
    {sub("s3-g", "a la <i>UNSAAC</i>")}
    {franjas(3)}""", f"""
      {ENTRA(3, "zoom")}
      {mano(3, 0.5, D[3] - 0.3)}
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.05, transformOrigin: "540px 650px", duration: 3.3, ease: "none" }}, 0.3);
      SUB(tl, "#s3-a", 0.04, 1.5);
      SUB(tl, "#s3-b", 1.5, 1.72);
      TRAS(tl, "#s3-amauta", 1.72, 3.55);
      SUB(tl, "#s3-c", 2.25, 3.6);
      MEME(tl, ["#s3-cam", "#s3-cam2"], "540px 640px", 3.536, 1.05, 1.22, 0.5);
      SUB(tl, "#s3-d", 3.6, 4.62);
      SUB(tl, "#s3-e", 4.62, 5.55);
      SUB(tl, "#s3-f", 5.55, 6.2); DRAW(tl, "#s3-ok", 5.858); OUT(tl, "#s3-ok", 6.3);
      SUB(tl, "#s3-g", 6.24, {D[3]}); GLITCH(tl, "#s3-g i", 6.29);
      tl.fromTo("#s3-uns", {{ opacity: 0, scale: 0.4, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(1.7)", immediateRender: false }}, 6.368);
      {FL(3)}""")

# ---------------------------------------------------------------- S5 · T3 «High Academy: no únicos, pero sí exclusivos.»
comp("s5", D[5], """
    #s5-logo { position: absolute; left: 190px; top: 130px; width: 700px; height: 694px; object-fit: contain; opacity: 0; z-index: 2; }""", f"""
    {cams(5, "s5")}
    <img id="s5-logo" src="assets/img/logo-high-academy_transparente.png" alt="High Academy" data-layout-allow-occlusion>
    {tras("s5-excl", "EXCLUSIVOS", 170, 135, ROJO)}
    {sub("s5-a", "<b>High Academy</b>")}
    {sub("s5-b", "no únicos,")}
    {sub("s5-c", "pero <b>sí</b>")}
    {franjas(5)}""", f"""
      {ENTRA(5, "whip")}
      {mano(5, 0.45, D[5] - 0.3)}
      LEAK(tl, "#s5-lk", 2.83, 0.8);
      tl.fromTo("#s5-logo", {{ opacity: 0, scale: 0.3, rotate: -90 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 0.08);
      tl.to("#s5-logo", {{ rotate: 12, duration: 1.8, ease: "none" }}, 0.53);
      tl.to("#s5-logo", {{ opacity: 0, scale: 1.15, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }}, 2.75);
      SUB(tl, "#s5-a", 0.04, 1.19);
      SUB(tl, "#s5-b", 1.19, 2.3);
      SUB(tl, "#s5-c", 2.3, {D[5]});
      MEME(tl, ["#s5-cam", "#s5-cam2"], "540px 470px", 2.828, 1.0, 1.2, 0.6);
      TRAS(tl, "#s5-excl", 2.828, {D[5]}); GLITCH(tl, "#s5-excl", 2.84, "0 10px 30px rgba(0,0,0,.18)");
      {FL(5)}""")

# ---------------------------------------------------------------- S6 · cierre del cliente
comp("s6", CIERRE, """
    #s6-img { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }""", f"""
    <img id="s6-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
    {franjas(6)}""", f"""
      tl.fromTo("#s6-img", {{ scale: 1.12, filter: "blur(14px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      tl.to("#s6-img", {{ scale: 1.03, duration: {CIERRE - 0.45}, ease: "none" }}, 0.45);
      FR_IN(tl, "#s6-fr"); LEAK(tl, "#s6-lk", 0.05, 1.1);""")

# ---------------------------------------------------------------- index
FIN_VOZ = EDL["fin_voz"]
TOTAL = round(FIN_VOZ + CIERRE, 3)
AUDIO = "assets/audio/mezcla_v011.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in range(1, 6))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Ciclo Verano 2027 (vídeo 2, v011)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_v011.py (EDL: ../../edl_v011.json) -->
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
