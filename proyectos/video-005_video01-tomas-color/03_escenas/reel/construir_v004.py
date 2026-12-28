"""Vídeo 1 de Habita.pe, hecho de nuevo desde las tomas colorizadas del usuario (22-12-2026), v001.
Genera index.html. Uso (desde 03_escenas/reel): python3 construir_v004.py
v004: silueta fina en la toma 1 y «meses» y «nadie» más pequeñas y altas (la cabeza se recorta bien y no se comen las letras); las fotos apagadas pasan a ser
las fotos reales «malas» del usuario, a todo color, y la línea revela la buena; 2 s más de imagen de cierre.
v003 («está perfecto, solo cambia las fotos del carrusel por otros de terrenos o casas con vista de su área»): seis tomas aéreas con contorno.
v002: el carrusel ya no reaparece en 27,9 s y «publicarla con» sale antes de «que no muestran su».
Dirección: Inter Tight (la tipografía de Habita en los vídeos anteriores), frase pequeña + palabra grande, blanco / verde #45d985–#23A74F,
azul del logo #2A98D5, noche #06140c y claro #F3F7F3. Texto DETRÁS del presentador (silueta) en «propiedad», «meses», «nadie» y «Cusco».
Tres errores: número calado que se atraviesa (dentro del número ya se ve la escena). Sin cifras: no hay datos reales que las respalden.
Pedidos: 0:02 las tres imágenes del usuario; 0:07 sus fotos con efecto (apagadas → se revela su potencial); sin el cierre blanco del 0:56;
imagen de cierre oficial nueva al final. Tiempos: 01_transcripcion/transcript.json (voz del montaje)."""
import json, pathlib, math
R = pathlib.Path(__file__).parent; P = R / "../.."
E = {e["seg"]: e for e in json.load(open(P / "edl.json"))["segmentos"]}
FIN = json.load(open(P / "edl.json"))["fin_voz"]; CIERRE = 6.0; TOTAL = round(FIN + CIERRE, 4)
AUDIO = "assets/audio/mezcla_v004.wav"
ISO = (R / "assets/img/iso-habita.svg").read_text()
C2, C3, C4, C5, C6, C7, C8 = 6.6, 11.1333, 15.9333, E[3]["inicio"], E[4]["inicio"], E[5]["inicio"], E[6]["inicio"]

def vid(id_, src, ini, dur, tr, cls="full", ms=0):
    return (f'<video id="{id_}" class="clip {cls}" data-start="{ini}" data-duration="{round(dur, 4)}" data-media-start="{ms}" src="assets/{src}" '
            f'muted playsinline data-track-index="{tr}"></video>')
def pal(s):  # palabras con máscara
    return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s):
    return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(id_, s, y, x="", size=56): return f'<div class="t sm {x}" id="{id_}" style="top:{y}px;font-size:{size}px" data-layout-allow-overlap>{pal(s)}</div>'
def bg(id_, s, y, size, x=""): return f'<div class="t bg {x}" id="{id_}" style="top:{y}px;font-size:{size}px" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
def portal(k, n, ox, oy, lab):
    return f"""<div class="full portal" id="p{k}"><svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs>
      <radialGradient id="pg{k}" cx=".5" cy=".42" r=".8"><stop offset="0" stop-color="#12402a"/><stop offset=".6" stop-color="#08200f"/><stop offset="1" stop-color="#04100a"/></radialGradient>
      <mask id="pm{k}" maskUnits="userSpaceOnUse" x="-20" y="-20" width="1120" height="1960"><rect x="-20" y="-20" width="1120" height="1960" fill="#fff"/>
      <text class="pn" id="pn{k}" data-ox="{ox}" data-oy="{oy}" x="540" y="1290" text-anchor="middle" fill="#000">{n}</text></mask></defs>
      <rect x="-20" y="-20" width="1120" height="1960" fill="url(#pg{k})" mask="url(#pm{k})"/></svg>
      <div class="t sm plab" id="pl{k}" style="top:480px;font-size:64px">{pal(lab)}</div></div>"""

# --- piezas
PERS = '<circle cx="50" cy="32" r="17"/><path d="M16 88 C16 62 32 56 50 56 C68 56 84 62 84 88"/>'
def persona(k, x): return f'<svg class="per" id="per{k}" viewBox="0 0 100 100" style="left:{x}px">{PERS}</svg>'
ALT = [300, 340, 660, 320, 355]
def casa(k):
    h = ALT[k]; x = 70 + k * 192; y = 780 - h; c = "yo" if k == 2 else ""
    return (f'<g class="cs {c}" id="cs{k}"><path d="M{x} {y + 70} L{x + 86} {y} L{x + 172} {y + 70} L{x + 172} 780 L{x} 780 Z"/>'
            f'<rect class="v" x="{x + 30}" y="{y + 110}" width="42" height="46" rx="6"/><rect class="v" x="{x + 100}" y="{y + 110}" width="42" height="46" rx="6"/>'
            f'<rect class="v" x="{x + 61}" y="700" width="50" height="80" rx="6"/></g>')
pts = []
for a in range(46):  # posiciones deterministas (ángulo áureo)
    ang = a * 2.39996; rad = 150 + 270 * math.sqrt((a + .5) / 46)
    pts.append((450 + rad * math.cos(ang), 450 + rad * math.sin(ang), math.degrees(ang) % 360))
DENTRO = [(-62 < ((d + 180) % 360 - 180) < 8) for *_, d in pts]
dots = "".join(f'<circle class="{"dn" if i else "df"}" cx="{x:.0f}" cy="{y:.0f}" r="13"/>' for (x, y, d), i in zip(pts, DENTRO))
def pol(r, g): return f"{450 + r * math.cos(math.radians(g)):.1f} {450 + r * math.sin(math.radians(g)):.1f}"
SECT = f"M{pol(118, -62)} L{pol(440, -62)} A440 440 0 0 1 {pol(440, 8)} L{pol(118, 8)} A118 118 0 0 0 {pol(118, -62)} Z"
IC = {"vistas": '<path d="M8 50 C26 22 74 22 92 50 C74 78 26 78 8 50 Z"/><circle cx="50" cy="50" r="14"/>',
      "guardados": '<path d="M28 14 L72 14 L72 86 L50 68 L28 86 Z"/>',
      "mensajes": '<path d="M14 22 L86 22 L86 68 L46 68 L26 84 L28 68 L14 68 Z"/><path d="M32 40 L68 40 M32 53 L56 53"/>'}
CUR = ["M6 118 C60 112 90 96 130 92 C180 86 200 60 250 52 C300 44 330 22 394 12", "M6 116 C50 114 80 106 120 84 C160 62 210 74 260 50 C310 28 350 30 394 14",
       "M6 120 C70 118 110 108 150 98 C200 86 230 56 280 46 C330 36 350 18 394 10"]
