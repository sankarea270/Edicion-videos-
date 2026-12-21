"""High Academy · vídeo 2 «Capo de capos en historia» (profe Miguel Monroy), v016.

v016 (pedido del cliente sobre v015: «se da el audio completo pero el video no»): el meme 1 ya no congela la imagen;
  el final de la toma de Derbez va ralentizado para cubrir todo el audio (montar_v016.py, edl_v016.json).

v015 (pedido del cliente sobre v014: «quitar el 2 meme y queda»): sin el meme 2 («El futuro es hoy»); T2 pasa
  directo a T3. EDL: edl_v016.json (T3 adelantada 2,94 s). Todo lo demás igual que v014.

v014 (pedido del cliente sobre v013, aprobada: «la imagen de cierre que tenga un ligero acercamiento y que dure 2 segundos más;
cierre dinámico, podría ser una animación dinámica con el logo»):
- Cierre de 8 s (antes 6) con acercamiento lento y continuo (1,00 → 1,07).
- Animación del logo: el logo de High Academy (PNG transparente de la marca) entra grande en el centro girando, sobre la tarjeta
  velada y desenfocada; vuela a su sitio exacto en la imagen de cierre (x 406–676, y 405–674 a 1080×1920, medido en la imagen
  de 2250×4000: escala 0,48), aterriza con un rebote mientras la tarjeta se aclara, y luego se balancea y respira. El logo impreso de la
  imagen queda tapado por un parche del mismo papel (zona vacía de la imagen, con bordes suaves) para que no se vea doble.
- Dos brillos que cruzan la tarjeta. El resto es v013 sin cambios.

v013 (pedido del cliente sobre v012: «no lo agrandes mucho, se ve feo; adáptalo tipo reel o con un trasfondo del vídeo para
que no se pierda; adapta el estilo al vídeo 1: analiza sus efectos y tipografías; la música que comience con el vídeo, súbele»):
- Estilo del vídeo 1 tal cual (construir_v005.py del vídeo 1): mismas funciones ENTER (zoom que se asienta con destello corto),
  SUB (subtítulo Poppins 800 blanco con clave amarilla que entra con un saltito), TRAS (letras que caen y rebotan detrás de la
  cabeza), MEME (golpe de zoom con temblor), DRAW/OUT (iconos de línea) y salida con destello blanco. Sin los añadidos de
  v010–v012 (subtítulos 3D, glitch, franjas, tarjeta 3D, fugas de luz, grano).
- Memes como en el vídeo 1: a todo el ancho (1080×810, recorte 4:3 de la fuente: ampliación ×1,125, nítida) sobre su propia
  copia desenfocada que llena la pantalla; entran con golpe de zoom y temblor. Clips de edl_v016.json (mismos memes: Derbez
  «¡Ah, caray! Eso sí me interesa.» con el último cuadro congelado, y «El futuro es hoy, ¿oíste, viejo?»).
- Se mantiene de v011 solo la cámara en mano suave en las tomas del profe (deriva lenta, sin cambiar el estilo).
- «tu ingreso» en azul de la marca (en blanco y amarillo, y en rojo, se perdía sobre la camiseta blanca; regla: solo cambiar el color).
- Audio mezcla_v013.wav (música del usuario desde el primer fotograma y más alta).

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
EDL = _json.loads((R.parent.parent / "edl_v016.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}
SIL = {1: 0.0, 3: 1.4, 5: 0.0}                   # inicio local de cada silueta (generar_siluetas.py)
SIL_D = {n: round(SEG[n][2] - SIL[n], 3) for n in SIL}
CIERRE = 8.0   # v014: 2 s más (pedido del cliente; antes 6 s, vídeo 1 v004)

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


import math
def mano(cid, t0, t1):
    """v013 (de v011): cámara en mano suave: deriva lenta (suma de senos, determinista), un punto cada 0,3 s."""
    out, t, n = [], t0, int(cid[1:])
    while t + 0.3 <= t1:
        u = t + 0.3
        x = 6 * math.sin(2 * math.pi * 0.37 * u + n) + 3 * math.sin(2 * math.pi * 0.91 * u + 2 * n)
        y = 4 * math.sin(2 * math.pi * 0.29 * u + 1.7 * n) + 2 * math.sin(2 * math.pi * 1.13 * u + 0.4)
        r = 0.18 * math.sin(2 * math.pi * 0.23 * u + 0.9 * n)
        out.append(f'tl.to("#{cid}-hh", {{ x: {x:.2f}, y: {y:.2f}, rotation: {r:.3f}, duration: 0.3, ease: "sine.inOut" }}, {t:.2f});')
        t = u
    return "\n      ".join(out)


def comp(cid, dur, css, body, js):
    if f'id="{cid}-cam"' in body:   # toma del profe → cámara en mano (la toma, su silueta y lo que va detrás de la cabeza)
        a = body.index('<div class="cam"'); b = min(i for i in (body.find('<svg class="ico"'), body.find('<div class="sub"')) if i >= 0)
        body = body[:a] + f'<div id="{cid}-hh" style="position:absolute;inset:0;transform:scale(1.03)">' + body[a:b] + '</div>\n    ' + body[b:]
        js = js + "\n      " + mano(cid, 0.3, dur - 0.12)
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
# vídeo 1: salida con destello blanco; meme a lo ancho sobre su copia desenfocada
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

# ---------------------------------------------------------------- S2 · meme «¡Ah, caray! Eso sí me interesa.»
meme(2, 810)    # 960×720 → 1080×810

# S4 · meme 2 quitado en v015 (pedido del cliente: «quitar el 2 meme y queda»)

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
    {sub("s1-d", "a la academia")}
    {sub("s1-e", "más <b>exclusiva</b>")}
    {sub("s1-f", "del <b>Cusco</b>")}
    <div class="flash" id="s1-fl"></div>""", f"""
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.0, transformOrigin: "540px 650px" }}, {{ scale: 1.05, duration: 3.0, ease: "none" }}, 0);
      SUB(tl, "#s1-a", 0.04, 1.227);
      TRAS(tl, "#s1-capo", 1.227, 2.12); TRAS(tl, "#s1-decapos", 1.483, 2.12);
      SUB(tl, "#s1-b", 2.12, 3.05); DRAW(tl, "#s1-lib", 2.25); OUT(tl, "#s1-lib", 2.95);
      MEME(tl, ["#s1-cam", "#s1-cam2"], "540px 640px", 3.271, 1.05, 1.25, 0.45);
      SUB(tl, "#s1-c", 3.05, 4.0);
      SUB(tl, "#s1-d", 4.0, 4.75);
      SUB(tl, "#s1-e", 4.75, 5.75);
      DRAW(tl, "#s1-est", 5.23); tl.to("#s1-est", {{ rotate: 72, duration: 0.6, ease: "power1.inOut" }}, 5.57); OUT(tl, "#s1-est", 6.2);
      SUB(tl, "#s1-f", 5.75, {D[1]});
      tl.to(["#s1-cam", "#s1-cam2"], {{ scale: 1.1, transformOrigin: "540px 650px", duration: 0.6, ease: "power2.in" }}, {round(D[1] - 0.6, 3)});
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
    {sub("s3-f", f'<span style="color:{AZUL}">tu</span> <b style="color:{AZUL}">ingreso</b>')}
    {sub("s3-g", "a la <b>UNSAAC</b>")}
    <div class="flash" id="s3-fl"></div>""", f"""
      ENTER(tl, ["#s3-cam", "#s3-cam2"], "#s3-fl", 1.0);
      tl.to(["#s3-cam", "#s3-cam2"], {{ scale: 1.05, transformOrigin: "540px 650px", duration: 3.3, ease: "none" }}, 0.3);
      SUB(tl, "#s3-a", 0.04, 1.5);
      SUB(tl, "#s3-b", 1.5, 1.72);
      TRAS(tl, "#s3-amauta", 1.72, 3.55);
      SUB(tl, "#s3-c", 2.25, 3.6);
      MEME(tl, ["#s3-cam", "#s3-cam2"], "540px 640px", 3.536, 1.05, 1.22, 0.5);
      SUB(tl, "#s3-d", 3.6, 4.62);
      SUB(tl, "#s3-e", 4.62, 5.55);
      SUB(tl, "#s3-f", 5.55, 6.2); DRAW(tl, "#s3-ok", 5.858); OUT(tl, "#s3-ok", 6.3);
      SUB(tl, "#s3-g", 6.24, {D[3]});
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
    <div class="flash" id="s5-fl"></div>""", f"""
      ENTER(tl, ["#s5-cam", "#s5-cam2"], "#s5-fl", 1.0);
      tl.fromTo("#s5-logo", {{ opacity: 0, scale: 0.3, rotate: -90 }}, {{ opacity: 1, scale: 1, rotate: 0, duration: 0.45, ease: "back.out(1.6)", immediateRender: false }}, 0.08);
      tl.to("#s5-logo", {{ rotate: 12, duration: 1.8, ease: "none" }}, 0.53);
      tl.to("#s5-logo", {{ opacity: 0, scale: 1.15, filter: "blur(10px)", duration: 0.2, ease: "power2.in" }}, 2.75);
      SUB(tl, "#s5-a", 0.04, 1.19);
      SUB(tl, "#s5-b", 1.19, 2.3);
      SUB(tl, "#s5-c", 2.3, {D[5]});
      MEME(tl, ["#s5-cam", "#s5-cam2"], "540px 470px", 2.828, 1.0, 1.2, 0.6);
      TRAS(tl, "#s5-excl", 2.828, {D[5]});
      {FL(5)}""")

