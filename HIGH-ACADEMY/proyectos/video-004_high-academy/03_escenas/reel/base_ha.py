"""Piezas comunes de High Academy: estilo, movimiento e iconos APROBADOS en el vídeo 3 (v004–v005), copiados tal cual de su
construir_v005.py para que el vídeo 4 sea la misma familia. Cambios del vídeo 4: solo la altura del subtítulo (.fila), que baja al
vaquero de las chicas (fondo oscuro natural: el blanco se lee sin velo ni fondo)."""
import math, pathlib
R = pathlib.Path(__file__).resolve().parent
C = R / "compositions"
C.mkdir(exist_ok=True)
AZUL, VERDE, ROJO, AMARILLO = "#1D5BA6", "#029C53", "#E51D27", "#F9D14E"
MORADO_VINO, VERDE_CLARO, NARANJA, MARRON, MORADO = "#822459", "#9AC63F", "#F57021", "#8F331E", "#610074"
LOGO8 = [AZUL, VERDE, ROJO, AMARILLO, MORADO, VERDE_CLARO, NARANJA, MARRON]   # colores de la estrella del logo


FONTS = "".join(
    f'\n    @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-{w_}-normal.woff2") format("woff2"); font-weight: {w_}; font-style: normal; font-display: block; }}'
    for w_ in (400, 600, 800, 900))