def met(k, n):
    return (f'<div class="met" id="me{k}" style="top:{700 + k * 268}px"><div class="mi"><svg viewBox="0 0 100 100">{IC[n]}</svg></div><div class="ml">{n}</div>'
            f'<svg class="mc" viewBox="0 0 400 130"><path class="ar" d="{CUR[k]} L394 130 L6 130 Z"/><path class="ln" pathLength="100" d="{CUR[k]}"/><circle class="pt" cx="394" cy="{[12, 14, 10][k]}" r="10"/></svg></div>')
COLS = ["Interesado", "Visita", "Oferta", "Venta"]
tab = "".join(f'<div class="cl" id="cl{k}" style="left:{k * 240}px"><b>{c}</b></div>' for k, c in enumerate(COLS))
CK = '<svg viewBox="0 0 100 100"><path class="ck" pathLength="100" d="M22 52 L43 73 L80 30"/></svg>'
def fila(k, a, b): return (f'<div class="fl" id="fl{k}" style="top:{1100 + k * 154}px"><div class="nu"><span>{k + 1}</span>{CK}</div><div class="ft"><i>{a}</i><b>{b}</b></div></div>')
def ring(g):  # tarjetas del cilindro: seis tomas aéreas con su área marcada (areas.py); una copia delante y otra detrás
    return "".join(f'<div class="ct" data-k="{k}">{vid(f"ar{g}{k + 1}", f"broll/area{[1, 6, 4, 5, 2, 3][k]}.mp4", 21.7333, 2.4333, 11 + k + 6 * (g == "b"), "")}<div class="sh"></div><div class="pl"><svg viewBox="0 0 100 100"><path d="M36 26 L76 50 L36 74 Z"/></svg></div></div>' for k in range(6))