# ---------------------------------------------------------------- S6 · cierre del cliente (v014: 8 s, acercamiento y logo animado)
LX, LY, LW, LH = 406, 405, 270, 269   # logo dentro de la imagen de cierre, a 1080×1920
comp("s6", CIERRE, f"""
    #s6-zoom {{ position: absolute; inset: 0; transform-origin: 540px 900px; }}
    #s6-img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; filter: blur(18px); }}
    /* parche de papel (zona vacía a la izquierda del logo) que tapa el logo impreso */
    #s6-parche {{ position: absolute; left: {LX - 60}px; top: {LY - 60}px; width: {LW + 120}px; height: {LH + 120}px;
      background: url("assets/img/cierre-high-academy.png") no-repeat; background-size: 1080px 1920px;
      background-position: {-(LX - 60) + 400}px {-(LY - 60)}px;
      -webkit-mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); mask-image: radial-gradient(closest-side, #000 84%, transparent 100%); }}
    #s6-velo {{ position: absolute; inset: 0; background: #fff; opacity: .84; z-index: 3; }}
    #s6-logo {{ position: absolute; left: {LX}px; top: {LY}px; width: {LW}px; height: {LH}px; object-fit: contain; z-index: 4;
      filter: drop-shadow(0 10px 24px rgba(0,0,0,.18)); }}
    .brillo6 {{ position: absolute; top: -400px; left: -700px; width: 380px; height: 2800px; z-index: 5; pointer-events: none; opacity: .55;
      background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9), rgba(255,255,255,0)); transform: rotate(18deg); mix-blend-mode: soft-light; }}""", f"""
    <div id="s6-zoom">
      <img id="s6-img" data-layout-allow-overflow src="assets/img/cierre-high-academy.png" alt="High Academy · Ciclo Verano 2027 · Grupos A, B, C y D · Inicio 04 de enero · 963 846 115">
      <div id="s6-parche" data-layout-ignore></div>
      <div id="s6-velo" data-layout-ignore></div>
      <img id="s6-logo" src="assets/img/logo-high-academy_transparente.png" alt="" data-layout-allow-overlap>
      <div class="brillo6" id="s6-b1" data-layout-ignore data-layout-allow-overflow></div>
      <div class="brillo6" id="s6-b2" data-layout-ignore data-layout-allow-overflow></div>
    </div>
    <div class="flash" id="s6-fl"></div>""", f"""
      // entrada: destello y tarjeta velada y desenfocada mientras el logo entra grande en el centro, girando
      tl.fromTo("#s6-fl", {{ opacity: 0.9 }}, {{ opacity: 0, duration: 0.3, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s6-img", {{ filter: "blur(18px)" }}, {{ filter: "blur(0px)", duration: 0.55, ease: "power2.out", immediateRender: false }}, 0.85);   // velada y desenfocada desde el primer fotograma (CSS)
      tl.fromTo("#s6-velo", {{ opacity: 0.84 }}, {{ opacity: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, 0.85);
      tl.fromTo("#s6-logo", {{ x: {540 - LX - LW // 2}, y: {960 - LY - LH // 2}, scale: 0.2, rotation: -260, opacity: 0 }},
                {{ scale: 2.3, rotation: 0, opacity: 1, duration: 0.7, ease: "back.out(1.6)", immediateRender: false }}, 0.05);
      tl.to("#s6-logo", {{ scale: 2.45, duration: 0.18, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 0.62);
      // vuela a su sitio en la tarjeta y aterriza con rebote
      tl.to("#s6-logo", {{ x: 0, y: 0, scale: 1, rotation: 360, duration: 0.55, ease: "power3.inOut" }}, 0.9);
      tl.to("#s6-logo", {{ scale: 1.14, duration: 0.1, ease: "power2.out" }}, 1.45);
      tl.to("#s6-logo", {{ scale: 1, duration: 0.45, ease: "elastic.out(1, 0.45)" }}, 1.55);
      // luego se balancea suave y respira
      tl.to("#s6-logo", {{ rotation: 368, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.0);
      tl.to("#s6-logo", {{ scale: 1.05, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 3 }}, 2.3);
      // acercamiento lento de toda la tarjeta
      tl.fromTo("#s6-zoom", {{ scale: 1.0 }}, {{ scale: 1.07, duration: {CIERRE}, ease: "sine.inOut", immediateRender: false }}, 0);
      // brillos que cruzan la tarjeta
      tl.fromTo("#s6-b1", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 1.6);
      tl.fromTo("#s6-b2", {{ x: 0 }}, {{ x: 2100, duration: 1.0, ease: "power2.inOut", immediateRender: false }}, 4.6);""")

# ---------------------------------------------------------------- index
FIN_VOZ = EDL["fin_voz"]
TOTAL = round(FIN_VOZ + CIERRE, 3)
AUDIO = "assets/audio/mezcla_v016.wav"
scenes = "\n".join(
    f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
    for i in sorted(SEG))
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Ciclo Verano 2027 (vídeo 2, v016)</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_v016.py (EDL: ../../edl_v016.json) -->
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