SOMBRA_SUB = "0 0 3px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.55)"
BASE = f"""
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #f4f4f4; font-family: "Poppins", sans-serif; }}
    .wh {{ position: absolute; inset: 0; }}
    .hh {{ position: absolute; inset: 0; transform: scale(1.03); }}
    .cam {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }}
    .cam video {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
    .c {{ display: inline-block; }}
    /* título grande de la franja de cabecera (centrado, márgenes ≥ 80 px) */
    .tit {{ position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: .9; letter-spacing: -0.04em;
      white-space: nowrap; opacity: 0; text-shadow: 0 10px 30px rgba(0,0,0,.18); }}
    /* franja de cabecera: etiqueta + medalla (o etiqueta + título) como UN grupo centrado */
    .hdr {{ position: absolute; left: 0; width: 1080px; top: 170px; height: 300px; display: flex; align-items: center; justify-content: center;
      gap: 14px; z-index: 18; pointer-events: none; }}
    /* franja de subtítulo: [icono] + texto, centrados como un bloque; las palabras entran al ritmo de la voz */
    .fila {{ position: absolute; left: 60px; width: 960px; top: 1290px; height: 170px; display: flex; align-items: center; justify-content: center;
      gap: 26px; opacity: 0; z-index: 20; }}
    .fila .txt {{ color: #fff; font-weight: 800; font-size: 74px; line-height: 1.05; letter-spacing: -0.01em; text-align: center; max-width: 960px;
      text-shadow: {SOMBRA_SUB}; }}
    .fila .tile ~ .txt {{ max-width: 760px; }}
    .fila .w {{ display: inline-block; opacity: 0; }}
    .fila b {{ color: {AMARILLO}; font-weight: 900; }}
    .fila .big {{ font-weight: 900; font-size: 104px; line-height: .98; letter-spacing: -0.03em; text-align: left; }}
    .fila .big .c {{ opacity: 0; }}
    .velo {{ position: absolute; left: 0; top: 1055px; width: 1080px; height: 380px; pointer-events: none; opacity: 0; z-index: 15;
      background: radial-gradient(80% 50% at 50% 50%, rgba(12,10,30,.60) 0%, rgba(12,10,30,.55) 40%, rgba(12,10,30,.24) 72%, rgba(12,10,30,0) 100%); }}
    .flash {{ position: absolute; inset: 0; z-index: 30; pointer-events: none; opacity: 0; background: #fff; }}
    /* etiqueta amarilla de la marca, texto negro */
    .chip {{ position: relative; flex: none; padding: 8px 30px 14px; border-radius: 20px; background: {AMARILLO}; color: #111; font-weight: 800;
      font-size: 66px; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; opacity: 0;
      box-shadow: inset 0 3px 0 rgba(255,255,255,.55), inset 0 -5px 10px rgba(0,0,0,.08), 0 14px 32px rgba(0,0,0,.24); }}
    /* v003 · insignia de número en ROMBO (referencia «Numbers Moving Up – Smooth»): cara con el color de la marca (degradado suave,
       brillo arriba, filo blanco interior), marco fino que se dibuja alrededor, onda al llegar la cifra y ventana con bordes
       difuminados por la que la cifra blanca sube. El giro de 45° está fijo en la cara y el marco: GSAP solo mueve el contenedor. */
    .rombo {{ position: relative; flex: none; opacity: 0; isolation: isolate; }}
    .rombo .rb-in {{ position: absolute; inset: 0; }}
    .rombo svg {{ position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }}
    .rombo .rb-l {{ fill: none; stroke-width: 6; stroke-linecap: round; stroke-dasharray: 100 100; stroke-dashoffset: 100; }}
    .rombo .rb-onda {{ opacity: 0; }}
    .rombo .rb-onda rect {{ fill: none; stroke-width: 5; }}
    .rombo .rb-cara {{ position: absolute; transform: rotate(45deg); }}
    .rombo .rb-cara::after {{ content: ""; position: absolute; inset: 13px; border-radius: inherit; border: 3px solid rgba(255,255,255,.38); }}
    .rombo .rb-win {{ position: absolute; overflow: hidden;
      -webkit-mask-image: linear-gradient(180deg, transparent 0%, #000 17%, #000 83%, transparent 100%);
      mask-image: linear-gradient(180deg, transparent 0%, #000 17%, #000 83%, transparent 100%); }}
    .rombo .rb-col {{ position: absolute; left: 0; top: 0; width: 100%; }}
    .rombo .rb-col i {{ display: block; font-style: normal; font-weight: 900; text-align: center; color: #fff; letter-spacing: -0.04em;
      text-shadow: 0 4px 14px rgba(0,0,0,.22); }}
    /* icono: botón 3D de cristal (referencia ref03 de Prestaclick, con los colores de High Academy): degradado de la marca,
       brillo superior, filo de luz y sombra del mismo color; el icono de línea blanco se dibuja al entrar */
    .tile {{ position: relative; flex: none; width: 150px; height: 150px; border-radius: 40px; opacity: 0;
      box-shadow: inset 0 0 0 2px rgba(255,255,255,.28), inset 0 -10px 18px rgba(0,0,0,.16), 0 22px 44px var(--sombra, rgba(0,0,0,.35)); }}
    .tile::before {{ content: ""; position: absolute; left: 12px; right: 12px; top: 9px; height: 56px; border-radius: 30px 30px 50% 50% / 30px 30px 26px 26px;
      background: linear-gradient(180deg, rgba(255,255,255,.46), rgba(255,255,255,0)); }}
    .tile svg {{ position: absolute; left: 22px; top: 22px; width: 106px; height: 106px; overflow: visible; filter: drop-shadow(0 3px 4px rgba(0,0,0,.22)); }}
    .tile svg * {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; stroke-linejoin: round; }}
    .tile.azul {{ background: linear-gradient(160deg, #6a9de0 0%, {AZUL} 52%, #133f76 100%); --sombra: rgba(19,63,118,.45); }}
    .tile.verde {{ background: linear-gradient(160deg, #52d495 0%, {VERDE} 52%, #01683a 100%); --sombra: rgba(1,104,58,.42); }}
    .tile.vino {{ background: linear-gradient(160deg, #be629a 0%, {MORADO_VINO} 52%, #56163b 100%); --sombra: rgba(86,22,59,.42); }}
    .tile.naranja {{ background: linear-gradient(160deg, #ffad78 0%, {NARANJA} 52%, #b94c0f 100%); --sombra: rgba(185,76,15,.42); }}
    .tile.rojo {{ background: linear-gradient(160deg, #ff7a80 0%, {ROJO} 52%, #9c1018 100%); --sombra: rgba(156,16,24,.42); }}
    /* v004 · apoyos sin baldosa: cada uno con su propio lenguaje (referencias de Habita) */
    .ico {{ position: relative; flex: none; width: 160px; height: 160px; opacity: 0; }}
    .ico svg {{ position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }}
    .fila .ico ~ .txt {{ max-width: 740px; }}
    .ln {{ fill: none; stroke-linecap: round; stroke-linejoin: round; }}
    /* tarjeta de interfaz (ficha de matrícula) */
    .ficha {{ position: relative; flex: none; width: 150px; height: 178px; border-radius: 26px; background: linear-gradient(180deg, #ffffff, #eef1f6);
      opacity: 0; box-shadow: 0 26px 50px rgba(0,0,0,.32), inset 0 0 0 2px rgba(255,255,255,.9); }}
    .ficha .ok {{ position: absolute; left: 39px; top: 22px; width: 72px; height: 72px; border-radius: 50%; background: {VERDE};
      box-shadow: 0 8px 18px rgba(2,156,83,.45); transform: scale(0); }}
    .ficha .ok svg {{ position: absolute; inset: 14px; width: 44px; height: 44px; overflow: visible; }}
    .ficha .l {{ position: absolute; left: 26px; height: 12px; border-radius: 6px; background: #c9d0db; transform-origin: 0 50%; transform: scaleX(0); }}
    /* corchetes de GRUPOS REDUCIDOS */
    .brk {{ flex: none; width: 46px; height: 240px; overflow: visible; }}
    /* cifra grande con volumen (35) + 35 figuras de alumno */
    #s5-cifra {{ position: absolute; left: 0; width: 1080px; top: 96px; height: 330px; display: flex; align-items: center; justify-content: center;
      gap: 46px; z-index: 18; pointer-events: none; }}
    #s5-gente {{ display: grid; grid-template-columns: repeat(7, 30px); gap: 9px 8px; flex: none; }}
    #s5-gente svg {{ width: 30px; height: 34px; overflow: visible; opacity: 0; }}
    #s5-gente svg * {{ fill: currentColor; }}
    #s5-num {{ position: relative; flex: none; width: 380px; text-align: center; }}
    #s5-solo {{ display: block; font-weight: 600; font-style: italic; font-size: 62px; line-height: 1; color: {AZUL}; opacity: 0; letter-spacing: -0.01em;
      text-shadow: 0 4px 14px rgba(255,255,255,.6); margin-bottom: -6px; }}
    #s5-n35 {{ display: block; font-weight: 900; font-size: 250px; line-height: .86; letter-spacing: -0.06em; color: {VERDE}; opacity: 0;
      font-variant-numeric: tabular-nums;
      text-shadow: 1px 1px 0 #017a41, 2px 2px 0 #017a41, 3px 3px 0 #01703c, 4px 4px 0 #016b3c, 5px 5px 0 #016437, 6px 6px 0 #015d33,
        7px 7px 0 #01562f, 8px 8px 0 #014f2b, 9px 9px 0 #014827, 10px 10px 0 #014223, 22px 26px 34px rgba(0,0,0,.35); }}
    /* pin de Cusco con volumen y ondas */
    .pin {{ position: relative; flex: none; width: 150px; height: 170px; opacity: 0; }}
    .pin svg {{ position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }}
    /* confeti de estrellas de 8 puntas */
    .conf {{ position: absolute; width: 56px; height: 56px; opacity: 0; z-index: 3; overflow: visible; }}
    /* transiciones */
    .rayas {{ position: absolute; left: -760px; top: -540px; width: 2600px; height: 3000px; display: flex; transform: rotate(-16deg); z-index: 45; pointer-events: none; }}
    .rayas b {{ display: block; flex: 1; height: 100%; }}
    .iris {{ position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 45; pointer-events: none; overflow: visible; }}"""