def anun(k): return (f'<div class="an" id="an{k}" style="left:{65 + (k - 1) * 330}px"><div class="ani"><img src="assets/img/anuncio{k}.jpg" alt=""><div class="gr"></div></div><div class="tag">EN VENTA</div></div>')
PIN = '<svg viewBox="0 0 100 100"><path d="M50 94 C50 94 18 60 18 38 C18 20 32 6 50 6 C68 6 82 20 82 38 C82 60 50 94 50 94 Z"/><circle cx="50" cy="38" r="12"/></svg>'

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>Habita.pe — Los tres errores al vender (vídeo 1, v004)</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: block; }}
  @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-display: block; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #06140c; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter Tight", sans-serif; background: #06140c; }}
  .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }} video, img {{ object-fit: cover; }}
  .esc {{ position: absolute; inset: 0; overflow: hidden; opacity: 0; }}
  .t {{ position: absolute; left: 60px; width: 960px; text-align: center; color: #fff; }}
  .sm {{ font-weight: 600; letter-spacing: -.012em; line-height: 1.12; text-shadow: 0 2px 18px rgba(2,14,8,.55); }}
  .bg {{ font-weight: 800; letter-spacing: -.048em; line-height: 1; left: 0; width: 1080px; white-space: nowrap; }}
  .bg .i {{ text-shadow: 0 8px 34px rgba(2,14,8,.42); }}
  .w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; }}
  .vd .i {{ background: linear-gradient(180deg, #8df5b6 0%, #45d985 45%, #1fae57 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none;
    padding: .06em .05em .16em 0; margin: -.06em -.05em -.16em 0; filter: drop-shadow(0 8px 20px rgba(2,14,8,.38)); }}
  .os {{ color: #0b2415; }} .os.sm, .os .i {{ text-shadow: none; }} .vo {{ color: #14803d; }} .vo .i {{ text-shadow: none; }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 900px; background: linear-gradient(180deg, rgba(3,16,9,.78), rgba(3,16,9,.5) 45%, rgba(3,16,9,0)); }}
  .vb {{ position: absolute; left: 0; bottom: 0; width: 1080px; height: 1080px; background: linear-gradient(0deg, rgba(3,16,9,.72), rgba(3,16,9,.62) 55%, rgba(3,16,9,0)); opacity: 0; }}
  /* S1 anuncios del usuario */
  .an {{ position: absolute; top: 1000px; width: 290px; height: 515px; opacity: 0; }}
  .ani {{ position: absolute; inset: 0; border-radius: 28px; overflow: hidden; box-shadow: 0 26px 60px rgba(2,14,8,.5); }} .an img, .ani .gr {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .ani .gr {{ background: #26332b; mix-blend-mode: color; opacity: 0; }}
  .tag {{ position: absolute; left: 50%; bottom: -26px; width: 200px; margin-left: -100px; height: 58px; line-height: 58px; border-radius: 29px; background: #1c8f49; color: #fff; font-weight: 800; font-size: 29px; text-align: center;
    letter-spacing: .02em; opacity: 0; box-shadow: 0 10px 24px rgba(2,14,8,.4); }}
  .portal {{ opacity: 0; }} .pn {{ font-family: "Inter Tight"; font-weight: 800; font-size: 900px; letter-spacing: -.02em; }}
  /* S2 fotos */
  #marco {{ position: absolute; left: 140px; top: 590px; width: 800px; height: 1000px; }}
  .fo {{ position: absolute; inset: 0; border-radius: 40px; overflow: hidden; opacity: 0; box-shadow: 0 40px 90px rgba(0,0,0,.5); }} .fo img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .fondo {{ position: absolute; left: -80px; top: -80px; width: 1240px; height: 2080px; filter: blur(46px); }}
  #vis {{ position: absolute; inset: 0; opacity: 0; }} #vis svg {{ width: 100%; height: 100%; }} #vis path {{ fill: none; stroke: #fff; stroke-width: 7; stroke-linecap: round; }} #vis svg {{ filter: drop-shadow(0 2px 7px rgba(2,14,8,.75)); }}
  #lin {{ position: absolute; top: -26px; left: 0; width: 8px; height: 1052px; margin-left: -4px; border-radius: 4px; background: #fff; box-shadow: 0 0 34px rgba(141,245,182,.9); opacity: 0; }}
  #lin i {{ position: absolute; left: -40px; top: 482px; width: 88px; height: 88px; border-radius: 50%; background: #fff; box-shadow: 0 8px 26px rgba(0,0,0,.35); }}
  #lin svg {{ position: absolute; left: -26px; top: 496px; width: 60px; height: 60px; }} #lin path {{ fill: none; stroke: #17803f; stroke-width: 12; stroke-linecap: round; stroke-linejoin: round; }}
  .claro {{ background: radial-gradient(90% 55% at 82% 8%, #cdeedb 0%, rgba(205,238,219,0) 70%), radial-gradient(80% 50% at 8% 96%, #cfe6f4 0%, rgba(207,230,244,0) 70%), #f3f7f3; }}
  .noche {{ background: radial-gradient(80% 46% at 78% 10%, #14522f 0%, rgba(20,82,47,0) 72%), radial-gradient(80% 44% at 10% 96%, #0e3a4d 0%, rgba(14,58,77,0) 72%), #06140c; }}
  /* S3 precio */
  #graf {{ position: absolute; left: 0; top: 740px; width: 1080px; height: 800px; overflow: visible; }}
  .cs path {{ fill: #c4d8cb; }} .cs .v {{ fill: #f3f7f3; }} .cs.yo path {{ fill: #23a74f; }} .cs {{ opacity: 0; }}
  #dash {{ fill: none; stroke: #0b2415; stroke-width: 6; stroke-dasharray: 20 16; }} 
  #dl {{ position: absolute; left: 70px; top: 1062px; font-weight: 800; font-size: 40px; color: #0b2415; opacity: 0; letter-spacing: -.02em; }}
  #eti {{ position: absolute; left: 390px; top: 742px; padding: 20px 34px; border-radius: 26px; background: #0b2415; color: #fff; font-weight: 800; font-size: 46px; letter-spacing: -.02em; white-space: nowrap; opacity: 0; }}
  .per {{ position: absolute; top: 1390px; width: 150px; height: 150px; opacity: 0; }} .per * {{ fill: #2a98d5; stroke: #f3f7f3; stroke-width: 4; }}
  /* S4 */
  .hz {{ position: absolute; left: 60px; width: 960px; height: 470px; border-radius: 40px; overflow: hidden; opacity: 0; box-shadow: 0 30px 80px rgba(0,0,0,.45); }} .hz video {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  /* S5 */
  #plogo {{ position: absolute; left: 230px; top: 1300px; width: 620px; height: 226px; border-radius: 60px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.4); opacity: 0; overflow: hidden; }}
  #plogo img {{ position: absolute; left: 80px; top: 38px; width: 460px; height: 150px; object-fit: contain; }} #plogo i {{ position: absolute; left: -160px; top: -40px; width: 90px; height: 320px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(69,217,133,0), rgba(69,217,133,.45), rgba(69,217,133,0)); }}
  .ct {{ position: absolute; left: 390px; top: 700px; width: 300px; height: 533px; border-radius: 28px; overflow: hidden; opacity: 0; box-shadow: 0 26px 50px rgba(2,14,8,.42); }}
  .ct video, .ct .sh {{ position: absolute; inset: 0; width: 100%; height: 100%; }} .ct .sh {{ background: #06140c; opacity: 0; }}
  .pl {{ position: absolute; left: 20px; top: 20px; width: 64px; height: 64px; border-radius: 50%; background: rgba(255,255,255,.94); }} .pl svg {{ width: 64px; height: 64px; }} .pl path {{ fill: #17803f; stroke: #17803f; stroke-width: 6; stroke-linejoin: round; }}
  #diana {{ position: absolute; left: 90px; top: 690px; width: 900px; height: 900px; overflow: visible; }} #diana .an1 {{ fill: none; stroke: rgba(255,255,255,.2); stroke-width: 3; }}
  #sect {{ fill: rgba(69,217,133,.24); stroke: #45d985; stroke-width: 5; stroke-linejoin: round; }} .df {{ fill: #7e9a8a; }} .dn {{ fill: #7e9a8a; }}
  #cen {{ position: absolute; left: 440px; top: 1040px; width: 200px; height: 200px; border-radius: 50%; background: #fff; box-shadow: 0 0 70px rgba(69,217,133,.5); }} #cen svg {{ position: absolute; left: 50px; top: 42px; width: 100px; height: 114px; }}
  .met {{ position: absolute; left: 80px; width: 920px; height: 236px; border-radius: 40px; background: linear-gradient(120deg, rgba(255,255,255,.15), rgba(255,255,255,.06)); box-shadow: inset 0 0 0 2px rgba(255,255,255,.14), 0 24px 60px rgba(0,0,0,.3); opacity: 0; }}
  .mi {{ position: absolute; left: 42px; top: 62px; width: 112px; height: 112px; border-radius: 34px; background: linear-gradient(160deg, #45d985, #1c8f49); }} .mi svg {{ position: absolute; inset: 22px; width: 68px; height: 68px; }} .mi svg * {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
  .ml {{ position: absolute; left: 186px; top: 88px; font-weight: 800; font-size: 52px; letter-spacing: -.03em; color: #fff; }}
  .mc {{ position: absolute; right: 48px; top: 54px; width: 400px; height: 130px; overflow: visible; }} .mc .ln {{ fill: none; stroke: #6ff0a4; stroke-width: 9; stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: 100; }} .mc .ar {{ fill: rgba(69,217,133,.2); opacity: 0; }} .mc .pt {{ fill: #fff; stroke: #45d985; stroke-width: 6; opacity: 0; }}
  /* S6 */
  #tab {{ position: absolute; left: 60px; top: 560px; width: 960px; height: 290px; opacity: 0; }} .cl {{ position: absolute; top: 0; width: 226px; height: 290px; border-radius: 32px; background: #fff; box-shadow: 0 16px 40px rgba(11,36,21,.1); }}
  .cl b {{ display: block; margin-top: 26px; text-align: center; font-weight: 800; font-size: 34px; letter-spacing: -.03em; color: #0b2415; }}
  #opo {{ position: absolute; left: 18px; top: 92px; width: 190px; height: 166px; border-radius: 26px; background: linear-gradient(160deg, #2fbf68, #17803f); box-shadow: 0 18px 36px rgba(23,128,63,.4); }} #opo .ca, #opo .ok {{ position: absolute; left: 45px; top: 33px; width: 100px; height: 100px; }}
  #opo path {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
  .ck {{ stroke-dasharray: 100; stroke-dashoffset: 100; }}
  #est {{ position: absolute; left: 860px; top: 196px; width: 110px; height: 110px; opacity: 0; }} #est path {{ fill: #6ff0a4; }}
  /* S7 */
  .fl {{ position: absolute; left: 70px; width: 940px; height: 136px; border-radius: 40px; background: rgba(6,26,15,.82); box-shadow: inset 0 0 0 2px rgba(255,255,255,.16), 0 20px 50px rgba(2,14,8,.35); opacity: 0; }}
  .nu {{ position: absolute; left: 24px; top: 24px; width: 88px; height: 88px; border-radius: 50%; background: linear-gradient(160deg, #3fce7b, #17803f); }} .nu span {{ position: absolute; inset: 0; line-height: 88px; text-align: center; color: #fff; font-weight: 800; font-size: 54px; }}
  .nu svg {{ position: absolute; inset: 12px; width: 64px; height: 64px; }} .nu .ck {{ fill: none; stroke: #fff; stroke-width: 14; stroke-linecap: round; stroke-linejoin: round; }}
  .ft {{ position: absolute; left: 140px; top: 18px; color: #fff; white-space: nowrap; }} .ft i {{ display: block; font-style: normal; font-weight: 600; font-size: 34px; color: #d3e6da; }} .ft b {{ display: block; font-weight: 800; font-size: 54px; letter-spacing: -.035em; line-height: 1.08; }}
  /* S8 */
  #bar {{ position: absolute; left: 80px; top: 1130px; width: 920px; height: 138px; border-radius: 69px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; }}
  #bar .av {{ position: absolute; left: 20px; top: 19px; width: 100px; height: 100px; border-radius: 50%; background: #eaf5ee; }} #bar .av svg {{ position: absolute; left: 24px; top: 20px; width: 52px; height: 60px; }}
  #msg {{ position: absolute; left: 146px; top: 42px; font-weight: 600; font-size: 42px; letter-spacing: -.02em; color: #0b2415; white-space: nowrap; }} #msg span {{ opacity: 0; }}
  #env {{ position: absolute; right: 19px; top: 19px; width: 100px; height: 100px; border-radius: 50%; background: #1c8f49; }} #env svg {{ position: absolute; left: 24px; top: 24px; width: 52px; height: 52px; }} #env path {{ fill: #fff; }}
  #pin {{ position: absolute; left: 790px; top: 620px; width: 130px; height: 130px; opacity: 0; }} #pin path {{ fill: #23a74f; }} #pin circle {{ fill: #fff; }}
  #cie {{ z-index: 30; }} #flash {{ z-index: 40; background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">

<div class="esc" id="s1" style="opacity:1"><div class="full" id="c1">{vid("v1", "video/T1V1.mp4", 0, E[1]["duracion"], 0)}
  <div class="vt" id="vt1"></div>
  {sm("a0", "¿tu", 150, size=70)}{bg("a1", "propiedad", 212, 206)}
  {sm("a2", "lleva", 118, size=64)}{bg("a3", "meses", 176, 250, "vd")}
  {bg("a4", "nadie", 130, 280)}
  {vid("v1s", "video/T1V1_sil_v004.webm", 0, 126 / 30, 1)}</div>
  <div class="vb" id="vb1"></div>{anun(1)}{anun(2)}{anun(3)}
  {bg("a5", "la compra?", 1130, 176)}
  {sm("a6", "quizá estés cometiendo", 1090, size=66)}{bg("a7", "tres", 1165, 190)}{bg("a8", "errores", 1320, 250, "vd")}</div>

<div class="esc" id="s2"><img class="fondo" id="fd1" src="assets/img/mal2.jpg" alt=""><img class="fondo" id="fd3" src="assets/img/foto3.jpg" alt=""><div class="full" id="osc" style="background:#04100a"></div>
  {sm("b0", "publicarla con", 215, size=64)}{bg("b1", "fotos", 280, 250)}
  {sm("b3", "que no muestran su", 215, size=64)}{bg("b4", "verdadero", 290, 190)}{bg("b5", "potencial", 285, 215, "vd")}
  <div id="marco"><div class="fo" id="f1"><img src="assets/img/mal2.jpg" alt=""></div><div class="fo" id="f2"><img src="assets/img/mal3.jpg" alt=""></div><div class="fo" id="f3"><img src="assets/img/mal1.jpg" alt=""></div>
   <div id="vis"><svg viewBox="0 0 800 1000"><path d="M60 170 L60 60 L170 60 M630 60 L740 60 L740 170 M740 830 L740 940 L630 940 M170 940 L60 940 L60 830"/><path d="M360 500 L440 500 M400 460 L400 540"/></svg></div>
   <div class="fo" id="g3"><img src="assets/img/foto3.jpg" alt=""></div><div id="lin"><i></i><svg viewBox="0 0 100 100"><path d="M34 26 L12 50 L34 74 M66 26 L88 50 L66 74"/></svg></div>
   <div class="fo" id="g2"><img src="assets/img/foto2.jpg" alt=""></div><div class="fo" id="g1"><img src="assets/img/foto1.jpg" alt=""></div></div>
  {portal(1, "1", 575, 1100, "error")}</div>

<div class="esc claro" id="s3">{sm("d0", "ponerle un", 200, "os", 62)}{bg("d1", "precio", 262, 210, "os")}{sm("d2", "sin analizar el", 478, "os", 62)}{bg("d3", "mercado", 540, 170, "vo")}
  {sm("d4", "alejando a posibles", 215, "os", 64)}{bg("d5", "compradores", 290, 160, "vo")}
  <svg id="graf" viewBox="0 0 1080 800">{"".join(casa(k) for k in range(5))}<defs><clipPath id="dc"><rect id="dcr" x="0" y="0" width="1080" height="800"/></clipPath></defs><path id="dash" clip-path="url(#dc)" d="M40 400 L1040 400"/></svg>
  <div id="dl">mercado</div><div id="eti">tu precio</div>{"".join(persona(k, 66 + k * 200) for k in range(5))}
  {portal(2, "2", 540, 1222, "error")}</div>

<div class="esc noche" id="s4"><div class="full" id="relw">{vid("rel", "broll/reloj.mp4", C4, 2.05, 2)}</div><div class="vt" id="vt4"></div>
  {sm("e0", "esperar", 215, size=64)}{bg("e1", "compradores", 285, 160)}
  {sm("e2", "sin una", 200, size=62)}{bg("e3", "estrategia", 262, 196, "vd")}{sm("e4", "de publicidad", 468, size=76)}
  <div class="hz" id="h1" style="top:610px">{vid("pz1", "broll/pizarra1.mp4", 17.8, 2.5333, 3, "")}</div><div class="hz" id="h2" style="top:1110px">{vid("pz2", "broll/pizarra2.mp4", 19.1, 1.2333, 4, "")}</div>
  {bg("e5", "ni seguimiento", 1260, 140)}
  {portal(3, "3", 540, 1228, "error")}</div>

<div class="esc" id="s5"><div class="full" id="c5">{vid("v3", "video/T3V1.mp4", C5, E[3]["duracion"], 5)}</div>
  <div class="full" id="ra">{ring("a")}</div><div class="full" id="c5s">{vid("v3s", "video/T3V1_sil.webm", round(C5 + 40 / 30, 4), 2.6666, 6)}</div><div class="full" id="rb">{ring("b")}</div>
  <div class="vb" id="vb5"></div>
  {sm("g0", "en", 1215, size=70)}<div id="plogo"><img src="assets/img/logo.png" alt="Habita.pe"><i></i></div>
  {sm("g4", "creamos", 1275, size=64)}{bg("g5", "videos", 1330, 210, "vd")}{sm("g6", "profesionales", 1535, size=86)}
  {sm("g7", "para llegar a", 1130, size=66)}{bg("g8", "potenciales", 1200, 178)}{bg("g9", "compradores", 1375, 160, "vd")}</div>

<div class="esc noche" id="s5b">{sm("h3", "lanzamos", 200, size=64)}{bg("h4", "anuncios", 262, 200)}{bg("h5", "segmentados", 455, 160, "vd")}
  <svg id="diana" viewBox="0 0 900 900"><circle class="an1" cx="450" cy="450" r="440"/><circle class="an1" cx="450" cy="450" r="330"/><circle class="an1" cx="450" cy="450" r="220"/><path id="sect" d="{SECT}"/>{dots}</svg><div id="cen">{ISO}</div></div>
<div class="esc noche" id="s5c">{sm("k0", "y promocionamos", 210, size=64)}{bg("k2", "su propiedad", 285, 172, "vd")}{met(0, "vistas")}{met(1, "guardados")}{met(2, "mensajes")}</div>

<div class="esc claro" id="s6"><div class="full" id="c6">{vid("v4", "video/T4V1.mp4", C6, E[4]["duracion"], 7)}<div class="vt" id="vt6"></div></div>
  {sm("m0", "además, usamos", 205, size=64)}<div id="est"><svg viewBox="0 0 100 100"><path d="M50 2 C54 34 66 46 98 50 C66 54 54 66 50 98 C46 66 34 54 2 50 C34 46 46 34 50 2 Z"/></svg></div>
  {bg("m1", "inteligencia", 268, 176)}{bg("m2", "artificial", 425, 176, "vd")}
  {sm("m3", "y un", 200, "os", 64)}{bg("m4", "CRM", 262, 270, "vo")}
  {sm("m5", "para poder gestionar mejor cada", 215, "os", 58)}{bg("m6", "oportunidad", 285, 178, "vo")}{sm("m7", "de venta", 462, "os", 70)}
  <div id="tab">{tab}<div id="opo"><svg class="ca" viewBox="0 0 100 100"><path d="M12 50 L50 16 L88 50 M22 44 L22 86 L78 86 L78 44"/></svg><div class="ok">{CK}</div></div></div></div>

<div class="esc" id="s7"><div class="full" id="c7">{vid("v5", "video/T5V1.mp4", C7, E[5]["duracion"], 8)}</div><div class="vb" id="vb7"></div>
  {sm("n0", "para poder vender tu propiedad", 1130, size=60)}{bg("n1", "no basta", 1200, 236)}{sm("n2", "solo con publicarla", 1440, size=80)}
  {fila(0, "fijar el", "precio correcto")}{fila(1, "llegar a los", "compradores adecuados")}{fila(2, "y hacer", "seguimiento a cada interesado")}</div>

<div class="esc" id="s8"><div class="full" id="c8">{vid("v6", "video/T6V1.mp4", C8, E[6]["duracion"], 9)}<div class="vt" id="vt8"></div>
  {bg("q3", "Cusco", 130, 325, "vd")}{vid("v6s", "video/T6V1_sil.webm", C8, 110 / 30, 10)}</div><div class="vb" id="vb8"></div>
  {sm("q0", "así que si quieres", 1130, size=64)}{bg("q1", "vender tu", 1200, 170)}{bg("q2", "propiedad", 1350, 205, "vd")}
  <div id="pin">{PIN}</div>
  <div id="bar"><div class="av">{ISO}</div><div id="msg">{"".join(f"<span>{c}</span>" for c in "Hola, quiero vender mi casa")}</div><div id="env"><svg viewBox="0 0 100 100"><path d="M8 14 L94 50 L8 86 L20 56 L58 50 L20 44 Z"/></svg></div></div>
  {bg("q4", "escríbenos", 1310, 190)}
  {sm("q5", "y descubre cómo podemos", 1320, size=62)}{bg("q6", "ayudarte", 1385, 220, "vd")}</div>

<div class="esc" id="cie"><img class="full" id="ci" src="assets/img/cierre.png" alt="Habita.pe Grupo Inmobiliario · Vende rápido · Compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe"></div>
<div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" src="{AUDIO}" data-track-index="30"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }};
  // tiempos escritos según la transcripción; la voz quedó recolocada por toma (labios exactos): se desplazan igual, salvo los cortes de plano
  const TR = [[0, 0], [20.3333, .042], [30.2667, .109], [36.9, .175], [47.6667, .209], [53.7, 0]];
  const real = t => {{ let d = 0; for (const [i, v] of TR) {{ if (Math.abs(t - i) < .02) return t; if (t > i) d = v; }} return t + d; }};
  ["to", "set", "fromTo"].forEach(m => {{ const o = tl[m].bind(tl); tl[m] = (...a) => {{ const k = a.length - 1; if (typeof a[k] === "number") a[k] = real(a[k]); return o(...a); }}; }});
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  // palabras: suben con desenfoque corto; letras: igual con cascada; «atras»: entra creciendo desde detrás de él
  const SM = (id, t, st = .05) => ft("#" + id + " .i", {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .32, ease: "power3.out", stagger: st }}, t);
  const BG = (id, t, st = .022) => ft("#" + id + " .i", {{ opacity: 0, y: 70, scale: .86, filter: "blur(9px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .42, ease: "expo.out", stagger: st }}, t);
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: -34, filter: "blur(8px)", duration: .2, ease: "power2.in" }}, t));
  const ON = (id, a, b) => {{ tl.set("#" + id, {{ opacity: 1 }}, a); if (b) tl.set("#" + id, {{ opacity: 0 }}, b); }};
  const FL = (t, o = .5, d = .3) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const CAM = (s, a, b, d, t, e = "none") => ft(s, a, Object.assign({{ duration: d, ease: e }}, b), t);
  const PORTAL = (k, t, zoom) => {{ const n = document.querySelector("#pn" + k), o = n.dataset.ox + " " + n.dataset.oy; tl.set("#p" + k, {{ opacity: 1 }}, t);
    ft(n, {{ scale: .55, svgOrigin: "540 960" }}, {{ scale: 1, svgOrigin: "540 960", duration: .36, ease: "expo.out" }}, t); SM("pl" + k, t + .02);
    tl.to("#pl" + k, {{ opacity: 0, y: -60, duration: .16, ease: "power2.in" }}, zoom - .04);
    ft(n, {{ scale: 1, svgOrigin: o }}, {{ scale: 26, svgOrigin: o, duration: .46, ease: "power3.in" }}, zoom); tl.set("#p" + k, {{ opacity: 0 }}, zoom + .46); }};

  // ---------- S1
  tl.set("#s1", {{ opacity: 1 }}, 0); tl.set("#s1", {{ opacity: 0 }}, {C2});
  CAM("#c1", {{ scale: 1.1, transformOrigin: "490px 480px" }}, {{ scale: 1, duration: 1.0 }}, 1.0, 0, "expo.out"); 
  CAM("#c1", {{ scale: 1 }}, {{ scale: 1.05 }}, 2.95, 1.05);
  SM("a0", 0, 0); BG("a1", 0, .012); OUT("a0 a1", 0.96);
  SM("a2", 1.1); BG("a3", 1.44, .03); OUT("a2 a3", 2.46);
  [1, 2, 3].forEach((k, i) => {{ const s = "#an" + k, t = 1.55 + i * .17;
    ft(s, {{ opacity: 0, y: 420, rotation: [-9, 5, 10][i], scale: .8 }}, {{ opacity: 1, y: 0, rotation: [-2.5, 0, 2.5][i], scale: 1, duration: .6, ease: "expo.out" }}, t);
    ft(s + " img", {{ scale: 1.14 }}, {{ scale: 1, duration: 1.7, ease: "power2.out" }}, t);
    ft(s + " .tag", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .3, ease: "back.out(1.7)" }}, 2.1 + i * .09);
    ft(s + " .gr", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, 2.62 + i * .07);
    tl.to(s, {{ y: 1000, rotation: [-16, 7, 18][i], duration: .5, ease: "power3.in" }}, 2.8 + i * .07); }});
  BG("a4", 2.6, .03); OUT("a4", 3.86);
  ft("#vb1", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, 3.05); BG("a5", 3.14); OUT("a5", 3.86);
  ft("#vt1", {{ opacity: 1 }}, {{ opacity: 0, duration: .25 }}, 3.9);
  CAM("#c1", {{ scale: 1.05, filter: "blur(0px)" }}, {{ scale: 1.46, filter: "blur(5px)", transformOrigin: "490px 480px" }}, .16, 3.98, "power2.in");
  CAM("#c1", {{ scale: 1.46, filter: "blur(5px)" }}, {{ scale: 1.4, filter: "blur(0px)" }}, .3, 4.14, "power3.out"); CAM("#c1", {{ scale: 1.4 }}, {{ scale: 1.47 }}, 2.12, 4.46);
  SM("a6", 4.12, .16); BG("a7", 5.68); BG("a8", 5.95, .03);

  // ---------- S2 · error 1: fotos
  ON("s2", {C2}, {C3}); FL({C2}, .35, .25); PORTAL(1, {C2}, 7.1);
  tl.set("#fd1, #osc", {{ opacity: 1 }}, {C2}); tl.set("#fd3", {{ opacity: 0 }}, {C2}); tl.set("#osc", {{ opacity: .72 }}, {C2});
  CAM("#marco", {{ rotation: -1.2, x: -6, y: 6 }}, {{ keyframes: [{{ rotation: .9, x: 7, y: -4 }}, {{ rotation: -.7, x: -5, y: 5 }}, {{ rotation: 0, x: 0, y: 0 }}] }}, 2.4, 7.0, "sine.inOut");
  tl.set("#f1, #vis", {{ opacity: 1 }}, {C2}); SM("b0", 7.42); BG("b1", 8.1);
  const FOTO = (s, t) => {{ tl.set(s, {{ opacity: 1 }}, t); ft(s, {{ scale: 1.07 }}, {{ scale: 1, duration: .35, ease: "expo.out" }}, t); FL(t, .55, .22); ft("#vis", {{ scale: 1.12 }}, {{ scale: 1, duration: .3, ease: "power3.out" }}, t); }};
  FOTO("#f2", 8.2); OUT("b0 b1", 8.52); FOTO("#f3", 8.76); SM("b3", 8.74, .07); BG("b4", 9.42); 
  // la línea barre la foto apagada y aparece su potencial
  tl.set("#g3, #lin", {{ opacity: 1 }}, 9.5); tl.to("#vis", {{ opacity: 0, duration: .15 }}, 9.45);
  ft("#g3", {{ clipPath: "inset(0px 100% 0px 0px round 40px)" }}, {{ clipPath: "inset(0px 0% 0px 0px round 40px)", duration: .52, ease: "power2.inOut" }}, 9.5);
  ft("#lin", {{ x: 0 }}, {{ x: 800, duration: .52, ease: "power2.inOut" }}, 9.5); tl.to("#lin", {{ opacity: 0, duration: .12 }}, 10.02);
  ft("#fd3", {{ opacity: 0 }}, {{ opacity: 1, duration: .5 }}, 9.5); tl.to("#osc", {{ opacity: .42, duration: .5 }}, 9.5);
  OUT("b4", 9.82); BG("b5", 9.96, .025);
  ft("#g3 img", {{ scale: 1.12 }}, {{ scale: 1, duration: 1.4, ease: "power2.out" }}, 9.5);
  [["#g2", 10.3, 1], ["#g1", 10.66, -1]].forEach(([s, t, d]) => {{ ft(s, {{ opacity: 0, rotationY: 80 * d, x: 260 * d, scale: .86, transformPerspective: 1600 }}, {{ opacity: 1, rotationY: 0, x: 0, scale: 1, duration: .42, ease: "expo.out" }}, t); ft(s + " img", {{ scale: 1.14 }}, {{ scale: 1.02, duration: .9, ease: "power2.out" }}, t); }});

  // ---------- S3 · error 2: precio
  ON("s3", {C3}, {C4}); PORTAL(2, {C3}, 11.6);
  SM("d0", 11.78); BG("d1", 12.18); SM("d2", 12.62, .08); BG("d3", 13.38);
  [0, 1, 3, 4, 2].forEach((k, i) => ft("#cs" + k, {{ opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }}, {{ opacity: 1, scaleY: 1, duration: k == 2 ? .6 : .45, ease: k == 2 ? "back.out(1.5)" : "expo.out" }}, k == 2 ? 12.24 : 11.85 + i * .06));
  tl.set("#eti", {{ opacity: 0 }}, {C3}); ft("#eti", {{ opacity: 0, y: 60, scale: .6 }}, {{ opacity: 1, y: 0, scale: 1, duration: .4, ease: "back.out(1.6)" }}, 12.42);
  ft("#dcr", {{ attr: {{ width: 0 }} }}, {{ attr: {{ width: 1080 }}, duration: .5, ease: "power2.inOut" }}, 13.3); tl.set("#dash", {{ opacity: 0 }}, {C3}); tl.set("#dash", {{ opacity: 1 }}, 13.3);
  ft("#dl", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: .3, ease: "power3.out" }}, 13.5);
  OUT("d0 d1 d2 d3", 13.92); SM("d4", 14.02, .1); BG("d5", 15.0);
  [0, 1, 2, 3, 4].forEach(k => {{ const s = "#per" + k; ft(s, {{ opacity: 0, y: 90, scale: .7 }}, {{ opacity: 1, y: 0, scale: 1, duration: .35, ease: "back.out(1.5)" }}, 13.86 + k * .05);
    tl.to(s, {{ x: k < 2 ? -420 - k * 160 : 420 + (4 - k) * 180, opacity: 0, duration: .75, ease: "power2.in" }}, 14.6 + [0, .22, .5, .3, .1][k]); }});

  // ---------- S4 · error 3: esperar
  ON("s4", {C4}, {C5}); PORTAL(3, {C4}, 16.36);
  CAM("#relw", {{ scale: 1.24, y: 110 }}, {{ scale: 1.15, y: 110 }}, 2, {C4}, "none"); SM("e0", 16.62); BG("e1", 17.1); OUT("e0 e1", 17.72);
  tl.to("#relw", {{ opacity: 0, scale: .9, filter: "blur(14px)", duration: .22, ease: "power2.in" }}, 17.74); tl.to("#vt4", {{ opacity: 0, duration: .2 }}, 17.74);
  ft("#h1", {{ opacity: 0, x: 700, rotation: 5 }}, {{ opacity: 1, x: 0, rotation: 0, duration: .5, ease: "expo.out" }}, 17.84); ft("#pz1", {{ scale: 1.16 }}, {{ scale: 1.02, duration: 2.5, ease: "power1.out" }}, 17.84);
  SM("e2", 17.9, .1); BG("e3", 18.3); SM("e4", 19.05, .14);
  ft("#h2", {{ opacity: 0, x: -700, rotation: -5 }}, {{ opacity: 1, x: 0, rotation: 0, duration: .5, ease: "expo.out" }}, 19.14); ft("#pz2", {{ scale: 1.16 }}, {{ scale: 1.04, duration: 1.2, ease: "power1.out" }}, 19.14);
  tl.to("#h1, #pz2", {{ filter: "brightness(.42)", duration: .25 }}, 19.72); BG("e5", 19.74, .012);

  // ---------- S5 · presentador T3, videos, anuncios, promoción
  tl.set("#s5", {{ opacity: 1 }}, {C5}); tl.set("#s5", {{ opacity: 0 }}, 24.08); tl.set("#s5", {{ opacity: 1 }}, 27.92); tl.set("#s5", {{ opacity: 0 }}, {C6});
  CAM("#c5, #c5s", {{ scale: 1.3, filter: "blur(12px)", transformOrigin: "440px 420px" }}, {{ scale: 1.04, filter: "blur(0px)" }}, .5, {C5}, "expo.out"); CAM("#c5, #c5s", {{ scale: 1.04 }}, {{ scale: 1 }}, 3.2, {C5} + .52);
  ft("#vb5", {{ opacity: 0 }}, {{ opacity: .8, duration: .3 }}, 20.9); SM("g0", 20.95); ft("#plogo", {{ opacity: 0, y: 90, scale: .8 }}, {{ opacity: 1, y: 0, scale: 1, duration: .45, ease: "back.out(1.4)" }}, 21.1);
  ft("#plogo i", {{ x: 0 }}, {{ x: 960, duration: .55, ease: "power2.inOut" }}, 21.3); OUT("g0 plogo", 21.78);
  SM("g4", 21.96); BG("g5", 22.42, .03); SM("g6", 22.98);
  // cilindro recto de 6 reels: mitad delantera por delante de él, mitad trasera por detrás de su silueta
  const ra = document.getElementById("ra"), cts = [...document.querySelectorAll("#rb .ct")], back = [...ra.querySelectorAll(".ct")];
  const giro = {{ p: 0 }}, pinta = () => {{ const p = giro.p, ent = Math.min(1, p / .22), sal = 0, r = 400 * (1 - Math.pow(1 - ent, 3)), al = Math.min(1, ent * 1.6) * (1 - sal);
    cts.forEach((c, k) => {{ const a = (k / 6) * Math.PI * 2 + p * 4.1 - .5, x = Math.sin(a) * r, z = Math.cos(a), e = .84 + .16 * z, sx = Math.max(.02, Math.abs(Math.cos(a))) * e;
      const tr = "translate(" + x.toFixed(2) + "px," + (sal * 70).toFixed(2) + "px) scale(" + (sx * (.55 + .45 * ent)).toFixed(4) + "," + (e * (.55 + .45 * ent)).toFixed(4) + ")";
      const f = z >= 0; c.style.transform = tr; back[k].style.transform = tr; c.style.opacity = f ? al : 0; back[k].style.opacity = f ? 0 : al; c.style.zIndex = Math.round(50 + z * 40); back[k].style.zIndex = Math.round(50 + z * 40);
      c.querySelector(".sh").style.opacity = ((1 - z) * .3).toFixed(3); back[k].querySelector(".sh").style.opacity = ((1 - z) * .3).toFixed(3); }}); }};
  tl.fromTo(giro, {{ p: 0 }}, {{ p: 1, duration: 2.3, ease: "none", onUpdate: pinta, immediateRender: false }}, 21.86);
  // anuncios segmentados
  tl.set("#cen, #diana .df, #diana .dn", {{ scale: 0, transformOrigin: "50% 50%" }}, 23); tl.set("#sect, #diana .an1", {{ opacity: 0 }}, 23); ON("s5b", 24.08, 26.36); FL(24.08, .4, .25); SM("h3", 24.12); BG("h4", 24.82); BG("h5", 25.34, .02);
  ft("#cen", {{ scale: 0 }}, {{ scale: 1, duration: .45, ease: "back.out(1.6)" }}, 24.14); ft("#diana .an1", {{ scale: .3, opacity: 0, svgOrigin: "450 450" }}, {{ scale: 1, opacity: 1, svgOrigin: "450 450", duration: .6, ease: "expo.out", stagger: -.07 }}, 24.16);
  ft("#diana .df, #diana .dn", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, transformOrigin: "50% 50%", duration: .3, ease: "back.out(2)", stagger: .009 }}, 24.35);
  ft("#sect", {{ opacity: 0, rotation: -230, svgOrigin: "450 450" }}, {{ opacity: 1, rotation: 0, svgOrigin: "450 450", duration: .75, ease: "power3.inOut" }}, 24.75);
  tl.to("#diana .dn", {{ fill: "#6ff0a4", scale: 1.7, duration: .3, ease: "back.out(2)", stagger: .02 }}, 25.42); tl.to("#diana .df", {{ opacity: .28, duration: .3 }}, 25.42);
  // promocionamos su propiedad
  ON("s5c", 26.36, 27.92); SM("k0", 26.38, .06); BG("k2", 27.1, .018);
  [0, 1, 2].forEach(k => {{ const s = "#me" + k, t = 26.42 + k * .16; ft(s, {{ opacity: 0, y: 130, scale: .94 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "expo.out" }}, t);
    ft(s + " .ln", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .75, ease: "power2.inOut" }}, t + .14); ft(s + " .ar", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, t + .55); ft(s + " .pt", {{ opacity: 0, scale: 0, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, transformOrigin: "50% 50%", duration: .3, ease: "back.out(2.4)" }}, t + .84); }});
  tl.to("#s5c", {{ scale: 1.25, filter: "blur(10px)", duration: .16, ease: "power2.in" }}, 27.76);
  CAM("#c5", {{ scale: 1.42, filter: "blur(10px)", transformOrigin: "440px 420px" }}, {{ scale: 1.2, filter: "blur(0px)" }}, .4, 27.92, "expo.out"); CAM("#c5", {{ scale: 1.2 }}, {{ scale: 1.26 }}, 1.94, 28.32);
  tl.set("#g4, #g5, #g6, #ra, #rb", {{ opacity: 0 }}, 24.08); tl.set("#vb5", {{ opacity: 1 }}, 27.92); SM("g7", 27.94, .1); BG("g8", 28.52); BG("g9", 29.26);

  // ---------- S6 · IA y CRM
  ON("s6", {C6}, {C7}); CAM("#c6", {{ y: 60, scale: 1.08, transformOrigin: "540px 1500px", clipPath: "inset(0px 0px 0px 0px round 0px)" }}, {{ y: 0, scale: 1 }}, .5, {C6}, "expo.out"); CAM("#c6", {{ scale: 1 }}, {{ scale: 1.03 }}, 2.1, {C6} + .55);
  SM("m0", 30.46, .12); ft("#est", {{ opacity: 0, scale: 0, rotation: -120 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: .6, ease: "power3.out" }}, 31.3); tl.to("#est", {{ scale: .78, duration: .5, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 31.92);
  BG("m1", 31.3, .02); BG("m2", 32.16, .025); OUT("m0 m1 m2 est", 32.78); tl.to("#vt6", {{ opacity: 0, duration: .25 }}, 32.8);
  CAM("#c6", {{ clipPath: "inset(0px 0px 0px 0px round 0px)", y: 0, scale: 1.03 }}, {{ clipPath: "inset(540px 60px 660px 60px round 56px)", y: 350, scale: 1 }}, .55, 32.8, "power3.inOut");
  SM("m3", 33.0); BG("m4", 33.14, .05); ft("#tab", {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, 33.2); ft(".cl", {{ opacity: 0, y: 70 }}, {{ opacity: 1, y: 0, duration: .45, ease: "expo.out", stagger: .07 }}, 33.24);
  OUT("m3 m4", 33.86); SM("m5", 33.98, .11); BG("m6", 35.38); SM("m7", 36.3, .1);
  ft("#opo", {{ opacity: 0, scale: .4, x: 0 }}, {{ opacity: 1, scale: 1, x: 0, duration: .35, ease: "back.out(1.7)" }}, 33.6);
  [[34.2, 240], [35.08, 480], [35.9, 720]].forEach(([t, x], i) => {{ ft("#opo", {{ x: x - 240, y: 0 }}, {{ keyframes: {{ y: [0, -26, 0], x: [x - 240, x - 120, x] }}, duration: .42, ease: "power2.inOut" }}, t); }});
  tl.to("#opo .ca", {{ opacity: 0, scale: .5, duration: .15 }}, 36.4); ft("#opo .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .3, ease: "power2.out" }}, 36.48); ft("#opo", {{ scale: 1 }}, {{ scale: 1.12, duration: .15, yoyo: true, repeat: 1, ease: "power2.out" }}, 36.48);
  tl.set("#opo .ck", {{ strokeDashoffset: 100 }}, 33);

  // ---------- S7 · no basta con publicarla
  tl.set(".nu", {{ scale: 0 }}, 37); ON("s7", {C7}, {C8}); CAM("#c7", {{ scale: 1.3, filter: "blur(10px)", transformOrigin: "490px 640px" }}, {{ scale: 1.08, filter: "blur(0px)" }}, .5, {C7}, "expo.out"); CAM("#c7", {{ scale: 1.08 }}, {{ scale: 1.14 }}, 3.7, {C7} + .52);
  ft("#vb7", {{ opacity: 0 }}, {{ opacity: 1, duration: .35 }}, 37.4); SM("n0", 37.68, .24); BG("n1", 39.3, .03); SM("n2", 39.82, .14); OUT("n0 n1 n2", 40.94);
  CAM("#c7", {{ scale: 1.14 }}, {{ scale: 1.32 }}, .4, 41.1, "power3.inOut"); CAM("#c7", {{ scale: 1.32 }}, {{ scale: 1.36 }}, 1.74, 41.52);
  CAM("#c7", {{ scale: 1.36 }}, {{ scale: 1.12 }}, .45, 43.28, "power3.inOut"); CAM("#c7", {{ scale: 1.12 }}, {{ scale: 1.16 }}, 1.7, 43.75); CAM("#c7", {{ scale: 1.16 }}, {{ scale: 1.3 }}, .45, 45.46, "power3.inOut"); CAM("#c7", {{ scale: 1.3 }}, {{ scale: 1.34 }}, 1.74, 45.92);
  tl.to("#vb7", {{ opacity: .5, duration: .3 }}, 41);
  [[41.62, 42.62], [43.4, 44.9], [45.54, 47.2]].forEach(([t, c], k) => {{ const s = "#fl" + k; ft(s, {{ opacity: 0, x: -160, scale: .94 }}, {{ opacity: 1, x: 0, scale: 1, duration: .5, ease: "expo.out" }}, t); ft(s + " .nu", {{ scale: 0 }}, {{ scale: 1, duration: .4, ease: "back.out(1.8)" }}, t + .08);
    tl.to(s + " .nu span", {{ opacity: 0, scale: .4, duration: .14 }}, c); ft(s + " .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .3, ease: "power2.out" }}, c + .08); ft(s + " .nu", {{ scale: 1 }}, {{ scale: 1.14, duration: .13, yoyo: true, repeat: 1 }}, c + .08); }});

  // ---------- S8 · Cusco, escríbenos
  ON("s8", {C8}, {FIN} + .6); CAM("#c8", {{ scale: 1.22, filter: "blur(10px)", transformOrigin: "500px 560px" }}, {{ scale: 1, filter: "blur(0px)" }}, .5, {C8}, "expo.out"); CAM("#c8", {{ scale: 1 }}, {{ scale: 1.04 }}, 2.9, {C8} + .52);
  tl.set("#vt8", {{ opacity: 0 }}, {C8}); ft("#vb8", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, 47.95); SM("q0", 48.05, .15); BG("q1", 49.0); BG("q2", 49.56); OUT("q0 q1 q2", 50.14);
  tl.to("#vt8", {{ opacity: 1, duration: .25 }}, 50.15); tl.to("#vb8", {{ opacity: 0, duration: .25 }}, 50.15); BG("q3", 50.3, .035); ft("#pin", {{ opacity: 0, y: -220, scale: 1.2 }}, {{ opacity: 1, y: 0, scale: 1, duration: .45, ease: "bounce.out" }}, 50.42); OUT("q3 pin", 50.86); tl.to("#vt8", {{ opacity: 0, duration: .3 }}, 51);
  tl.to("#vb8", {{ opacity: 1, duration: .25 }}, 50.86); CAM("#c8", {{ scale: 1.04 }}, {{ scale: 1 }}, .5, 51.2, "power2.inOut");
  ft("#bar", {{ opacity: 0, scaleX: .16, y: 60 }}, {{ opacity: 1, scaleX: 1, y: 0, duration: .45, ease: "expo.out" }}, 50.88); ft("#msg span", {{ opacity: 0 }}, {{ opacity: 1, duration: .01, stagger: .034 }}, 51.2); BG("q4", 50.92, .02); OUT("q4", 51.6);
  ft("#env", {{ scale: 1 }}, {{ scale: .8, duration: .09, yoyo: true, repeat: 1 }}, 52.3); SM("q5", 51.76, .22); BG("q6", 53.08, .02);

  // ---------- cierre: la imagen oficial se abre desde el botón de enviar
  tl.set("#cie", {{ opacity: 1 }}, {FIN} - .46); ft("#cie", {{ clipPath: "circle(0px at 931px 1199px)" }}, {{ clipPath: "circle(1560px at 931px 1199px)", duration: .46, ease: "power3.inOut" }}, {FIN} - .46);
  ft("#ci", {{ scale: 1.12 }}, {{ scale: 1, duration: .9, ease: "expo.out" }}, {FIN} - .3); tl.to("#ci", {{ scale: 1.035, duration: {CIERRE - .9:.2f}, ease: "none" }}, {FIN} + .9);
  window.__timelines["main"] = tl;
</script></body></html>
"""
(R / "index.html").write_text(html); print("ok", TOTAL)
