"""v010 (19-12-2026): tarjetas verticales con la proporción del reel (9:16, 300×533) y separadas entre sí (hueco ≈ 85 px:
        radio 400 en lugar del heptágono pegado); mismo cilindro recto y sincronizado.
v009 (19-12-2026): carrusel recto y sincronizado como la imagen de referencia del usuario: casi sin perspectiva (las
        tarjetas laterales no se deforman en trapecio, bordes superior e inferior alineados), tarjetas más grandes (440×380) y
        pegadas entre sí (radio del heptágono), girando juntas.
v008 (19-12-2026): carrusel igual que la referencia 9 (REFERENCIAS/pinterest/partes/video09, 1,8–4,4 s): cilindro 3D real de
        7 tarjetas casi cuadradas (380×325, esquinas muy redondeadas, sin borde) pegadas como un polígono, a la altura de la cintura;
        la del centro de frente y las laterales de perfil; entra pequeño desde detrás del presentador por un costado y se acerca,
        gira continuo de izquierda a derecha (~90°/s) y sale encogiéndose hacia el costado por detrás. Rótulos un poco más abajo.
v007 (19-12-2026): carrusel recto (todas las tarjetas a la misma altura: antes parecía inclinado) y giro 3D más suave;
        «01 / 02 / 03» del montaje sustituidos por «1 / 2 / 3» simétricos (misma posición y tamaño en los tres; los originales se
        quitan con 02_recursos/imagenes/sin_numeros_v007.py); 0:31,5–0:34,4 «usamos IA» rehecho sobre la toma limpia T4
        (fondo en blanco y negro, presentador en color, contorno verde suave y estable en lugar del destello fuerte, teléfono con
        el chat de Habby rehecho con el mismo texto y movimientos suaves).
v006 (19-12-2026): carrusel según la referencia 9 de Pinterest (REFERENCIAS/pinterest/partes/video09): 7 tarjetas
        (antes 8), más grandes (300×420), sin borde, esquinas redondeadas y sombra suave; giro en cilindro con perspectiva
        (las tarjetas laterales se giran en 3D como en la referencia) a velocidad constante, más fluido.
        Imagen de cierre: la versión enviada por el usuario (assets/img/cierre-habita-usuario-v2.png).
Vídeo 1 de Habita.pe sobre el MONTAJE FINAL del usuario (brutos/video-001_montaje-final/final_9x16.mp4), v005.
v005 (19-12-2026): 0:08 casa sin piscina ni lago: interior de una casa latina sencilla (Mixkit 8733, elegido por el usuario);
        carrusel en órbita alrededor del presentador (las tarjetas pasan por delante y por DETRÁS de él gracias
        a su silueta recortada, assets/video/t3_silueta.webm), sin deformarse (solo escala), más dinámico y con borde verde.
v004:
v004 (19-12-2026): 0:21–0:27 el carrusel del montaje mostraba piscinas/lagos; el usuario pide cambiarlas. Se usa la toma
        limpia T3 (sin gráficos, assets/video/t3_limpia.mp4, alineada a 21,043 s) y se rehace el carrusel solo con sus
        imágenes sin piscina ni lago (lotes, camino, casa, entrada) y los rótulos «en habita.pe», «creamos videos»,
        «lanzamos anuncios», ahora sincronizados con la voz.
v003:
v003 (19-12-2026), correcciones del usuario sobre v002:
- 0:07  sin redundancia: ya no se añade una tarjeta sobre el celular; desde 8,25 s la toma ES la casa (Mixkit 34015, casa
        blanca con cielo y estanque) a pantalla completa, entrando con un destello de cámara («fotos»), y los rótulos del
        montaje rehechos encima («con fotos que no muestran su verdadero» / «potencial»).
- 0:21  transición más profesional y fluida: zoom de cámara a través de la pizarra (desenfoque de movimiento) y el
        presentador aterriza con un zoom que se asienta y una luz suave (sin destello verde).
- 0:27  métricas rediseñadas: tres tarjetas de cristal (vistas, guardados, mensajes) con icono, cifra que sube y una
        curva ascendente que se dibuja; mismas cifras del montaje (12.4K, 318, 27).
- Efectos re-sincronizados con cada transición; voz +2,5 dB (02_recursos/audio/mezcla_v003.py).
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
SRC = "assets/video/fuente_0-31.6_v007.mp4"   # v007: sin los números 01/02/03 del montaje
SRC2 = "assets/video/fuente_31.5-59.mp4"   # segunda mitad del montaje, sin cambios
CORTE2 = 31.5
AUDIO = "assets/audio/mezcla_v010.wav"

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
CURVA = ("M8 150 C60 146 80 128 120 126 C160 124 180 100 220 92 C260 84 280 64 320 44 C344 32 360 26 372 16")
def fila(i, icon, label, valor, top):
    return (f'<div class="mcard" id="m{i}" style="top:{top}px"><div class="mi"><svg viewBox="0 0 200 200">{icon}</svg></div>'
            f'<div class="lb">{label}</div><div class="sube">▲ subiendo</div><div class="num">{odometro(valor)}</div>'
            f'<svg class="curva" viewBox="0 0 380 170"><path class="ar" d="{CURVA} L372 170 L8 170 Z"/><path class="ln" d="{CURVA}"/>'
            f'<circle class="pt" cx="372" cy="16" r="11"/></svg></div>')

ISO = (R / "assets/img/iso-habita.svg").read_text()

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Habita.pe — 3 errores al vender (montaje final, v005)</title>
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
      /* 0:07 · casa a pantalla completa (sustituye la toma del celular) */
      #casa {{ opacity: 0; z-index: 5; overflow: hidden; background: #070c09; }}
      #casaw {{ transform-origin: 540px 1000px; }}
      #velo-casa {{ background: linear-gradient(180deg, rgba(4,10,6,.62) 0%, rgba(4,10,6,.52) 26%, rgba(4,10,6,.32) 38%, rgba(4,10,6,0) 56%, rgba(4,10,6,.25) 100%); }}
      #flashc {{ z-index: 31; opacity: 0; background: #fff; pointer-events: none; }}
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
        background: radial-gradient(60% 45% at 50% 38%, rgba(255,250,240,.85), rgba(255,244,225,.35) 45%, rgba(255,255,255,0) 80%); }}
      /* 0:21,3–0:27,2 · carrusel rehecho (sin piscinas) */
      #car {{ z-index: 3; pointer-events: none; }}
      #silw {{ z-index: 5; transform-origin: 540px 700px; }}
      #silw video {{ object-fit: cover; }}
      #ring {{ position: absolute; left: 540px; top: 1000px; width: 0; height: 0; perspective: 9000px; z-index: 2; }}
      .ct {{ position: absolute; left: -150px; top: -266px; width: 300px; height: 533px; backface-visibility: hidden; -webkit-backface-visibility: hidden; }}
      .ct .cin {{ position: absolute; inset: 0; border-radius: 26px; overflow: hidden; opacity: 0;
        box-shadow: 0 26px 50px rgba(0,0,0,.38), 0 6px 14px rgba(0,0,0,.22); }}
      .ct img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
      .ct .sh {{ position: absolute; inset: 0; background: #06120b; opacity: 0; }}
      #car .rot {{ z-index: 10; }}
      #t3w {{ opacity: 0; }}
      /* 0:27.3–0:30.4 · métricas */
      #met {{ opacity: 0; z-index: 6; overflow: hidden; }}
      #metbg {{ filter: blur(34px) brightness(.45) saturate(1.1); transform: scale(1.2); }}
      #tinte {{ background: radial-gradient(80% 50% at 50% 45%, rgba(35,167,79,.28), rgba(5,8,6,.55) 80%); }}
      #mcab {{ position: absolute; left: 0; top: 330px; width: 1080px; display: flex; justify-content: center; opacity: 0; }}
      #mcab .pill {{ display: flex; align-items: center; gap: 20px; padding: 22px 38px 22px 26px; border-radius: 60px; background: rgba(255,255,255,.96);
        box-shadow: 0 20px 60px rgba(0,0,0,.35); font-weight: 800; font-size: 44px; letter-spacing: -.02em; color: #0c2416; }}
      #mcab .pill svg {{ width: 60px; height: 60px; }}
      .mcard {{ position: absolute; left: 90px; width: 900px; height: 330px; border-radius: 42px; opacity: 0;
        background: linear-gradient(135deg, rgba(255,255,255,.14), rgba(255,255,255,.05)); border: 2px solid rgba(255,255,255,.16);
        box-shadow: 0 30px 80px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.18); overflow: hidden; }}
      .mcard .mi {{ position: absolute; left: 48px; top: 48px; width: 96px; height: 96px; border-radius: 50%; background: #23a74f;
        box-shadow: 0 0 40px rgba(63,210,119,.55); }}
      .mcard .mi svg {{ position: absolute; left: 22px; top: 22px; width: 52px; height: 52px; overflow: visible; }}
      .mcard .mi svg * {{ fill: none; stroke: #fff; stroke-width: 14; stroke-linecap: round; stroke-linejoin: round; }}
      .mcard .lb {{ position: absolute; left: 168px; top: 70px; font-weight: 600; font-size: 34px; letter-spacing: .16em; text-transform: uppercase; color: rgba(220,240,228,.75); }}
      .mcard .num {{ position: absolute; left: 48px; top: 170px; height: 124px; overflow: hidden; display: flex; font-weight: 800; font-size: 118px;
        line-height: 124px; letter-spacing: -.035em; color: #fff; font-variant-numeric: tabular-nums; }}
      .mcard .col {{ display: block; height: 124px; overflow: hidden; }}
      .mcard .tira, .mcard .tira span, .mcard .fx {{ display: block; }}
      .mcard .tira span, .mcard .fx {{ height: 124px; }}
      .mcard .sube {{ position: absolute; left: 168px; top: 118px; font-weight: 800; font-size: 30px; color: #5ee28f; opacity: 0; letter-spacing: .04em; }}
      .mcard .curva {{ position: absolute; right: 40px; top: 120px; width: 380px; height: 170px; overflow: visible; }}
      .mcard .curva .ln {{ fill: none; stroke: #5ee28f; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; filter: drop-shadow(0 0 10px rgba(94,226,143,.7)); }}
      .mcard .curva .ar {{ fill: url(#gcurva); opacity: 0; }}
      .mcard .curva .pt {{ fill: #fff; stroke: #5ee28f; stroke-width: 6; opacity: 0; }}
      /* cierre */
      #cierre {{ z-index: 20; background: #5cc3b5; }}
      #cierre img {{ position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      /* v007 · números de los tres errores: simétricos, misma posición en los tres */
      #nums {{ z-index: 4; pointer-events: none; }}
      .num {{ position: absolute; left: 0; top: 740px; width: 1080px; text-align: center; opacity: 0; }}
      .num .nlogo {{ width: 70px; height: 70px; margin: 0 auto; }}
      .num .nlogo svg {{ width: 70px; height: 70px; }}
      .num .nlb {{ margin-top: 14px; font-weight: 600; font-size: 38px; letter-spacing: .32em; padding-left: .32em; color: #fff;
        text-transform: uppercase; text-shadow: 0 2px 14px rgba(0,0,0,.5); }}
      .num .nn {{ margin-top: 6px; font-weight: 800; font-size: 400px; line-height: .92; letter-spacing: -.04em; font-variant-numeric: tabular-nums; }}
      .num .nn span {{ display: inline-block; background: linear-gradient(180deg, #a6f7c6 0%, #45d985 46%, #1c9a49 100%); -webkit-background-clip: text;
        background-clip: text; color: transparent; filter: drop-shadow(0 0 26px rgba(60,220,120,.35)) drop-shadow(0 16px 28px rgba(0,0,0,.35)); }}
      /* v007 · 0:31,5–0:34,4 «usamos IA» sobre la toma limpia T4 */
      #ia {{ opacity: 0; z-index: 6; overflow: hidden; background: #070c09; }}
      #iaw {{ transform-origin: 540px 900px; }}
      #ia-bg {{ filter: grayscale(1) contrast(1.08) brightness(.9); }}
      #ia-glow {{ opacity: 0; filter: drop-shadow(0 0 3px rgba(124,242,169,.85)) drop-shadow(0 0 16px rgba(35,167,79,.5)); }}
      #tel {{ position: absolute; left: 640px; top: 800px; width: 330px; height: 660px; border-radius: 50px; background: #0d0f10; padding: 10px;
        box-shadow: 0 30px 60px rgba(0,0,0,.45), 0 0 0 2px #2a2d30; opacity: 0; transform-origin: 50% 60%; }}
      #tel .scr {{ position: relative; width: 100%; height: 100%; border-radius: 40px; overflow: hidden; background: #f2f4f6; font-size: 14px; color: #2b3440; }}
      #tel .isl {{ position: absolute; left: 50%; top: 18px; width: 92px; height: 26px; margin-left: -46px; border-radius: 14px; background: #0d0f10; z-index: 3; }}
      #tel .hd {{ position: absolute; left: 0; top: 0; right: 0; height: 92px; background: linear-gradient(90deg, #12604f, #1fa85a); display: flex;
        align-items: flex-end; gap: 10px; padding: 0 18px 14px; color: #fff; z-index: 2; }}
      #tel .av {{ width: 38px; height: 38px; border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center; }}
      #tel .av svg {{ width: 26px; height: 26px; }}
      #tel .hd b {{ display: block; font-size: 17px; font-weight: 800; }}
      #tel .hd small {{ display: block; font-size: 11px; opacity: .85; }}
      #tel .chat {{ position: absolute; left: 0; right: 0; top: 92px; bottom: 86px; overflow: hidden; }}
      #tel .col {{ position: absolute; left: 12px; right: 12px; bottom: 8px; display: flex; flex-direction: column; gap: 7px; }}
      #tel .m {{ overflow: hidden; flex: none; }}
      #tel .nv {{ height: 0; opacity: 0; }}
      #tel .bot, #tel .yo {{ max-width: 84%; padding: 10px 12px; border-radius: 14px; line-height: 1.32; }}
      #tel .bot {{ background: #fff; box-shadow: 0 2px 6px rgba(0,0,0,.06); }}
      #tel .yo {{ background: #1fa85a; color: #fff; margin-left: auto; font-weight: 600; }}
      #tel .op {{ display: inline-block; padding: 6px 12px; border-radius: 16px; background: #fff; border: 1px solid #dfe5ea; color: #24407a; font-size: 12.5px; margin: 2px 0; }}
      #tel .inp {{ position: absolute; left: 14px; right: 14px; bottom: 30px; height: 44px; display: flex; gap: 8px; }}
      #tel .inp span {{ flex: 1; border-radius: 12px; background: #fff; border: 1px solid #dfe5ea; padding: 12px; color: #9aa4ae; font-size: 13px; }}
      #tel .inp i {{ width: 44px; border-radius: 12px; background: #b9c3e6; }}
      #tel .ft {{ position: absolute; left: 0; right: 0; bottom: 10px; text-align: center; font-size: 9px; color: #9aa4ae; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Montaje del usuario (sin audio: el audio va remezclado aparte) -->
      <div class="full" id="basew" data-layout-allow-occlusion>
        <video id="base" class="clip full" data-start="0" data-duration="{CORTE2}" src="{SRC}" data-hf-media-start-basis="local" muted playsinline data-track-index="0"></video>
        <div class="full" id="t3w"><video id="t3" class="clip full" data-start="21.26" data-duration="6.25" src="assets/video/t3_limpia.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="8"></video></div>
        <video id="base2" class="clip full" data-start="{CORTE2}" data-duration="{round(FIN - CORTE2, 3)}" src="{SRC2}" data-hf-media-start-basis="local" muted playsinline data-track-index="7"></video>
      </div>
      <!-- 0:08,25–0:11,43 · casa que se ve bien (Mixkit 34015, ilustrativa) a pantalla completa, con los rótulos del montaje rehechos -->
      <div class="full" id="casa" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="full" id="casaw"><video id="casa-v" class="clip full" data-start="8.25" data-duration="3.18" src="assets/broll/mixkit_8733_v.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="1"></video></div>
        <div class="full" id="velo-casa"></div>
        <div class="rot sm" id="c1" style="top:430px"><span class="w">con</span> <span class="w">fotos</span> <span class="w">que</span> <span class="w">no</span> <span class="w">muestran</span> <span class="w">su</span> <span class="w">verdadero</span></div>
        <div class="rot bg blanco" id="c2" style="top:492px">{letras("potencial")}</div>
      </div>
      <div class="full" id="flashc"></div>
      <!-- v007 · 1 / 2 / 3 simétricos (sustituyen 01 / 02 / 03 del montaje) -->
      <div class="full" id="nums" data-layout-allow-occlusion data-layout-allow-overlap><div class="num" id="n1"><div class="nlogo">{ISO}</div><div class="nlb">error</div><div class="nn"><span>1</span></div></div><div class="num" id="n2"><div class="nlogo">{ISO}</div><div class="nlb">error</div><div class="nn"><span>2</span></div></div><div class="num" id="n3"><div class="nlogo">{ISO}</div><div class="nlb">error</div><div class="nn"><span>3</span></div></div></div>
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
      <!-- 0:21,3–0:27,2 · carrusel con las imágenes del usuario sin piscina ni lago + rótulos -->
      <div class="full" id="car" data-layout-allow-occlusion data-layout-allow-overlap>
        <div id="ring"><div class="ct"><div class="cin"><img src="assets/img/carrusel/casa_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/lotes_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/camino_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/entrada_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/casa_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/lotes_v10.jpg" alt=""><div class="sh"></div></div></div><div class="ct"><div class="cin"><img src="assets/img/carrusel/camino_v10.jpg" alt=""><div class="sh"></div></div></div></div>
        <div class="full" id="silw"><video id="sil" class="clip full" data-start="21.26" data-duration="6.25" src="assets/video/t3_silueta.webm" data-hf-media-start-basis="local" muted playsinline data-track-index="9"></video></div>
        <div class="rot sm" id="k1" style="top:1300px"><span class="w">en</span></div>
        <div class="rot bg verde" id="k2" style="top:1362px">{letras("habita.pe")}</div>
        <div class="rot sm" id="k3" style="top:1300px"><span class="w">creamos</span></div>
        <div class="rot bg blanco" id="k4" style="top:1362px">{letras("videos")}</div>
        <div class="rot sm" id="k5" style="top:1300px"><span class="w">lanzamos</span></div>
        <div class="rot bg verde" id="k6" style="top:1362px">{letras("anuncios")}</div>
      </div>
      <!-- 0:27.3–0:30.4 · métricas del anuncio -->
      <div class="full" id="met" data-layout-allow-occlusion data-layout-allow-overlap>
        <video id="metbg" class="clip full" data-start="27.3" data-duration="3.1" data-media-start="27.3" src="{SRC}" muted playsinline data-track-index="4"></video>
        <div class="full" id="tinte"></div>
        <svg width="0" height="0" style="position:absolute"><defs><linearGradient id="gcurva" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ee28f" stop-opacity=".45"/><stop offset="1" stop-color="#5ee28f" stop-opacity="0"/></linearGradient></defs></svg>
        <div id="mcab"><div class="pill">{ISO}<span>Tu anuncio en Habita.pe</span></div></div>
        {fila(1, P_OJO, "vistas", "12.4K", 520)}
        {fila(2, P_GUARDA, "guardados", "318", 885)}
        {fila(3, P_MSJ, "mensajes", "27", 1250)}
      </div>
      <!-- v007 · 0:31,5–0:34,4 «usamos IA» rehecho sobre la toma limpia T4 (contorno verde suave; chat de Habby del montaje, rehecho) -->
      <div class="full" id="ia" data-layout-allow-occlusion data-layout-allow-overlap>
        <div class="full" id="iaw">
          <video id="ia-bg" class="clip full" data-start="31.508" data-duration="3.0" src="assets/video/t4_limpia.mp4" data-hf-media-start-basis="local" muted playsinline data-track-index="10"></video>
          <div class="full" id="ia-glow"><video id="ia-gl" class="clip full" data-start="31.508" data-duration="3.0" src="assets/video/t4_silueta.webm" data-hf-media-start-basis="local" muted playsinline data-track-index="11"></video></div>
          <video id="ia-p" class="clip full" data-start="31.508" data-duration="3.0" src="assets/video/t4_silueta.webm" data-hf-media-start-basis="local" muted playsinline data-track-index="12"></video>
        </div>
        <div class="rot sm" id="i1" style="top:250px"><span class="w">además,</span> <span class="w">usamos</span></div>
        <div class="rot bg verde" id="i2" style="top:312px">{letras("IA")}</div>
        <div id="tel"><div class="isl"></div><div class="scr"><div class="hd"><div class="av">{ISO}</div><div><b>Habby</b><small>● Activo ahora</small></div></div>
          <div class="chat"><div class="col"><div class="m"><div class="bot">¡Hola! 👋 Soy <b>Habby</b>, tu asesor inmobiliario de Habita Perú.<br><br>Selecciona tu ruta para comenzar:</div></div><div class="m"><span class="op">Quiero comprar una propiedad</span><br><span class="op">Quiero vender una propiedad</span><br><span class="op">Quiero hablar con un asesor / agente de ventas</span></div><div class="m nv" id="c1m"><div class="yo">Quiero vender una propiedad</div></div><div class="m nv" id="c2m"><div class="bot">Excelente. Te ayudaré a vender mejor y más rápido con soporte comercial, fotos, video, cámaras, drones y difusión. ¿Qué tipo de inmueble deseas vender?</div></div><div class="m nv" id="c3m"><span class="op">Quiero vender mi terreno</span><br><span class="op">Quiero vender mi departamento</span><br><span class="op">¿Qué beneficios tengo al vender con Habita?</span><br><span class="op">Quiero una llamada de asesor</span></div><div class="m nv" id="c4m"><div class="yo">Una casa en San Blas, Cusco</div></div><div class="m nv" id="c5m"><div class="bot">¡Perfecto! 🙌 Con fotos profesionales, video con dron y anuncios segmentados mostramos tu casa a compradores calificados. ¿Te agendo una llamada con un asesor hoy?</div></div></div></div>
          <div class="inp"><span>Escribe tu consulta...</span><i></i></div><div class="ft">Habby puede cometer errores. Verifica información importante.</div></div></div>
      </div>
      <div class="full" id="flash"></div>
      <!-- 0:59 · cierre: imagen de Habita (la de todos los vídeos) -->
      <div class="full clip" id="cierre" data-start="{FIN}" data-duration="{CIERRE}" data-track-index="5">
        <img id="cierre-img" data-layout-allow-overflow src="assets/img/cierre-habita-usuario-v2.png" alt="Habita.pe · Vende rápido, compra inteligente · 917 442 678 · www.habita.pe">
      </div>
      <audio id="audio" class="clip" src="{AUDIO}" data-start="0" data-duration="{TOTAL}" data-track-index="6" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      // 0:08,25 · la toma pasa a ser la casa: destello de cámara («fotos») y zoom lento hacia la casa
      tl.set("#casa", {{ opacity: 1 }}, 8.25);
      tl.fromTo("#flashc", {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out", immediateRender: false }}, 8.25);
      tl.fromTo("#casaw", {{ scale: 1.12, filter: "blur(10px)" }}, {{ scale: 1.0, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 8.25);
      tl.to("#casaw", {{ scale: 1.07, duration: 2.6, ease: "none" }}, 8.75);
      [8.40, 8.68, 9.30, 9.33, 9.40, 9.88, 10.02].forEach((t, i) => tl.fromTo(`#c1 .w:nth-child(${{i + 1}})`, {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.22, ease: "power3.out", immediateRender: false }}, t));
      tl.fromTo("#c2 .c", {{ opacity: 0, y: 40, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.34, ease: "back.out(1.6)", stagger: 0.03, immediateRender: false }}, 10.65);
      tl.to(["#c1", "#c2"], {{ opacity: 0, filter: "blur(8px)", duration: 0.16, ease: "power2.in" }}, 11.25);
      tl.set("#casa", {{ opacity: 0 }}, 11.43);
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
      // 0:21 · transición fluida: la cámara «atraviesa» la pizarra (zoom con desenfoque de movimiento) y aterriza en el presentador
      tl.fromTo("#mk", {{ scale: 1, filter: "blur(0px) brightness(1)" }}, {{ scale: 1.35, filter: "blur(18px) brightness(1.25)", duration: 0.3, ease: "power3.in", immediateRender: false }}, 20.98);
      tl.set("#mk", {{ opacity: 0 }}, 21.28);
      tl.fromTo("#flash", {{ opacity: 0.75 }}, {{ opacity: 0, duration: 0.55, ease: "power2.out", immediateRender: false }}, 21.24);
      tl.fromTo("#basew", {{ scale: 1.22, filter: "blur(16px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out", immediateRender: false }}, 21.28);
      // 0:21,26 · toma limpia (tapa el carrusel con piscinas del montaje) + carrusel nuevo y rótulos al ritmo de la voz
      tl.set("#t3w", {{ opacity: 1 }}, 21.26);
      tl.set("#t3w", {{ opacity: 0 }}, 27.5);
      // carrusel = cilindro 3D como la referencia 9: 7 caras pegadas (radio = ancho / (2·tan(π/7)) + holgura), solo se ven las caras
      // delanteras (backface oculto); gira de izquierda a derecha a velocidad constante
      const CTS = Array.from(document.querySelectorAll("#ring .ct")); const NC = CTS.length; const RAD = 400; const orb = {{ a: -0.9 }};
      const PLACE = () => CTS.forEach((el, i) => {{
        const th = orb.a + i * 2 * Math.PI / NC;
        el.style.transform = "rotateY(" + (th * 180 / Math.PI).toFixed(3) + "deg) translateZ(" + RAD + "px)";
        el.querySelector(".sh").style.opacity = (0.28 * (1 - Math.max(0, Math.cos(th)))).toFixed(3); }});
      PLACE();
      tl.fromTo(orb, {{ a: -0.9 }}, {{ a: -0.9 + 1.55 * Math.PI * 5.65 / 3.1, duration: 5.65, ease: "none", immediateRender: false, onUpdate: PLACE }}, 21.4);
      // entrada: pequeño y por detrás, a la derecha del presentador; viene al centro y crece; pasa delante de él a mitad de camino
      tl.fromTo("#ring", {{ x: 250, y: -40, scale: 0.32 }}, {{ x: 0, y: 0, scale: 1, duration: 0.95, ease: "power2.inOut", immediateRender: false }}, 21.4);
      tl.set("#ring", {{ zIndex: 2 }}, 21.4);
      tl.set("#ring", {{ zIndex: 8 }}, 21.82);
      tl.fromTo("#car .cin", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power1.out", stagger: 0.03, immediateRender: false }}, 21.42);
      // salida: se encoge hacia la derecha y se va por detrás de él
      tl.to("#ring", {{ x: 260, y: -40, scale: 0.18, duration: 0.85, ease: "power2.in" }}, 26.2);
      tl.set("#ring", {{ zIndex: 2 }}, 26.62);
      tl.fromTo("#silw", {{ scale: 1.22, filter: "blur(16px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.6, ease: "expo.out", immediateRender: false }}, 21.28);
      const PAL = (sm, bg, a, b, fin) => {{
        tl.fromTo(sm + " .w", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.22, ease: "power3.out", immediateRender: false }}, a);
        tl.fromTo(bg + " .c", {{ opacity: 0, y: 40, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.34, ease: "back.out(1.6)", stagger: 0.03, immediateRender: false }}, b);
        tl.to([sm, bg], {{ opacity: 0, filter: "blur(8px)", duration: 0.16, ease: "power2.in" }}, fin); }};
      PAL("#k1", "#k2", 21.36, 21.45, 22.12);
      PAL("#k3", "#k4", 22.26, 22.91, 24.62);
      PAL("#k5", "#k6", 24.81, 25.48, 27.12);
      tl.to("#car .cin", {{ opacity: 0, duration: 0.15, ease: "power1.in" }}, 26.92);
      // 0:27.3 · métricas
      tl.fromTo("#met", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15, immediateRender: false }}, 27.3);
      tl.fromTo("#mcab", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, 27.3);
      tl.fromTo("#mcab svg", {{ rotate: -90, scale: 0.4 }}, {{ rotate: 0, scale: 1, duration: 0.5, ease: "back.out(2)", immediateRender: false }}, 27.35);
      const MET = (sel, a, b) => {{
        tl.fromTo(sel, {{ opacity: 0, y: 80, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "expo.out", immediateRender: false }}, a);
        tl.fromTo(sel + " .mi svg *", {{ strokeDasharray: 600, strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: 0.5, ease: "power2.out", immediateRender: false }}, a + 0.05);
        tl.fromTo(sel + " .ln", {{ strokeDasharray: 520, strokeDashoffset: 520 }}, {{ strokeDashoffset: 0, duration: b - a, ease: "power2.inOut", immediateRender: false }}, a + 0.1);
        tl.fromTo(sel + " .ar", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power1.out", immediateRender: false }}, b - 0.5);
        tl.fromTo(sel + " .pt", {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)", svgOrigin: "372 16", immediateRender: false }}, b);
        document.querySelectorAll(sel + " .tira").forEach((el) => {{
          tl.fromTo(el, {{ y: 0 }}, {{ y: -124 * Number(el.dataset.p), duration: b - a - 0.15 * Number(el.dataset.k), ease: "power3.out", immediateRender: false }}, a + 0.08); }});
        tl.fromTo(sel + " .sube", {{ opacity: 0, x: -16 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "back.out(2)", immediateRender: false }}, b - 0.35); }};
      MET("#m1", 27.45, 29.6); MET("#m2", 27.85, 29.75); MET("#m3", 28.25, 29.9);
      tl.to("#met", {{ opacity: 0, scale: 1.08, filter: "blur(14px)", duration: 0.18, ease: "power2.in" }}, 30.24);
      // v007 · 1 / 2 / 3: mismo bloque centrado en los tres errores (sobre el plano desenfocado del montaje)
      [[1, 7.12, 8.2], [2, 11.47, 12.3], [3, 16.47, 17.3]].forEach(([i, a, z]) => {{
        const n = "#n" + i;
        tl.set(n, {{ opacity: 1 }}, a);
        tl.fromTo(n + " .nn", {{ scale: 1.3, opacity: 0, filter: "blur(14px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, a);
        tl.fromTo([n + " .nlogo", n + " .nlb"], {{ y: 18, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.32, ease: "power3.out", stagger: 0.05, immediateRender: false }}, a + 0.1);
        tl.to(n + " .nn", {{ scale: 1.04, duration: z - a - 0.42, ease: "none" }}, a + 0.42);
        tl.to(n, {{ opacity: 0, scale: 0.94, filter: "blur(8px)", duration: 0.14, ease: "power2.in" }}, z);
      }});
      // v007 · 0:31,5 «usamos IA»: toma limpia T4 en blanco y negro, presentador en color y contorno verde suave y estable
      tl.set("#ia", {{ opacity: 1 }}, 31.53);
      tl.fromTo("#iaw", {{ scale: 1.2, filter: "blur(16px)" }}, {{ scale: 1, filter: "blur(0px)", duration: 0.55, ease: "expo.out", immediateRender: false }}, 31.53);
      tl.to("#iaw", {{ scale: 1.03, duration: 2.28, ease: "sine.inOut" }}, 32.08);
      tl.fromTo("#ia-glow", {{ opacity: 0 }}, {{ opacity: 0.8, duration: 0.7, ease: "sine.inOut", immediateRender: false }}, 32.45);
      tl.fromTo("#i1 .w", {{ opacity: 0, y: 10, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.24, ease: "power3.out", stagger: 0.62, immediateRender: false }}, 31.64);
      tl.fromTo("#i2 .c", {{ opacity: 0, y: 40, scale: 1.25, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.36, ease: "back.out(1.4)", stagger: 0.05, immediateRender: false }}, 32.62);
      tl.to(["#i1", "#i2"], {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, 34.08);
      tl.fromTo("#tel", {{ opacity: 0, x: 150, rotationY: -32, rotation: 6, transformPerspective: 1200 }},
        {{ opacity: 1, x: 0, rotationY: -10, rotation: 2, duration: 0.6, ease: "power3.out", immediateRender: false }}, 32.38);
      tl.to("#tel", {{ y: -14, rotationY: -6, duration: 1.2, ease: "sine.inOut" }}, 32.98);
      [["#c1m", 32.95], ["#c2m", 33.3], ["#c3m", 33.6], ["#c4m", 33.85], ["#c5m", 34.0]].forEach(([m, t]) =>
        tl.fromTo(m, {{ height: 0, opacity: 0 }}, {{ height: "auto", opacity: 1, duration: 0.28, ease: "power2.out", immediateRender: false }}, t));
      tl.to("#tel", {{ opacity: 0, x: 40, filter: "blur(8px)", duration: 0.2, ease: "power2.in" }}, 34.2);
      tl.to("#iaw", {{ filter: "blur(16px)", duration: 0.12, ease: "power1.in" }}, 34.3);
      tl.to("#ia", {{ opacity: 0, duration: 0.1, ease: "none" }}, 34.36);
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