JS = """
      // v003 · un solo sistema de movimiento, tomado de las referencias (ref03/ref04 de High Academy, ref03 de Prestaclick):
      // entradas con frenado exponencial y desenfoque de movimiento, cambios con power3.inOut, salidas con power2.in y flotación
      // con sine. Sin rebotes, sin temblores y sin giros lineales.
      // acercamiento suave de cámara sobre la cara (en la v002, golpe con temblor)
      const PUNCH = (tl, cams, origin, a, s0, s1, d) => {
        tl.set(cams, { transformOrigin: origin }, a);
        tl.to(cams, { scale: s1, duration: 0.42, ease: "power3.out" }, a);
        tl.to(cams, { scale: s0, duration: 0.55, ease: "power2.inOut" }, a + d); };
      // etiqueta amarilla: la caja se abre de izquierda a derecha sin sacudida; las letras suben desenfocadas y se asientan
      const CHIP = (tl, sel, a, b) => {
        tl.set(sel, { transformOrigin: "0% 50%", rotate: -3 }, 0);
        tl.fromTo(sel, { opacity: 0, scaleX: 0, filter: "blur(6px)" }, { opacity: 1, scaleX: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: 24, filter: "blur(6px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.42, ease: "expo.out", stagger: 0.03, immediateRender: false }, a + 0.06);
        tl.to(sel, { opacity: 0, y: -16, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, b - 0.22); };
      // ROMBO de número: se despliega de cuadrado a rombo (−45° → 0°) con desenfoque, su marco se dibuja y flota suave
      const ROMBO = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 0.5, rotation: -45, filter: "blur(14px)" }, { opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.8, ease: "expo.out", immediateRender: false }, a);
        tl.fromTo(sel + " .rb-l", { strokeDashoffset: 100 }, { strokeDashoffset: 0, duration: 0.9, ease: "power3.inOut", immediateRender: false }, a + 0.12);
        tl.fromTo(sel + " .rb-in", { y: 0 }, { y: -8, duration: Math.max(0.3, (b - a - 1.05) / 2), ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, a + 0.8);
        tl.to(sel, { opacity: 0, scale: 0.82, filter: "blur(10px)", duration: 0.25, ease: "power2.in" }, b - 0.25); };
      // la cifra SUBE dentro de la ventana («numbers moving up»): n pasos de alto H; desenfoque de movimiento mientras corre,
      // llega nítida, el rombo respira y suelta una onda suave
      const SUBE_NUM = (tl, sel, a, n, H, dur, ease) => {
        tl.fromTo(sel + " .rb-col", { y: 0 }, { y: -n * H, duration: dur, ease: ease, immediateRender: false }, a);
        tl.fromTo(sel + " .rb-col", { filter: "blur(0px)" }, { filter: "blur(5px)", duration: dur * 0.28, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, a);
        tl.fromTo(sel + " .rb-onda", { opacity: 0.85, scale: 1 }, { opacity: 0, scale: 1.4, duration: 0.8, ease: "power2.out", immediateRender: false }, a + dur * 0.45);
        tl.fromTo(sel + " .rb-in", { scale: 1 }, { scale: 1.06, duration: 0.2, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }, a + dur * 0.4); };
      // icono: botón 3D de cristal que llega inclinado en 3D y desenfocado, se endereza, dibuja su icono y flota
      const TILE = (tl, sel, t, rot = -12) => {
        tl.fromTo(sel, { opacity: 0, y: 46, scale: 0.72, rotationX: 50, rotationY: rot * 2, transformPerspective: 700, filter: "blur(10px)" },
                  { opacity: 1, y: 0, scale: 1, rotationX: 0, rotationY: 0, transformPerspective: 700, filter: "blur(0px)", duration: 0.75, ease: "expo.out", immediateRender: false }, t);
        tl.fromTo(sel + " svg *", { strokeDasharray: 400, strokeDashoffset: 400 }, { strokeDashoffset: 0, duration: 0.7, ease: "power2.inOut", stagger: 0.06, immediateRender: false }, t + 0.12);
        tl.fromTo(sel, { rotationY: 0, transformPerspective: 700 }, { rotationY: rot > 0 ? -10 : 10, transformPerspective: 700, duration: 0.9, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }, t + 0.75); };
      // v004 · apoyo que llega sin baldosa: sube con desenfoque, inclinado en 3D, y se asienta (sin rebote)
      const LLEGA = (tl, sel, t, rx = 40) => tl.fromTo(sel, { opacity: 0, y: 40, scale: 0.8, rotationX: rx, transformPerspective: 700, filter: "blur(10px)" },
        { opacity: 1, y: 0, scale: 1, rotationX: 0, transformPerspective: 700, filter: "blur(0px)", duration: 0.7, ease: "expo.out", immediateRender: false }, t);
      // dibuja trazos con pathLength=100
      const DIBUJA = (tl, sel, t, dur = 0.7, st = 0.08) => tl.fromTo(sel, { strokeDasharray: "100 100", strokeDashoffset: 100 },
        { strokeDashoffset: 0, duration: dur, ease: "power2.inOut", stagger: st, immediateRender: false }, t);
      const VELO = (tl, sel, a, b) => { tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: 0.3, ease: "power2.out", immediateRender: false }, a);
        tl.to(sel, { opacity: 0, duration: 0.25, ease: "power2.in" }, b - 0.25); };
      // ---- entradas de los títulos grandes
      // ZORRO: las letras caen con desenfoque de movimiento y frenan suave (en la v002 rebotaban); salen subiendo
      const DROP = (tl, sel, a, b) => {
        tl.set(sel + " .c", { opacity: 0 }, 0);
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: -200, scaleY: 1.35, filter: "blur(14px)" }, { opacity: 1, y: 0, scaleY: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out", stagger: 0.045, immediateRender: false }, a);
        tl.fromTo(sel, { scale: 1 }, { scale: 1.04, duration: Math.max(0.2, b - a - 1.0), ease: "sine.inOut", immediateRender: false }, a + 0.7);
        tl.to(sel + " .c", { y: -60, opacity: 0, filter: "blur(10px)", duration: 0.22, ease: "power2.in", stagger: 0.02 }, b - 0.3); };
      // VENTAJAS: una barra amarilla barre, revela las letras y se recoge (curvas suaves)
      const BARRA = (tl, sel, a, b) => {
        tl.set(sel + " .barra", { scaleX: 0, transformOrigin: "0% 50%" }, 0);
        tl.set(sel, { opacity: 1 }, a);
        tl.fromTo(sel + " .barra", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, transformOrigin: "0% 50%", duration: 0.3, ease: "power3.inOut", immediateRender: false }, a);
        tl.fromTo(sel + " .c", { opacity: 0, y: 30, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", stagger: 0.02, immediateRender: false }, a + 0.22);
        tl.fromTo(sel + " .barra", { scaleX: 1, transformOrigin: "100% 50%" }, { scaleX: 0, transformOrigin: "100% 50%", duration: 0.38, ease: "power3.inOut", immediateRender: false }, a + 0.3);
        tl.to(sel, { opacity: 0, y: -18, filter: "blur(8px)", duration: 0.22, ease: "power2.in" }, b - 0.22); };
      // TOP: llega grande y desenfocado y se asienta; dos ecos de contorno se abren despacio
      const SLAM = (tl, sel, a, b) => {
        tl.fromTo(sel, { opacity: 0, scale: 1.9, filter: "blur(20px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out", immediateRender: false }, a);
        tl.fromTo(sel + " .eco", { opacity: 0.7, scale: 1 }, { opacity: 0, scale: 1.45, duration: 0.9, ease: "power2.out", stagger: 0.12, immediateRender: false }, a + 0.12);
        tl.fromTo(sel, { scale: 1 }, { scale: 1.05, duration: Math.max(0.3, b - a - 0.8), ease: "sine.inOut", immediateRender: false }, a + 0.55);
        tl.to(sel, { opacity: 0, scale: 0.9, filter: "blur(10px)", duration: 0.22, ease: "power2.in" }, b - 0.22); };
      // GRUPOS: las letras suben desenfocadas; REDUCIDOS: llegan separadas y se juntan (se «reducen»)
      const SUBE = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, y: 60, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "expo.out", stagger: 0.035, immediateRender: false }, a);
      const JUNTA = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, x: (i, el, arr) => (i - (arr.length - 1) / 2) * 75, filter: "blur(8px)" }, { opacity: 1, x: 0, filter: "blur(0px)", duration: 0.65, ease: "expo.out", immediateRender: false }, a);
      // palabra que se asienta al ritmo de la voz (¡NO / LO / OLVIDES!): llega grande y desenfocada y frena, sin sacudida
      const SELLO = (tl, sel, a, rot = -3) => {
        tl.fromTo(sel, { opacity: 0, scale: 1.7, rotation: rot - 6, filter: "blur(12px)" }, { opacity: 1, scale: 1, rotation: rot, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }, a); };
      // EXCLUSIVA: las letras giran en 3D una a una y frenan suave
      const GIRA = (tl, sel, a) => tl.fromTo(sel + " .c", { opacity: 0, rotationX: -90, transformPerspective: 600, y: 30, filter: "blur(6px)" }, { opacity: 1, rotationX: 0, transformPerspective: 600, y: 0, filter: "blur(0px)", duration: 0.6, ease: "power4.out", stagger: 0.035, immediateRender: false }, a);"""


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


