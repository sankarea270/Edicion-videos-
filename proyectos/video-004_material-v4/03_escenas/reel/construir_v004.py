"""Vídeo 4 de Habita.pe, v003 (28-12-2026): rehecho con el estilo de los vídeos 1, 2 y 3. Genera index.html. Uso (desde 03_escenas/reel): python3 construir_v003.py
Pedido: «correcciones del cierre, mejoras de audio, música de fondo acorde, estilo de animaciones de letras y demás como nuestro estilo ya trabajado, usa también el
logo de Habita, iconos no básicos ni robóticos, profesional, elegante y moderno».
Dirección: Poppins (tipografía del vídeo 2, pedida para este), frase pequeña + palabra grande; blanco / verde #45d985–#23A74F, azul del logo #2A98D5, noche #06140c, claro #F3F7F3.
Hilo visual: el isotipo es la puerta de Habita (se entra por ella en 13,0 s y se sale al cierre). Objetos 3D propios (02_recursos/3d); las casas son ilustraciones, sin precios ni datos.
Tiempos: 01_transcripcion/palabras_montaje.json."""
import json, pathlib
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).parent; P = R / "../.."; ED = json.load(open(P / "edl.json")); E = {e["seg"]: e for e in ED["segmentos"]}
FIN = round(sum(e["duracion"] for e in E.values()), 4); CIERRE = 6.0; TOTAL = round(FIN + CIERRE, 4); AUDIO = "assets/audio/mezcla_v003.wav"
C2, C3, C4, C5, C6 = (E[k]["inicio"] for k in (2, 3, 4, 5, 6)); ISO = (R / "assets/img/iso-habita.svg").read_text(); FU = {w: R / f"assets/fonts/poppins-latin-{w}-normal.woff2" for w in (600, 800)}
TF = TTFont(FU[800]); CM, HM = TF.getBestCmap(), TF["hmtx"]
def cabe(s, px, ancho, tr=-.045): return min(px, int(ancho / (sum(HM[CM.get(ord(c), CM[97])][0] for c in s) / TF["head"].unitsPerEm + tr * len(s))))      # tamaño que cabe en el ancho útil
def vid(id_, src, ini, dur, tr, cls="full", ms=0): return f'<video id="{id_}" class="clip {cls}" data-start="{round(ini, 4)}" data-duration="{round(dur, 4)}" data-media-start="{ms}" src="assets/{src}" muted playsinline data-track-index="{tr}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(id_, s, y, x="", size=60, st=""): return f'<div class="t sm {x}" id="{id_}" style="top:{y}px;font-size:{cabe(s, size, 1000)}px;{st}" data-layout-allow-overlap>{pal(s)}</div>'
def bg(id_, s, y, size=300, x="", an=970, st=""): return f'<div class="t bg {x}" id="{id_}" style="top:{y}px;font-size:{cabe(s, size, an)}px;{st}" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
def ico(id_, d, ini, n, tr, x, y, w, h): return f'<div class="ic" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{vid(id_ + "v", f"video/i3_{d}.webm", ini, n / 30, tr, "")}</div>'
def tj(id_, k, x, y, w=290, cls=""): return f'<div class="tj {cls}" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{round(w * .98)}px"><img src="assets/img/il{k}.jpg" alt=""><b style="width:72%"></b><b class="c" style="width:48%"></b><em></em></div>'
PUERTA = "M191 447 L191 384 A65 65 0 0 1 321 384 L321 447 Z"
ISOP = '<polygon fill="#2A98D5" points="92,66 191,66 191,204 92,282"/><polygon fill="#2A98D5" points="321,66 420,66 420,282 321,204"/><path fill="#23A74F" d="M92,339 L256,208 L420,339 L420,446 L321,446 L321,384 A65,65 0 0 0 191,384 L191,446 L92,446 Z"/>'
LUPA = '<svg viewBox="0 0 100 100"><circle cx="43" cy="43" r="25"/><path d="M62 62 L84 84"/></svg>'; FLE = '<svg viewBox="0 0 100 100"><path d="M18 50 L80 50 M54 24 L80 50 L54 76"/></svg>'; CK = '<svg viewBox="0 0 100 100"><path class="ck" pathLength="100" d="M22 52 L43 73 L80 30"/></svg>'
CUR = '<svg viewBox="0 0 100 120"><path d="M14 6 L14 88 L34 70 L48 104 L64 97 L50 64 L78 62 Z"/></svg>'
CARAC = ['<path d="M12 78 L12 30 M12 62 L88 62 L88 78 M88 62 L88 50 C88 42 82 38 74 38 L44 38 L44 62 M28 50 m-8 0 a8 8 0 1 0 16 0 a8 8 0 1 0 -16 0"/>', '<path d="M10 52 L90 52 C90 70 80 80 66 80 L34 80 C20 80 10 70 10 52 Z M22 52 L22 26 C22 14 40 14 40 26 M32 28 L48 28 M30 80 L26 90 M70 80 L74 90"/>', '<path d="M12 60 L20 40 C22 34 26 32 32 32 L68 32 C74 32 78 34 80 40 L88 60 L88 78 L12 78 Z M12 60 L88 60 M28 69 L30 69 M70 69 L72 69"/>']
def fila(k, n, ctrl): return f'<div class="fi" id="fi{k}" style="top:{676 + k * 280}px"><span>{n}</span>{ctrl}</div>'
riel = "".join(f'<div class="ri" id="ri{f}" style="top:{[50, 330, 610, 890][f]}px">' + "".join(tj(f"r{f}_{k}", (k * 2 + f) % 6, k * 268, 0, 244) for k in range(9)) + "</div>" for f in range(4))
A1 = [(24, 520, 1), (92, 850, 4), (14, 1185, 2), (770, 505, 0), (706, 838, 5), (776, 1170, 3)]

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>Habita.pe — Encuentra tu propiedad (vídeo 4, v003)</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: block; }}
  @font-face {{ font-family: "Poppins"; src: url("assets/fonts/poppins-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-display: block; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #06140c; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Poppins", sans-serif; background: #06140c; }}
  .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }} video, img {{ object-fit: cover; }}
  .esc {{ position: absolute; inset: 0; overflow: hidden; opacity: 0; }}
  .t {{ position: absolute; left: 40px; width: 1000px; text-align: center; color: #fff; }}
  .sm {{ font-weight: 600; letter-spacing: -.02em; line-height: 1.12; text-shadow: 0 2px 18px rgba(2,14,8,.6); white-space: nowrap; }}
  .bg {{ font-weight: 800; letter-spacing: -.045em; line-height: 1.04; left: 0; width: 1080px; white-space: nowrap; }}
  .bg .i {{ text-shadow: 0 8px 34px rgba(2,14,8,.45); }}
  .w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; }}
  .vd .i {{ background: linear-gradient(180deg, #8df5b6 0%, #45d985 45%, #1fae57 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none;
    padding: .06em .05em .2em 0; margin: -.06em -.05em -.2em 0; filter: drop-shadow(0 8px 20px rgba(2,14,8,.42)); }}
  .os {{ color: #0b2415; }} .os.sm, .os .i {{ text-shadow: none; }} .vo {{ color: #14803d; }} .vo .i {{ text-shadow: none; }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 820px; background: linear-gradient(180deg, rgba(3,16,9,.62), rgba(3,16,9,.46) 45%, rgba(3,16,9,0)); }}
  .vb {{ position: absolute; left: 0; bottom: 0; width: 1080px; height: 1000px; background: linear-gradient(0deg, rgba(3,16,9,.4), rgba(3,16,9,.56) 48%, rgba(3,16,9,0)); opacity: 0; }}
  .claro {{ background: radial-gradient(90% 55% at 82% 8%, #cdeedb 0%, rgba(205,238,219,0) 70%), radial-gradient(80% 50% at 8% 96%, #cfe6f4 0%, rgba(207,230,244,0) 70%), #f3f7f3; }}
  .noche {{ background: radial-gradient(80% 46% at 78% 10%, #14522f 0%, rgba(20,82,47,0) 72%), radial-gradient(80% 44% at 10% 96%, #0e3a4d 0%, rgba(14,58,77,0) 72%), #06140c; }}
  .ic {{ position: absolute; opacity: 0; }} .ic video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }}
  .som {{ position: absolute; border-radius: 50%; opacity: 0; }}
  /* tarjetas de anuncio: ilustración + líneas, sin datos */
  .tj {{ position: absolute; border-radius: 30px; background: #fff; box-shadow: 0 26px 56px rgba(2,14,8,.42); overflow: hidden; }} .tj img {{ position: absolute; left: 5%; top: 5%; width: 90%; height: 60%; border-radius: 20px; }}
  .tj b {{ position: absolute; left: 7%; top: 72%; height: 5.5%; border-radius: 9px; background: #cfdcd3; }} .tj b.c {{ top: 82%; background: #e3ebe6; }} .tj em {{ position: absolute; right: 7%; bottom: 8%; width: 15%; height: 15%; border-radius: 50%; background: #23a74f url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M30 50 L70 50 M52 32 L70 50 L52 68' fill='none' stroke='white' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/100% no-repeat; }}
  .an, #ap1, #ap2, #ap3 {{ opacity: 0; }}
  /* anuncio con poca información */
  #vac {{ position: absolute; left: 190px; top: 640px; width: 700px; height: 860px; border-radius: 52px; background: linear-gradient(160deg, #fdfffe, #e4ece7); box-shadow: 0 50px 110px rgba(0,0,0,.55); opacity: 0; }}
  #vac .fo {{ position: absolute; left: 36px; top: 36px; width: 628px; height: 420px; border-radius: 34px; background: linear-gradient(150deg, #d5e0d9, #b9c9bf); }} #vac svg {{ position: absolute; left: 224px; top: 120px; width: 180px; height: 180px; }} #vac svg * {{ fill: none; stroke: #8ea397; stroke-width: 6; stroke-linecap: round; stroke-linejoin: round; }}
  #vac u {{ position: absolute; left: 44px; height: 34px; border-radius: 17px; background: #ccd8d1; }}
  /* buscador */
  .bar {{ position: absolute; left: 70px; width: 940px; height: 142px; border-radius: 71px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; }}
  .bar .av {{ position: absolute; left: 20px; top: 20px; width: 102px; height: 102px; border-radius: 50%; background: #eaf5ee; }} .bar .av svg {{ position: absolute; left: 25px; top: 21px; width: 52px; height: 60px; }}
  .bar .tx {{ position: absolute; left: 150px; top: 40px; font-weight: 600; font-size: 46px; letter-spacing: -.03em; color: #0b2415; white-space: nowrap; }} .tx span {{ opacity: 0; }}
  .bar .go {{ position: absolute; right: 20px; top: 20px; width: 102px; height: 102px; border-radius: 50%; background: linear-gradient(160deg, #35c56e, #17803f); }} .go svg {{ position: absolute; inset: 22px; width: 58px; height: 58px; }} .go svg * {{ fill: none; stroke: #fff; stroke-width: 11; stroke-linecap: round; stroke-linejoin: round; }}
  .cur {{ position: absolute; width: 84px; height: 100px; opacity: 0; filter: drop-shadow(0 8px 14px rgba(2,14,8,.45)); }} .cur path {{ fill: #fff; stroke: #0b2415; stroke-width: 6; stroke-linejoin: round; }}
  #plogo {{ position: absolute; left: 210px; top: 1250px; width: 660px; height: 270px; border-radius: 66px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; overflow: hidden; }} #plogo img {{ position: absolute; left: 60px; top: 2px; width: 540px; height: 264px; object-fit: contain; opacity: 0; }}
  #plogo i {{ position: absolute; left: -170px; top: -40px; width: 90px; height: 360px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(69,217,133,0), rgba(69,217,133,.4), rgba(69,217,133,0)); }}
  /* filtros */
  .fi {{ position: absolute; left: 60px; width: 960px; height: 252px; border-radius: 48px; background: #fff; box-shadow: 0 22px 54px rgba(11,36,21,.12); opacity: 0; }} .fi > span {{ position: absolute; left: 236px; top: 40px; font-weight: 800; font-size: 50px; letter-spacing: -.04em; color: #0b2415; }}
  .sl {{ position: absolute; left: 240px; top: 158px; width: 640px; height: 14px; border-radius: 7px; background: #dbe6df; }} .sl i {{ position: absolute; left: 0; top: 0; width: 640px; height: 14px; border-radius: 7px; background: linear-gradient(90deg, #45d985, #1c8f49); }} .sl b {{ position: absolute; left: 0; top: -19px; width: 52px; height: 52px; margin-left: -26px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 7px #1c8f49, 0 12px 22px rgba(11,36,21,.25); }}
  .chi {{ position: absolute; left: 236px; top: 122px; width: 400px; height: 78px; border-radius: 39px; background: #e7f6ed; font-weight: 600; font-size: 38px; line-height: 78px; padding-left: 34px; color: #14693a; }} .chi div {{ position: absolute; right: 12px; top: 11px; width: 56px; height: 56px; border-radius: 50%; background: #1c8f49; }} .chi svg {{ position: absolute; inset: 10px; width: 36px; height: 36px; }}
  .ck {{ fill: none; stroke: #fff; stroke-width: 15; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  .cr {{ position: absolute; top: 116px; width: 96px; height: 96px; border-radius: 32px; background: #e4ece7; }} .cr i {{ position: absolute; inset: 0; border-radius: 32px; background: linear-gradient(160deg, #3fce7b, #17803f); opacity: 0; }} .cr svg {{ position: absolute; inset: 20px; width: 56px; height: 56px; }} .cr svg * {{ fill: none; stroke: #7d9487; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }}
  /* asistente */
  .op {{ position: absolute; top: 1290px; width: 306px; height: 320px; opacity: 0; }} .op .tj {{ position: absolute; left: 0 !important; top: 0 !important; width: 306px !important; height: 312px !important; }}
  .cor {{ position: absolute; right: -18px; top: -26px; width: 104px; height: 104px; border-radius: 50%; background: linear-gradient(160deg, #3fce7b, #17803f); box-shadow: 0 14px 30px rgba(2,14,8,.45); opacity: 0; }} .cor svg {{ position: absolute; inset: 22px; width: 60px; height: 60px; }} .cor path {{ fill: #fff; }} .cor .ck {{ fill: none; }}
  .ri {{ position: absolute; left: 0; width: 2412px; height: 250px; }}
  #eleg {{ position: absolute; left: 350px; top: 930px; width: 380px; height: 390px; opacity: 0; }} #eleg .tj {{ width: 380px !important; height: 376px !important; }}
  #cie, #por2 {{ z-index: 30; }} #flash {{ z-index: 40; background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">

<div class="esc" id="s1" style="opacity:1"><div class="full" id="c1">{vid("v1", "video/T1.mp4", 0, E[1]["duracion"], 0)}<div class="vt" id="vt1"></div>
  <div class="full" id="ap1">{vid("ap1v", "video/ap_tableta.mp4", 1.4, 46 / 30, 21)}<div class="vt" style="opacity:.9"></div></div>
  {sm("a0", "¿cuántas", 178, size=76)}{bg("a1", "propiedades", 262, 200)}
  {sm("a2", "has visto en", 168, size=70)}{bg("a3", "internet", 240, 230, "vd")}
  {sm("a4", "y", 168, size=70)}{bg("a5", "ninguna", 232, 230)}{sm("a6", "se ajusta", 448, size=84)}
  {"".join(tj(f"an{k}", n, x, y, cls="an") for k, (x, y, n) in enumerate(A1))}
  <div class="full" id="w1s">{vid("v1s", "video/T1_sil.webm", 0, E[1]["duracion"], 1)}</div></div>
  {sm("a7", "a lo que realmente", 190, size=76)}{bg("a8", "buscas?", 278, 250, "vd")}</div>

<div class="esc" id="s2"><div class="full" id="c2">{vid("v2", "video/T2.mp4", C2, E[2]["duracion"], 2)}</div><div class="vb" id="vb2"></div>
  {ico("tag", "etiqueta", 175 / 30, 82, 3, 600, 300, 440, 542)}<div id="pes" style="transform:scaleX(-1);position:absolute;inset:0">{ico("pin", "pin", 262 / 30, 68, 4, 520, 400, 620, 560)}</div>
  {sm("b0", "precios fuera de tu", 1190, size=78)}{bg("b1", "presupuesto", 1290, 200, "vd")}
  {bg("b2", "ubicaciones", 1190, 190)}{sm("b3", "que no te", 1390, size=74)}{bg("b4", "convencen", 1470, 200, "vd")}</div>

<div class="esc noche" id="s2b"><div id="vac"><div class="fo"><svg viewBox="0 0 100 100"><rect x="8" y="16" width="84" height="68" rx="10"/><circle cx="33" cy="40" r="8"/><path d="M10 74 L38 52 L54 66 L70 46 L90 66 M4 96 L96 4"/></svg></div>
  <u style="top:506px;width:430px"></u><u style="top:570px;width:250px;opacity:.6"></u><u style="top:680px;width:150px;opacity:.5"></u><u style="top:680px;left:222px;width:150px;opacity:.5"></u><u style="top:680px;left:400px;width:150px;opacity:.5"></u><u style="top:760px;width:560px;opacity:.35"></u></div>
  {ico("lup", "lupa", 340 / 30, 52, 5, 220, 760, 640, 640)}
  {sm("b5", "y anuncios con", 190, size=70)}{bg("b6", "poca", 250, 190)}{bg("b7", "información", 462, 190, "vd")}</div>

<div class="esc claro" id="s3"><div class="full" id="c3">{vid("v3", "video/T3.mp4", C3, E[3]["duracion"], 6)}<div class="vt" id="vt3"></div>{bg("d3", "sencilla", 296, 230, "vd", 820)}{vid("v3s", "video/T3_sil.webm", C3, E[3]["duracion"], 7)}</div><div class="vb" id="vb3"></div>
  {sm("d0", "por eso creamos", 230, size=84)}{sm("d2", "una plataforma que hace más", 146, size=62)}
  <div id="plogo"><img id="plg" src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe"><i></i></div>{ico("iso", "iso", 402 / 30, 75, 8, 290, 1030, 500, 571)}
  {sm("d4", "la búsqueda de", 1090, size=72)}<div class="bar" id="bar1" style="top:1200px"><div class="av">{ISO}</div><div class="tx" id="tx1">{"".join(f"<span>{c}</span>" for c in "propiedades en Cusco")}</div><div class="go" id="go1">{LUPA}</div></div><div class="cur" id="cu1" style="left:935px;top:1285px">{CUR}</div>
  <svg id="por1" class="full" viewBox="0 0 1080 1920"><defs><radialGradient id="pg" cx=".6" cy=".2" r="1"><stop offset="0" stop-color="#12482b"/><stop offset=".6" stop-color="#08200f"/><stop offset="1" stop-color="#04100a"/></radialGradient>
    <mask id="pm" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1920"><rect width="1080" height="1920" fill="#fff"/><path id="pa" d="{PUERTA}" fill="#000"/></mask></defs><rect id="pr" width="1080" height="1920" fill="url(#pg)" mask="url(#pm)"/><g id="pi">{ISOP}</g></svg></div>

<div class="esc claro" id="s4"><div class="som" id="so4" style="left:190px;top:1290px;width:700px;height:150px;background:radial-gradient(50% 50% at 50% 50%, rgba(11,60,33,.30), rgba(11,60,33,0))"></div>
  {ico("cas", "casa", 609 / 30, 36, 9, 40, 560, 1000, 833)}{ico("edi", "edificio", 626 / 30, 40, 10, 40, 470, 1000, 1056)}{ico("ter", "terreno", 654 / 30, 41, 11, 40, 560, 1000, 833)}
  {sm("e0", "encuentra", 236, "os", 84)}{bg("e1", "casas", 332, 250, "vo")}{bg("e2", "departamentos", 352, 200, "vo", 1000)}{sm("e3", "y", 236, "os", 84)}{bg("e4", "terrenos", 332, 230, "vo")}
  {sm("e5", "filtrando por", 226, "os", 76)}{bg("e6", "precio", 316, 230, "vo")}{bg("e7", "ubicación", 326, 210, "vo")}{sm("e8", "y las", 226, "os", 76)}{bg("e9", "características", 340, 180, "vo", 1000)}{sm("e10", "que necesitas", 500, "os", 76)}
  {fila(0, "precio", '<div class="sl"><i id="sli"></i><b id="sk0"></b><b id="sk1"></b></div>')}{fila(1, "ubicación", f'<div class="chi">Cusco<div>{CK}</div></div>')}{fila(2, "características", "".join(f'<div class="cr" style="left:{240 + k * 120}px"><i id="cr{k}"></i><svg viewBox="0 0 100 100">{c}</svg></div>' for k, c in enumerate(CARAC)))}
  {ico("mon", "moneda", 696 / 30, 106, 12, 56, 680, 196, 244)}{ico("pmi", "pinmini", 708 / 30, 94, 13, 56, 960, 196, 244)}{ico("cam", "cama", 736 / 30, 66, 14, 70, 1256, 188, 216)}</div>

<div class="esc" id="s4b"><div class="full" id="cm">{vid("map", "video/mapa.mp4", 784 / 30, 6.2, 15)}</div><div class="vt" id="vt4"></div><div class="vb" id="vb4"></div>
  {sm("f0", "además, puedes", 170, size=72)}{bg("f1", "explorar", 254, 230)}{sm("f2", "las opciones directamente en el", 170, size=62)}{bg("f3", "mapa", 236, 330, "vd")}
  {sm("f4", "y conocer mejor dónde", 1330, size=72)}{bg("f5", "se encuentra", 1420, 200, "vd")}</div>

<div class="esc noche" id="s5"><div class="full" id="c5">{vid("v5", "video/T5.mp4", C5, E[5]["duracion"], 16)}<div class="vb" id="vb5"></div></div>
  {sm("g0", "y si necesitas", 1200, size=84)}{bg("g1", "ayuda", 1290, 320, "vd")}
  {ico("bur", "burbuja", 1018 / 30, 158, 17, 300, 850, 480, 480)}
  {sm("g2", "nuestro asistente con", 1318, size=66)}{bg("g3", "inteligencia", 1386, 170)}{bg("g4", "artificial", 1566, 186, "vd")}
  {sm("g5", "te ayuda a encontrar", 1010, size=56, st="left:330px;width:720px;text-align:left;")}{bg("g6", "opciones", 1078, 150, "vd", 700, "left:330px;width:720px;text-align:left;")}
  {sm("g7", "según tus", 1010, size=56, st="left:330px;width:720px;text-align:left;")}{bg("g8", "preferencias", 1090, 150, "vd", 690, "left:330px;width:720px;text-align:left;")}
  {"".join(f'<div class="op" id="op{k}" style="left:{54 + k * 333}px">{tj(f"ot{k}", n, 0, 0, 306)}' + ('<div class="cor" id="cor"><svg viewBox="0 0 100 100"><path d="M50 88 C10 60 8 38 14 26 C22 10 42 12 50 28 C58 12 78 10 86 26 C92 38 90 60 50 88 Z"/></svg></div>' if k == 1 else "") + '</div>' for k, n in enumerate((3, 0, 5)))}</div>

<div class="esc" id="s6"><div class="full" id="c6"><img class="full" src="assets/img/t6_fin.jpg" alt="">{vid("v6", "video/T6.mp4", C6, E[6]["duracion"], 18)}<div class="full" id="riel">{riel}</div><div class="full" id="ap2">{vid("ap2v", "video/ap_cansado.mp4", C6, 38 / 30, 22)}</div><div class="full" id="ap3">{vid("ap3v", "video/ap_casa.mp4", 45.96, 64 / 30, 23)}</div>{ico("lla", "llave", 1380 / 30, 61, 20, 690, 46, 322, 437)}<div class="full" id="w6s">{vid("v6s", "video/T6_sil.webm", C6, E[6]["duracion"], 19)}</div></div><div class="vb" id="vb6"></div>
  {sm("h0", "deja de buscar entre", 1190, size=76)}{bg("h1", "cientos", 1276, 260, "vd")}{sm("h2", "de anuncios", 1536, size=84)}
  <div id="eleg">{tj("elt", 0, 0, 0, 380)}<div class="cor" id="co2">{CK}</div></div>
  {sm("h3", "y encuentra lo que realmente", 1356, size=66)}{bg("h5", "necesitas", 1432, 210, "vd")}
  {sm("h6", "entra a", 1180, size=84)}<div class="bar" id="bar2" style="top:1300px"><div class="av">{ISO}</div><div class="tx" id="tx2" style="font-size:54px;top:35px">{"".join(f"<span>{c}</span>" for c in "habita.pe")}</div><div class="go" id="go2">{FLE}</div></div><div class="cur" id="cu2" style="left:935px;top:1385px">{CUR}</div>
  {sm("h7", "y encuentra tu próxima", 1210, size=74)}{bg("h8", "propiedad", 1296, 230, "vd")}</div>

<div class="esc" id="cie"><img class="full" id="ci" src="assets/img/cierre-habita-oficial.png" alt="Habita.pe Grupo Inmobiliario · Vende rápido · Compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe"></div>
<svg id="por2" class="full" viewBox="0 0 1080 1920" style="opacity:0"><g id="pi2">{ISOP}</g></svg>
<div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" src="{AUDIO}" data-track-index="30"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}; const $ = s => document.querySelector(s);
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  const SM = (id, t, st = .05) => ft("#" + id + " .i", {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .32, ease: "power3.out", stagger: st }}, t);
  const SP = (id, ts) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .3, ease: "power3.out" }}, ts[k]));      // cada palabra con su voz
  const BG = (id, t, st = .022) => ft("#" + id + " .i", {{ opacity: 0, y: 70, scale: .86, filter: "blur(9px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .42, ease: "expo.out", stagger: st }}, t);
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: -34, filter: "blur(8px)", duration: .18, ease: "power2.in" }}, t));
  const ON = (id, a, b) => {{ tl.set("#" + id, {{ opacity: 1 }}, a); if (b) tl.set("#" + id, {{ opacity: 0 }}, b); }};
  const FL = (t, o = .5, d = .3) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const CAM = (s, a, b, d, t, e = "none") => ft(s, a, Object.assign({{ duration: d, ease: e }}, b), t);
  const POP = (s, t, d = .45, e = "back.out(1.5)") => ft(s, {{ opacity: 0, scale: .4 }}, {{ opacity: 1, scale: 1, duration: d, ease: e }}, t);
  const TX = (id, ts) => document.querySelectorAll("#" + id + " span").forEach((e, k) => ft(e, {{ opacity: 0 }}, {{ opacity: 1, duration: .01 }}, ts(k)));

  // ---------- S1 · cuántas has visto en internet
  tl.set("#s1", {{ opacity: 1 }}, 0); tl.set("#s1", {{ opacity: 0 }}, {C2});
  CAM("#c1", {{ scale: 1.16, transformOrigin: "570px 700px" }}, {{ scale: 1.04 }}, 1.1, 0, "expo.out"); CAM("#c1", {{ scale: 1.04 }}, {{ scale: 1.08 }}, 2.6, 1.1);
  SM("a0", 0, 0); BG("a1", .5, .018); OUT("a0 a1", 1.36); SP("a2", [1.5, 1.74, 2.12]); BG("a3", 2.3, .024); OUT("a2 a3", 2.82);
  {json.dumps([[x + 145 - 570, y + 140 - 900] for x, y, _ in A1])}.forEach(([dx, dy], k) => {{ const s = "#an" + k, t = 1.5 + [0, .34, .62, .14, .48, .76][k], r = [-7, 4, -5, 6, -4, 7][k];
    ft(s, {{ opacity: 0, x: -dx, y: -dy, scale: .12, rotation: r * -4 }}, {{ opacity: 1, x: 0, y: 0, scale: 1, rotation: r, duration: .7, ease: "expo.out" }}, t);
    ft(s + " img", {{ scale: 1.2 }}, {{ scale: 1, duration: 1.2, ease: "power2.out" }}, t); tl.to(s, {{ y: k % 2 ? 14 : -14, duration: .8, ease: "sine.inOut" }}, t + .7);
    tl.to(s, {{ y: 1500, rotation: r * 7, duration: .62, ease: "power2.in" }}, 3.12 + [0, .1, .04, .14, .2, .07][k]); }});
  tl.set("#ap1", {{ opacity: 1 }}, 1.4); tl.set("#ap1", {{ opacity: 0 }}, 2.84); tl.set("#w1s", {{ opacity: 0 }}, 1.4); tl.set("#w1s", {{ opacity: 1 }}, 2.84); CAM("#ap1", {{ scale: 1.3, filter: "blur(12px)", transformOrigin: "470px 760px" }}, {{ scale: 1.02, filter: "blur(0px)" }}, .45, 1.4, "expo.out"); CAM("#ap1", {{ scale: 1.02 }}, {{ scale: 1.08 }}, .99, 1.85); FL(1.4, .3, .22); FL(2.84, .3, .22);
  SM("a4", 2.88); BG("a5", 3.02, .028); SP("a6", [3.52, 3.64]); OUT("a4 a5 a6", 3.98);
  tl.to("#vt1", {{ opacity: .9, duration: .2 }}, 4); CAM("#c1", {{ scale: 1.08 }}, {{ scale: 1.3, transformOrigin: "570px 700px" }}, .5, 3.92, "power3.inOut"); CAM("#c1", {{ scale: 1.3 }}, {{ scale: 1.36 }}, 1.35, 4.42);
  SP("a7", [4.04, 4.18, 4.26, 4.48]); BG("a8", 5.0, .03);

  // ---------- S2 · precios, ubicaciones
  ON("s2", {C2}, 10.86); FL({C2}, .45, .28); CAM("#c2", {{ scale: 1.34, filter: "blur(12px)", transformOrigin: "490px 700px" }}, {{ scale: 1.1, filter: "blur(0px)" }}, .55, {C2}, "expo.out"); CAM("#c2", {{ scale: 1.1 }}, {{ scale: 1.17 }}, 2.35, {C2} + .55);
  ft("#vb2", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {C2}); SP("b0", [5.86, 6.56, 7.05, 7.3]); BG("b1", 7.46, .02); OUT("b0 b1", 8.58);
  // la etiqueta sube como un globo hasta quedar fuera de su alcance
  ft("#tag", {{ opacity: 0, y: 560, scale: .5 }}, {{ opacity: 1, y: 40, scale: 1, duration: .85, ease: "power3.out" }}, 5.86); tl.to("#tag", {{ y: -10, duration: .75, ease: "sine.inOut" }}, 6.72); tl.to("#tag", {{ y: -980, scale: .8, duration: .85, ease: "power2.in" }}, 7.5);
  CAM("#c2", {{ scale: 1.17, x: 0 }}, {{ scale: 1.42, x: 120, transformOrigin: "560px 640px" }}, .5, 8.5, "power3.inOut"); CAM("#c2", {{ scale: 1.42 }}, {{ scale: 1.47 }}, 1.9, 9.0);
  tl.set("#pin", {{ opacity: 1 }}, 8.74); BG("b2", 8.74, .02); SP("b3", [9.36, 9.7, 9.82]); BG("b4", 9.98, .02); tl.to("#c2", {{ filter: "blur(9px)", scale: 1.6, duration: .16, ease: "power2.in" }}, 10.72);
  // anuncio vacío bajo la lupa
  ON("s2b", 10.86, {C3} + .02); FL(10.86, .3, .22); SP("b5", [10.88, 10.96, 11.4]); BG("b6", 11.72, .04); BG("b7", 12.08, .016);
  ft("#vac", {{ opacity: 0, y: 420, rotation: 7, scale: .8 }}, {{ opacity: 1, y: 0, rotation: -2, scale: 1, duration: .6, ease: "expo.out" }}, 10.88); tl.to("#vac", {{ rotation: 1.2, duration: 1.6, ease: "sine.inOut" }}, 11.48);
  ft("#lup", {{ opacity: 0, x: 620, y: 260 }}, {{ opacity: 1, x: -110, y: -80, duration: .6, ease: "expo.out" }}, 11.33); tl.to("#lup", {{ x: 190, y: 20, duration: .55, ease: "sine.inOut" }}, 11.95); tl.to("#lup", {{ x: -60, y: 230, duration: .6, ease: "sine.inOut" }}, 12.45);

  // ---------- S3 · la puerta de Habita
  ON("s3", 12.66, {C4} + .3); const d1 = {{ s: .3, o: 1 }}, tr = (s, y0) => "translate(540 " + y0 + ") scale(" + s.toFixed(4) + ") translate(-256 -396)";
  const p1 = () => {{ const v = tr(d1.s, 1010 + Math.max(0, d1.s - 1.75) * 40); $("#pa").setAttribute("transform", v); $("#pi").setAttribute("transform", v); $("#por1").style.opacity = d1.o; }};
  tl.set("#s3 #c3", {{ opacity: 0 }}, 12.6); tl.set("#s3 #c3", {{ opacity: 1 }}, {C3});
  tl.fromTo(d1, {{ s: .3, o: 1 }}, {{ s: 1.75, o: 1, duration: .24, ease: "expo.out", onUpdate: p1, immediateRender: false }}, 12.66); tl.fromTo(d1, {{ s: 1.75, o: 1 }}, {{ s: 40, o: 1, duration: .5, ease: "power3.in", onUpdate: p1, immediateRender: false }}, 12.86); tl.set("#por1", {{ opacity: 0 }}, 13.37);
  CAM("#c3", {{ scale: 1.22, transformOrigin: "570px 600px" }}, {{ scale: 1.02 }}, .9, {C3}, "expo.out"); CAM("#c3", {{ scale: 1.02 }}, {{ scale: 1.07 }}, 2.5, {C3} + .9);
  tl.set("#vb3", {{ opacity: 0 }}, 12.6); tl.to("#vb3", {{ opacity: .8, duration: .3 }}, 13.34); SP("d0", [13.12, 13.24, 13.44]); OUT("d0", 15.1);
  tl.set("#iso", {{ opacity: 1 }}, 13.38); tl.to("#iso", {{ x: -188, y: 53, scale: .272, duration: .42, ease: "power3.inOut" }}, 14.12); ft("#plogo", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .42, ease: "back.out(1.4)" }}, 14.2);
  ft("#plg", {{ opacity: 0, clipPath: "inset(0px 81% 0px 0px)" }}, {{ opacity: 1, clipPath: "inset(0px 0% 0px 0px)", duration: .45, ease: "power3.out" }}, 14.5); tl.to("#iso", {{ opacity: 0, duration: .12 }}, 14.62); ft("#plogo i", {{ x: 0 }}, {{ x: 1040, duration: .7, ease: "power2.inOut" }}, 14.85);
  tl.to("#plogo", {{ scale: 1.03, duration: 1.4, ease: "none" }}, 14.8); tl.to("#plogo", {{ opacity: 0, y: 120, scale: .8, duration: .25, ease: "power2.in" }}, 16.5);
  CAM("#c3", {{ scale: 1.07 }}, {{ scale: 1.14 }}, .5, 16.4, "power3.inOut"); CAM("#c3", {{ scale: 1.14 }}, {{ scale: 1.17 }}, 2.8, 16.9); SP("d2", [15.28, 15.46, 16.1, 16.3, 16.56]); BG("d3", 16.68, .03);
  SP("d4", [17.46, 17.62, 18.06]); ft("#bar1", {{ opacity: 0, scaleX: .16, y: 60 }}, {{ opacity: 1, scaleX: 1, y: 0, duration: .5, ease: "expo.out" }}, 17.5); TX("tx1", k => k < 11 ? 18.05 + k * .055 : k < 14 ? 18.78 + (k - 11) * .06 : 19.0 + (k - 14) * .055);
  ft("#cu1", {{ opacity: 0, x: 130, y: 260 }}, {{ opacity: 1, x: 0, y: 0, duration: .42, ease: "power3.out" }}, 18.98); tl.to("#cu1", {{ scale: .82, duration: .08, yoyo: true, repeat: 1 }}, 19.42); ft("#go1", {{ scale: 1 }}, {{ scale: .82, duration: .08, yoyo: true, repeat: 1 }}, 19.42);

  // ---------- S4 · casas, departamentos, terrenos
  tl.set("#s4", {{ opacity: 1 }}, 19.5); tl.set("#s4", {{ opacity: 0 }}, 26.72); ft("#s4", {{ clipPath: "circle(0px at 939px 1271px)" }}, {{ clipPath: "circle(1640px at 939px 1271px)", duration: .5, ease: "power3.inOut" }}, 19.5);
  SM("e0", 19.78, .1); ft("#so4", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .5, ease: "expo.out" }}, 20.3); tl.set("#cas", {{ opacity: 1 }}, 20.28); BG("e1", 20.36, .04); OUT("e1", 20.8); tl.to("#cas", {{ x: -900, scale: .6, rotation: -6, duration: .4, ease: "power3.in" }}, 20.76); tl.to("#cas", {{ opacity: 0, duration: .05 }}, 21.14);
  tl.set("#edi", {{ opacity: 1 }}, 20.86); BG("e2", 20.9, .014); OUT("e0 e2", 21.74); tl.to("#edi", {{ x: -900, scale: .6, rotation: -6, duration: .4, ease: "power3.in" }}, 21.68); tl.to("#edi", {{ opacity: 0, duration: .05 }}, 22.06);
  tl.set("#ter", {{ opacity: 1 }}, 21.78); SM("e3", 21.8); BG("e4", 21.88, .03); OUT("e3 e4", 22.48); tl.to("#ter, #so4", {{ y: 260, scale: .3, opacity: 0, filter: "blur(6px)", duration: .34, ease: "power3.in" }}, 22.6);
  // filtros
  SP("e5", [22.55, 23.02]); BG("e6", 23.22, .03); OUT("e6", 23.6); BG("e7", 23.65, .02); OUT("e5 e7", 24.1); SP("e8", [24.27, 24.38]); BG("e9", 24.56, .014); SP("e10", [25.22, 25.4]);
  [22.86, 23.02, 23.18].forEach((t, k) => ft("#fi" + k, {{ opacity: 0, y: 260, scale: .9 }}, {{ opacity: 1, y: 0, scale: 1, duration: .55, ease: "expo.out" }}, t));
  [["#mon", 23.2, 0], ["#pmi", 23.6, 1], ["#cam", 24.54, 2]].forEach(([s, t, k]) => {{ POP(s, t); ft("#fi" + k, {{ scale: 1 }}, {{ scale: 1.045, duration: .16, yoyo: true, repeat: 1, ease: "power2.out" }}, t + .04); }});
  const sl = {{ a: 0, b: 640 }}, psl = () => {{ $("#sk0").style.transform = "translateX(" + sl.a.toFixed(1) + "px)"; $("#sk1").style.transform = "translateX(" + sl.b.toFixed(1) + "px)"; $("#sli").style.clipPath = "inset(0px " + (640 - sl.b).toFixed(1) + "px 0px " + sl.a.toFixed(1) + "px)"; }};
  tl.fromTo(sl, {{ a: 0, b: 640 }}, {{ a: 150, b: 430, duration: .8, ease: "power3.inOut", onUpdate: psl, immediateRender: false }}, 23.1);
  ft(".chi", {{ opacity: 0, x: -50 }}, {{ opacity: 1, x: 0, duration: .35, ease: "power3.out" }}, 23.66); ft(".chi .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .3, ease: "power2.out" }}, 23.95);
  [24.8, 25.05, 25.42].forEach((t, k) => {{ ft("#cr" + k, {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .28, ease: "back.out(1.8)" }}, t); tl.to("#cr" + k + " + svg *", {{ stroke: "#ffffff", duration: .15 }}, t); }});

  // ---------- S4b · el mapa
  ON("s4b", 26.14, {C5}); ft("#s4b", {{ clipPath: "circle(0px at 154px 1082px)" }}, {{ clipPath: "circle(1500px at 154px 1082px)", duration: .55, ease: "power3.inOut" }}, 26.14); CAM("#cm", {{ scale: 1.14 }}, {{ scale: 1 }}, 1.2, 26.14, "power3.out");
  SP("f0", [26.18, 26.62]); BG("f1", 27.0, .025); OUT("f0 f1", 27.46); SP("f2", [27.54, 27.72, 28.24, 28.95, 29.14]); BG("f3", 29.28, .045); OUT("f2 f3", 30.0); tl.to("#vt4", {{ opacity: 0, duration: .35 }}, 30.0);
  ft("#vb4", {{ opacity: 0 }}, {{ opacity: 1, duration: .35 }}, 29.62); SP("f4", [29.66, 29.72, 30.18, 30.54]); BG("f5", 30.98, .02); tl.to("#cm", {{ scale: 1.18, filter: "blur(9px)", duration: .18, ease: "power2.in" }}, {C5} - .18);

  // ---------- S5 · el asistente
  ON("s5", {C5}, {C6}); FL({C5}, .3, .22); CAM("#c5", {{ scale: 1.26, filter: "blur(10px)", transformOrigin: "480px 560px" }}, {{ scale: 1.03, filter: "blur(0px)" }}, .5, {C5}, "expo.out"); CAM("#c5", {{ scale: 1.03 }}, {{ scale: 1.08 }}, 1.14, {C5} + .5);
  ft("#vb5", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {C5}); SP("g0", [32.34, 32.46, 32.62]); BG("g1", 33.4, .04); OUT("g0 g1", 33.86); tl.to("#vb5", {{ opacity: 0, duration: .25 }}, 33.86);
  ft("#c5", {{ clipPath: "inset(0px 0px 0px 0px round 0px)", scale: 1.08, y: 0 }}, {{ clipPath: "inset(150px 40px 900px 40px round 64px)", scale: 1, y: -30, duration: .6, ease: "power3.inOut" }}, 33.84);
  tl.set("#bur", {{ opacity: 1 }}, 33.94); SP("g2", [34.12, 34.46, 34.8]); BG("g3", 34.92, .02); BG("g4", 35.46, .025); OUT("g2 g3 g4", 35.94);
  tl.to("#bur", {{ x: -398, y: -10, scale: .62, duration: .5, ease: "power3.inOut" }}, 35.9); SP("g5", [36.0, 36.24, 36.62, 36.7]); BG("g6", 37.0, .025); OUT("g5 g6", 37.72); SP("g7", [37.76, 37.92]); BG("g8", 38.08, .018);
  [0, 1, 2].forEach(k => {{ ft("#op" + k, {{ opacity: 0, y: 340, scale: .7, rotation: [-10, 0, 10][k] }}, {{ opacity: 1, y: 0, scale: 1, rotation: [-2.5, 0, 2.5][k], duration: .55, ease: "expo.out" }}, 36.95 + k * .12); ft("#op" + k + " img", {{ scale: 1.2 }}, {{ scale: 1, duration: 1, ease: "power2.out" }}, 36.95 + k * .12); }});
  tl.to("#op0, #op2", {{ opacity: .42, scale: .9, duration: .35, ease: "power2.out" }}, 38.16); tl.to("#op1", {{ scale: 1.13, y: -16, duration: .4, ease: "back.out(1.8)" }}, 38.16); POP("#cor", 38.24, .4, "back.out(2)"); tl.to("#cor", {{ scale: 1.16, duration: .16, yoyo: true, repeat: 1 }}, 38.72);

  // ---------- S6 · entre cientos de anuncios
  ON("s6", {C6}, {FIN} + .5); FL({C6}, .35, .25); CAM("#c6", {{ scale: 1.22, filter: "blur(10px)", transformOrigin: "510px 560px" }}, {{ scale: 1, filter: "blur(0px)" }}, .5, {C6}, "expo.out"); CAM("#c6", {{ scale: 1 }}, {{ scale: 1.04 }}, 2.2, {C6} + .5);
  tl.set("#ap2", {{ opacity: 1 }}, {C6}); tl.set("#ap2", {{ opacity: 0 }}, 40.36); tl.set("#w6s", {{ opacity: 0 }}, {C6}); tl.set("#w6s", {{ opacity: 1 }}, 40.36); FL(40.36, .3, .22); tl.set("#ap3", {{ opacity: 1 }}, 45.96); tl.set("#w6s", {{ opacity: 0 }}, 45.96); FL(45.96, .3, .24); CAM("#ap3", {{ scale: 1.16, transformOrigin: "540px 700px" }}, {{ scale: 1, }}, .6, 45.96, "expo.out");
  ft("#vb6", {{ opacity: 0 }}, {{ opacity: 1, duration: .3 }}, {C6}); SP("h0", [39.24, 39.48, 39.8, 40.08]); BG("h1", 40.44, .03); SP("h2", [40.98, 41.14]); OUT("h0 h1 h2", 41.78);
  [0, 1, 2, 3].forEach(f => {{ const s = "#ri" + f, d = f % 2 ? -1 : 1; ft(s, {{ x: d > 0 ? 1150 : -2500 }}, {{ x: d > 0 ? -260 : -1060, duration: .8, ease: "power3.out" }}, 40.3 + f * .07); tl.to(s, {{ x: "-=" + d * 330, duration: .85, ease: "none" }}, 41.1 + f * .07); }});
  tl.set("#riel", {{ opacity: 0 }}, 39.3); tl.set("#riel", {{ opacity: 1 }}, 40.28); tl.to("#riel", {{ opacity: 0, scale: 1.5, filter: "blur(14px)", transformOrigin: "540px 700px", duration: .38, ease: "power2.in" }}, 41.82);
  SP("h3", [41.86, 41.94, 42.38, 42.5, 42.68]);
  ft("#eleg", {{ opacity: 0, y: -520, scale: .3, rotation: -24 }}, {{ opacity: 1, y: 0, scale: 1, rotation: -2, duration: .6, ease: "expo.out" }}, 42.3); tl.to("#eleg", {{ rotation: 1.5, duration: 1.2, ease: "sine.inOut" }}, 42.9); BG("h5", 43.24, .022);
  POP("#co2", 43.3, .4, "back.out(2)"); ft("#co2 .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .3, ease: "power2.out" }}, 43.42); OUT("eleg h3 h5", 43.86);
  CAM("#c6", {{ scale: 1.04 }}, {{ scale: 1.12 }}, .5, 43.8, "power3.inOut"); CAM("#c6", {{ scale: 1.12 }}, {{ scale: 1.15 }}, 3.4, 44.3); SP("h6", [44.0, 44.32]); ft("#bar2", {{ opacity: 0, scaleX: .16, y: 60 }}, {{ opacity: 1, scaleX: 1, y: 0, duration: .45, ease: "expo.out" }}, 44.04); TX("tx2", k => 44.44 + k * .055);
  ft("#cu2", {{ opacity: 0, x: 130, y: 260 }}, {{ opacity: 1, x: 0, y: 0, duration: .36, ease: "power3.out" }}, 44.7); tl.to("#cu2", {{ scale: .82, duration: .08, yoyo: true, repeat: 1 }}, 45.08); ft("#go2", {{ scale: 1 }}, {{ scale: .82, duration: .08, yoyo: true, repeat: 1 }}, 45.08); OUT("h6 bar2 cu2", 45.26);
  SP("h7", [45.36, 45.5, 45.92, 46.03]); ft("#lla", {{ opacity: 0, y: -520 }}, {{ opacity: 1, y: 0, duration: .5, ease: "back.out(1.3)" }}, 46.0); BG("h8", 46.6, .025);

  // ---------- cierre: se entra por la puerta del isotipo a la imagen oficial
  const d2 = {{ s: .2 }}, p2 = () => {{ const s = d2.s, y0 = 1190 + Math.max(0, s - 1.5) * 40, X = x => (540 + (x - 256) * s).toFixed(1), Y = y => (y0 + (y - 396) * s).toFixed(1), r = (65 * s).toFixed(1); $("#pi2").setAttribute("transform", tr(s, y0));
    $("#cie").style.clipPath = "path('M" + X(191) + " " + Y(447) + " L" + X(191) + " " + Y(384) + " A" + r + " " + r + " 0 0 1 " + X(321) + " " + Y(384) + " L" + X(321) + " " + Y(447) + " Z')"; }};
  tl.set("#cie, #por2", {{ opacity: 1 }}, 47.2); tl.fromTo(d2, {{ s: .2 }}, {{ s: 1.5, duration: .26, ease: "expo.out", onUpdate: p2, immediateRender: false }}, 47.2); tl.fromTo(d2, {{ s: 1.5 }}, {{ s: 44, duration: .5, ease: "power3.in", onUpdate: p2, immediateRender: false }}, 47.42);
  tl.set("#por2", {{ opacity: 0 }}, 47.93); tl.set("#ci", {{ filter: "blur(26px)" }}, 47.2); tl.fromTo("#ci", {{ filter: "blur(26px)" }}, {{ filter: "blur(0px)", duration: .42, ease: "power2.out", immediateRender: false }}, 47.6); ft("#ci", {{ scale: 1.14 }}, {{ scale: 1, duration: 1.1, ease: "expo.out" }}, 47.5); tl.to("#ci", {{ scale: 1.03, duration: {TOTAL - 48.6:.2f}, ease: "none" }}, 48.6);
  window.__timelines["main"] = tl;
</script></body></html>
"""
(R / "index.html").write_text(html); print("ok", TOTAL)