def mano(cid, t0, t1, amp=1.0):
    """Cámara en mano suave (vídeo 2): deriva lenta determinista, un punto cada 0,3 s."""
    out, t, n = [], t0, int(cid[1:])
    while t + 0.3 <= t1:
        u = t + 0.3
        x = amp * (6 * math.sin(2 * math.pi * 0.37 * u + n) + 3 * math.sin(2 * math.pi * 0.91 * u + 2 * n))
        y = amp * (4 * math.sin(2 * math.pi * 0.29 * u + 1.7 * n) + 2 * math.sin(2 * math.pi * 1.13 * u + 0.4))
        r = amp * 0.18 * math.sin(2 * math.pi * 0.23 * u + 0.9 * n)
        out.append(f'tl.to("#{cid}-hh", {{ x: {x:.2f}, y: {y:.2f}, rotation: {r:.3f}, duration: 0.3, ease: "sine.inOut" }}, {t:.2f});')
        t = u
    return "\n      ".join(out)


def letras(s):
    return "".join(f'<span class="c">{c}</span>' if c != " " else '<span class="c" style="width:.3em">&nbsp;</span>' for c in s)


def tit(id_, text, top, size, color, z=2, extra=""):
    return (f'<div class="tit" id="{id_}" style="top:{top}px;font-size:{size}px;color:{color};z-index:{z}" '
            f'data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone {extra}>{letras(text)}</div>')


def fila(id_, palabras, tile_=None, top=None):
    """Subtítulo: palabras = lista de (texto, clave); ("<br>", None) parte la línea. tile_ = (id, icono, clase) va a la izquierda."""
    h, i = [], 0
    for p, k in palabras:
        if p == "<br>":
            h.append("<br>"); continue
        h.append(f'<span class="w w{i}">{"<b>" + p + "</b>" if k else p}</span>'); i += 1
    if isinstance(tile_, str):
        t = tile_
    else:
        t = f'<div class="tile {tile_[2]}" id="{tile_[0]}"><svg viewBox="0 0 100 100">{tile_[1]}</svg></div>' if tile_ else ""
    st = f' style="top:{top}px"' if top else ""
    return (f'<div class="fila" id="{id_}"{st} data-layout-allow-overlap data-layout-allow-safe-zone>{t}'
            f'<div class="txt">{" ".join(h)}</div></div>')


def fila_js(sel, tiempos, b):
    """v003 (ref04): cada palabra llega algo más grande y desenfocada en el instante en que se dice y se asienta con frenado
    exponencial (sin salto); el bloque crece muy despacio mientras está en pantalla y sale desenfocándose antes del siguiente."""
    js = [f'tl.set("{sel}", {{ opacity: 1, y: 0, filter: "blur(0px)" }}, {tiempos[0]});']
    for i, t in enumerate(tiempos):
        js.append(f'tl.fromTo("{sel} .w{i}", {{ opacity: 0, y: 30, scale: 1.16, filter: "blur(10px)" }}, '
                  f'{{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {t});')
    js.append(f'tl.fromTo("{sel} .txt", {{ scale: 1 }}, {{ scale: 1.025, duration: {max(0.2, round(b - tiempos[0] - 0.16, 3))}, ease: "sine.out", immediateRender: false }}, {tiempos[0]});')
    js.append(f'tl.to("{sel}", {{ opacity: 0, y: -14, filter: "blur(8px)", duration: 0.16, ease: "power2.in" }}, {round(b - 0.16, 3)});')
    return "\n      ".join(js)


def chip(id_, text, extra=""):
    return f'<div class="chip" id="{id_}" data-layout-allow-overlap data-layout-allow-safe-zone {extra}>{letras(text)}</div>'


# tonos del rombo (claro arriba, oscuro abajo) para cada color de la marca que lleva cifras
TONOS = {ROJO: ("#ff6a70", "#a3121b"), VERDE: ("#3ccd88", "#016b3c")}
RB = {"lado": 188, "fs": 168, "ancho": 200, "caja": 300}      # rombo de las ventajas (1 cifra)
RB35 = {"lado": 210, "fs": 128, "ancho": 250, "caja": 320}    # rombo del «35» (2 cifras)


def alto_num(fs):
    return round(fs * 1.12)


def rombo(id_, valores, color, lado, fs, ancho, caja):
    """Insignia de número en rombo (v003). valores = tira de cifras que sube; la primera se ve al entrar, la última es la final."""
    c, H = caja / 2, alto_num(fs)
    claro, oscuro = TONOS[color]
    def cuadro(w_, extra):
        x = c - w_ / 2
        return (f'<rect x="{x:.1f}" y="{x:.1f}" width="{w_}" height="{w_}" rx="{round(w_ * 0.24)}" '
                f'transform="rotate(45 {c:.1f} {c:.1f})" stroke="{color}" {extra}/>')
    marco = lado + 34
    cara = (f'<div class="rb-cara" style="left:{c - lado / 2:.1f}px;top:{c - lado / 2:.1f}px;width:{lado}px;height:{lado}px;'
            f'border-radius:{round(lado * 0.24)}px;background:radial-gradient(70% 70% at 20% 20%, rgba(255,255,255,.34), rgba(255,255,255,0) 62%), '
            f'linear-gradient(135deg, {claro} 0%, {color} 50%, {oscuro} 100%);'
            f'box-shadow:inset 6px 6px 0 rgba(255,255,255,.20), inset -8px -8px 0 rgba(0,0,0,.14), 20px 20px 44px rgba(0,0,0,.30)"></div>')
    onda, linea = cuadro(lado, ""), cuadro(marco, 'class="rb-l" pathLength="100"')
    cifras = "".join(f'<i style="height:{H}px;line-height:{H}px;font-size:{fs}px">{v if v else "&nbsp;"}</i>' for v in valores)
    return (f'<div class="rombo" id="{id_}" style="width:{caja}px;height:{caja}px" role="img" aria-label="{valores[-1]}" '
            f'data-layout-allow-overlap data-layout-allow-safe-zone data-layout-allow-occlusion data-layout-allow-overflow><div class="rb-in">'
            f'<svg class="rb-onda" viewBox="0 0 {caja} {caja}">{onda}</svg>'
            f'<svg viewBox="0 0 {caja} {caja}">{linea}</svg>{cara}'
            f'<div class="rb-win" aria-hidden="true" data-layout-ignore style="left:{(caja - ancho) / 2:.1f}px;top:{(caja - H) / 2:.1f}px;'
            f'width:{ancho}px;height:{H}px"><div class="rb-col">{cifras}</div></div></div></div>')


def estrella8(cx, cy, R, r):
    pts = []
    for k in range(16):
        a = math.radians(-90 + 22.5 * k); rr = R if k % 2 == 0 else r
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return " ".join(pts)


def confeti(pref, cx, cy, n=16, dist=(260, 520), z=3):
    """Estrellas de 8 puntas con los colores del logo; trayectorias deterministas (ángulo áureo)."""
    html, js = [], []
    for k in range(n):
        ang = math.radians(k * 137.508 + 10); d = dist[0] + (dist[1] - dist[0]) * ((k * 0.618) % 1)
        tx, ty = d * math.cos(ang), d * math.sin(ang) * 0.85
        s = 0.55 + 0.6 * ((k * 0.381) % 1); col = LOGO8[k % 8]
        html.append(f'<svg class="conf" id="{pref}{k}" viewBox="0 0 56 56" style="left:{cx - 28}px;top:{cy - 28}px;z-index:{z}" '
                    f'data-layout-allow-overlap data-layout-allow-occlusion><polygon points="{estrella8(28, 28, 27, 13)}" fill="{col}"/></svg>')
        js.append((f"#{pref}{k}", tx, ty, s, k))
    return "\n    ".join(html), js


def confeti_js(items, t):
    out = []
    for sel, tx, ty, s, k in items:
        out.append(f'tl.fromTo("{sel}", {{ opacity: 1, x: 0, y: 0, scale: 0.2, rotation: 0 }}, {{ x: {tx:.0f}, y: {ty:.0f}, scale: {s:.2f}, rotation: {180 + 40 * (k % 5)}, '
                   f'duration: 0.7, ease: "power3.out", immediateRender: false }}, {t + 0.012 * k:.3f});')
        out.append(f'tl.to("{sel}", {{ y: {ty + 90:.0f}, opacity: 0, duration: 0.55, ease: "power1.in" }}, {t + 0.72 + 0.012 * k:.3f});')
    return "\n      ".join(out)


def rayas(id_, cubierto):
    sc = 1 if cubierto else 0
    return (f'<div class="rayas" id="{id_}" data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-overflow>'
            + "".join(f'<b style="background:{c};transform:scaleX({sc})"></b>' for c in LOGO8) + "</div>")


# ---- iconos de línea (viewBox 0 0 100 100)
I_ATOMO = ('<ellipse cx="50" cy="50" rx="44" ry="16"/><ellipse cx="50" cy="50" rx="44" ry="16" transform="rotate(60 50 50)"/>'
           '<ellipse cx="50" cy="50" rx="44" ry="16" transform="rotate(120 50 50)"/><circle cx="50" cy="50" r="6"/>')
I_MATRICULA = ('<rect x="20" y="16" width="60" height="74" rx="9"/><rect x="36" y="8" width="28" height="15" rx="5"/>'
               '<polyline points="33,56 46,69 69,42"/>')
I_BIRRETE = ('<path d="M50 18 L94 38 L50 58 L6 38 Z"/><path d="M26 48 L26 70 C37 81 63 81 74 70 L74 48"/><path d="M86 42 L86 68"/>')
I_NIVEL = ('<path d="M14 88 L14 64"/><path d="M38 88 L38 48"/><path d="M62 88 L62 30"/><path d="M86 88 L86 12"/>'
           '<polyline points="10,46 34,30 56,36 84,8"/><polyline points="70,8 84,8 84,22"/>')
I_GRUPO = ('<circle cx="50" cy="30" r="12"/><circle cx="22" cy="40" r="9"/><circle cx="78" cy="40" r="9"/>'
           '<path d="M28 86 C28 60 72 60 72 86"/><path d="M6 80 C6 62 26 58 36 64"/><path d="M94 80 C94 62 74 58 64 64"/>')
I_COHETE = ('<path d="M50 6 C66 18 72 40 66 64 L34 64 C28 40 34 18 50 6 Z"/><circle cx="50" cy="34" r="8"/>'
            '<path d="M34 48 L20 66 L34 66"/><path d="M66 48 L80 66 L66 66"/><path d="M42 72 L50 92 L58 72"/>')
I_ACTUAL = ('<path d="M82 42 A33 33 0 0 0 22 34"/><polyline points="18,16 22,34 40,30"/>'
            '<path d="M18 58 A33 33 0 0 0 78 66"/><polyline points="82,84 78,66 60,70"/>')
I_PIN = '<path d="M50 94 C50 94 18 60 18 38 A32 32 0 0 1 82 38 C82 60 50 94 50 94 Z"/><circle cx="50" cy="38" r="11"/>'


# ---- v004 · apoyos nuevos (cada uno distinto)
def ico_atomo(id_):
    orb = "".join(f'<g transform="rotate({a} 80 80)"><ellipse class="ln" pathLength="100" cx="80" cy="80" rx="72" ry="25" stroke="#fff" stroke-width="5"/></g>' for a in (0, 60, 120))
    ele = "".join(f'<circle class="el" id="{id_}-e{k}" cx="152" cy="80" r="9" fill="{AMARILLO}"/>' for k in range(3))
    return (f'<div class="ico" id="{id_}" data-layout-allow-overlap><svg viewBox="0 0 160 160" style="filter:drop-shadow(0 0 10px {AZUL}) drop-shadow(0 0 22px rgba(29,91,166,.8))">'
            f'<g id="{id_}-g">{orb}</g><circle id="{id_}-nu" cx="80" cy="80" r="14" fill="{AMARILLO}"/>{ele}</svg></div>')

def ico_ficha(id_):
    return (f'<div class="ficha" id="{id_}" data-layout-allow-overlap><div class="ok"><svg viewBox="0 0 44 44"><polyline class="ln" pathLength="100" '
            f'points="8,23 18,33 36,12" stroke="#fff" stroke-width="7"/></svg></div>'
            f'<i class="l" style="top:112px;width:98px"></i><i class="l" style="top:134px;width:70px"></i><i class="l" style="top:156px;width:84px;opacity:.6"></i></div>')

def ico_birrete(id_):
    return (f'<div class="ico" id="{id_}" data-layout-allow-overlap><svg viewBox="0 0 160 160" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))">'
            f'<path class="ln" pathLength="100" d="M80 30 L150 62 L80 94 L10 62 Z" stroke="{AMARILLO}" stroke-width="8"/>'
            f'<path class="ln" pathLength="100" d="M42 78 L42 112 C58 130 102 130 118 112 L118 78" stroke="#fff" stroke-width="8"/>'
            f'<g id="{id_}-bo"><path class="ln" pathLength="100" d="M80 62 L136 70 L136 112" stroke="{AMARILLO}" stroke-width="6"/>'
            f'<circle cx="136" cy="120" r="9" fill="{AMARILLO}"/></g></svg></div>')

def ico_barras(id_):
    cols, hs = (AZUL, VERDE, AMARILLO, ROJO), (44, 72, 98, 128)
    bars = "".join(f'<rect class="bar" x="{14 + 36 * k}" y="{146 - h}" width="26" height="{h}" rx="7" fill="{c}"/>' for k, (c, h) in enumerate(zip(cols, hs)))
    return (f'<div class="ico" id="{id_}" data-layout-allow-overlap><svg viewBox="0 0 160 160" style="filter:drop-shadow(0 8px 14px rgba(0,0,0,.35))">{bars}'
            f'<polyline class="ln fl" pathLength="100" points="10,98 54,70 88,80 140,24" stroke="#fff" stroke-width="7"/>'
            f'<polyline class="ln fl" pathLength="100" points="116,22 142,22 142,48" stroke="#fff" stroke-width="7"/></svg></div>')

def corchete(id_, lado):
    d = "M40 6 L8 6 L8 234 L40 234" if lado == "l" else "M6 6 L38 6 L38 234 L6 234"
    return (f'<svg class="brk" id="{id_}" viewBox="0 0 46 240" data-layout-allow-overlap><path class="ln" pathLength="100" d="{d}" stroke="{AMARILLO}" '
            f'stroke-width="9" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.35))"/></svg>')

def ico_destello(id_):
    rayos = "".join(f'<line class="ln ray" pathLength="100" x1="{80 + 46 * math.cos(math.radians(a)):.1f}" y1="{80 + 46 * math.sin(math.radians(a)):.1f}" '
                    f'x2="{80 + 74 * math.cos(math.radians(a)):.1f}" y2="{80 + 74 * math.sin(math.radians(a)):.1f}" stroke="{AMARILLO if k % 2 == 0 else "#fff"}" stroke-width="7"/>'
                    for k, a in enumerate(range(-90, 270, 45)))
    est = "M80 34 C84 66 94 76 126 80 C94 84 84 94 80 126 C76 94 66 84 34 80 C66 76 76 66 80 34 Z"
    return (f'<div class="ico" id="{id_}" data-layout-allow-overlap><svg viewBox="0 0 160 160" style="filter:drop-shadow(0 0 12px rgba(249,209,78,.9))">'
            f'<g id="{id_}-r">{rayos}</g><path id="{id_}-st" d="{est}" fill="#fff"/></svg></div>')

def ico_pin(id_):
    return (f'<div class="pin" id="{id_}" data-layout-allow-overlap><svg viewBox="0 0 150 170">'
            f'<defs><radialGradient id="{id_}-gr" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#ff8a8f"/><stop offset=".5" stop-color="{ROJO}"/>'
            f'<stop offset="1" stop-color="#8f0d14"/></radialGradient></defs>'
            f'<path class="ln" id="{id_}-tr" pathLength="100" d="M-40 150 C 0 110, 20 170, 75 152" stroke="#fff" stroke-width="5" stroke-dasharray="4 9" opacity=".9"/>'
            + "".join(f'<ellipse class="onda" cx="75" cy="152" rx="34" ry="11" fill="none" stroke="{ROJO}" stroke-width="4" opacity="0"/>' for _ in range(2)) +
            f'<g id="{id_}-p" style="filter:drop-shadow(0 0 14px rgba(229,29,39,.75)) drop-shadow(0 10px 12px rgba(0,0,0,.35))">'
            f'<path d="M75 150 C75 150 30 102 30 66 A45 45 0 0 1 120 66 C120 102 75 150 75 150 Z" fill="url(#{id_}-gr)"/>'
            f'<circle cx="75" cy="64" r="17" fill="#fff"/></g></svg></div>')

def persona(color):
    return (f'<svg viewBox="0 0 30 34" style="color:{color}"><circle cx="15" cy="8" r="7"/>'
            f'<path d="M2 34 C2 20 28 20 28 34 Z"/></svg>')

