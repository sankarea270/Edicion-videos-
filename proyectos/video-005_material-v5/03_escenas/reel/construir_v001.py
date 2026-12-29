"""Vídeo 5 de Habita.pe, v001 (29-12-2026): tomas nuevas T1V5–T8V5 con música, efectos, transiciones dinámicas entre tomas y el estilo ya trabajado. Genera index.html.
Uso (desde 03_escenas/reel): python3 construir_v001.py. Tiempos: 01_transcripcion/palabras_montaje.json. La base (tomas, reencuadres y transiciones) sale de ../../montar_v001.py.
Dirección: Poppins 600/800, frase pequeña + palabra grande sincronizada con la voz; blanco / verde #45d985–#23A74F, azul del logo #2A98D5, noche #06140c. Firma tipográfica nueva: la palabra grande sube y se hace pequeña para dar paso a la siguiente.
Sin cifras, precios ni textos inventados: las tarjetas llevan líneas; las fotos son de habita.pe; la sala 360 es una panorámica libre (ilustrativa)."""
import json, pathlib
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).parent; ISO = (R / "assets/img/iso-habita.svg").read_text(); FU = {w: R / f"assets/fonts/poppins-latin-{w}-normal.woff2" for w in (600, 800)}; TOTAL = 38.2; AUDIO = "assets/audio/mezcla_v001.wav"
TF = TTFont(FU[800]); CM, HM = TF.getBestCmap(), TF["hmtx"]
def cabe(s, px, ancho, tr=-.045): return min(px, int(ancho / (sum(HM[CM.get(ord(c), CM[97])][0] for c in s) / TF["head"].unitsPerEm + tr * len(s))))
def vid(id_, src, ini, dur, tr, cls="full", ms=0): return f'<video id="{id_}" class="clip {cls}" data-start="{round(ini, 4)}" data-duration="{round(dur, 4)}" data-media-start="{ms}" src="assets/video/{src}" muted playsinline data-track-index="{tr}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(id_, s, y=150, x="", size=78, st=""): return f'<div class="t sm {x}" id="{id_}" style="top:{y}px;font-size:{cabe(s, size, 960)}px;{st}" data-layout-allow-overlap>{pal(s)}</div>'
def bg(id_, s, y=232, size=230, x="", an=950, st=""): return f'<div class="t bg {x}" id="{id_}" data-px="{cabe(s, size, an)}" data-y="{y}" style="top:{y}px;font-size:{cabe(s, size, an)}px;{st}" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
def ico(id_, d, ini, n, tr, x, y, w, h, st=""): return f'<div class="ic" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{vid(id_ + "v", f"i3_{d}.webm", ini, n / 30, tr, "")}</div>'
def tj(id_, k, x, y, w=290, cls=""): return f'<div class="tj {cls}" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{round(w * .98)}px"><img src="assets/img/fotos/{k}.jpg" alt=""><b style="width:72%"></b><b class="c" style="width:48%"></b><em></em></div>'
ISOP = '<polygon fill="#2A98D5" points="92,66 191,66 191,204 92,282"/><polygon fill="#2A98D5" points="321,66 420,66 420,282 321,204"/><path fill="#23A74F" d="M92,339 L256,208 L420,339 L420,446 L321,446 L321,384 A65,65 0 0 0 191,384 L191,446 L92,446 Z"/>'
CK = '<svg viewBox="0 0 100 100"><path class="ck" pathLength="100" d="M22 52 L43 73 L80 30"/></svg>'; COR = "M50 88 C10 60 8 38 14 26 C22 10 42 12 50 28 C58 12 78 10 86 26 C92 38 90 60 50 88 Z"
ENV = '<svg viewBox="0 0 100 100"><path d="M14 50 L86 16 L62 86 L46 58 Z M46 58 L86 16"/></svg>'
# teléfono: publicaciones con fotos de habita.pe, sin cifras ni textos
def post(k, n): return f'<div class="po" style="top:{k * 560}px"><div class="pa">{ISO}</div><u style="left:92px;top:30px;width:150px"></u><u style="left:92px;top:54px;width:92px;opacity:.55"></u><img src="assets/img/fotos/{n}.jpg" alt=""><svg class="pc" viewBox="0 0 300 60"><path id="pc{k}" d="M30 52 C4 34 4 18 10 12 C16 4 27 6 30 15 C33 6 44 4 50 12 C56 18 56 34 30 52 Z"/><path d="M88 46 L84 54 L98 50 C112 50 122 41 122 30 C122 19 112 10 99 10 C86 10 76 19 76 30 C76 37 81 43 88 46 Z"/><path d="M146 30 L192 10 L176 52 L168 34 Z M168 34 L192 10"/></svg><u style="left:20px;top:462px;width:300px"></u><u style="left:20px;top:490px;width:210px;opacity:.55"></u></div>'
TEL = "".join(post(k, n) for k, n in enumerate(("terraza", "sansebastian", "dormitorio", "ollanta_casa")))
# tablero del CRM: contactos con avatar 3D; (columna, fila) de cada ficha al ordenarse
FI = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1), (0, 2)]; DES = [(-10, 20, -14), (300, -60, 9), (640, 10, 16), (70, 270, 12), (420, 220, -11), (690, 300, -8)]; COL = ["#23a74f", "#2a98d5", "#f0a92e", "#e2624f", "#14693a", "#7a63d8"]
fx, fy = lambda c: 16 + c * 330, lambda r: 92 + r * 136
def ficha(k): return f'<div class="fc" id="fc{k}" style="left:{fx(FI[k][0])}px;top:{fy(FI[k][1])}px"><div class="ca" style="background:{COL[k]}22"><img src="assets/img/3d/avatar{k}.png" alt=""></div><u style="top:32px;width:{[118, 96, 128, 104, 120, 90][k]}px"></u><u style="top:62px;width:{[78, 92, 70, 88, 66, 80][k]}px;opacity:.5"></u></div>'
TAB = "".join(f'<div class="co" style="left:{c * 330}px"><i style="background:{x}"></i><u style="width:{w}px"></u></div>' for c, (x, w) in enumerate((("#2a98d5", 130), ("#f0a92e", 104), ("#23a74f", 142))))
EST = "".join(f'<i style="left:{(k * 367) % 1060}px;top:{(k * 211) % 900}px;width:{3 + k % 3 * 2}px;height:{3 + k % 3 * 2}px;opacity:{.35 + (k % 4) * .16}"></i>' for k in range(46))

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>Habita.pe — Una nueva forma de vender propiedades (vídeo 5, v001)</title>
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
  .bg {{ font-weight: 800; letter-spacing: -.045em; line-height: 1.04; left: 0; width: 1080px; white-space: nowrap; transform-origin: 50% 0%; }}
  .bg .i {{ text-shadow: 0 8px 34px rgba(2,14,8,.45); }}
  .w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; }}
  .vd .i {{ background: linear-gradient(180deg, #8df5b6 0%, #45d985 45%, #1fae57 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; padding: .06em .05em .2em 0; margin: -.06em -.05em -.2em 0; filter: drop-shadow(0 8px 20px rgba(2,14,8,.42)); }}
  .os {{ color: #0b2415; }} .os.sm, .os .i {{ text-shadow: 0 0 22px rgba(255,255,255,.75); }} .vo {{ color: #14803d; }} .vo .i {{ text-shadow: 0 0 30px rgba(255,255,255,.55); }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 600px; background: linear-gradient(180deg, rgba(3,16,9,.7), rgba(3,16,9,.56) 50%, rgba(3,16,9,.2) 82%, rgba(3,16,9,0)); opacity: 0; }}
  .ic {{ position: absolute; opacity: 0; }} .ic video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }}
  .tj {{ position: absolute; border-radius: 30px; background: #fff; box-shadow: 0 26px 56px rgba(2,14,8,.42); overflow: hidden; opacity: 0; }} .tj img {{ position: absolute; left: 5%; top: 5%; width: 90%; height: 60%; border-radius: 20px; }}
  .tj b {{ position: absolute; left: 7%; top: 72%; height: 5.5%; border-radius: 9px; background: #cfdcd3; }} .tj b.c {{ top: 82%; background: #e3ebe6; }} .tj em {{ position: absolute; right: 7%; bottom: 8%; width: 15%; height: 15%; border-radius: 50%; background: #23a74f url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Cpath d='M30 50 L70 50 M52 32 L70 50 L52 68' fill='none' stroke='white' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/100% no-repeat; }}
  .ck {{ fill: none; stroke: #fff; stroke-width: 15; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  u {{ position: absolute; height: 16px; border-radius: 8px; background: #c9d6ce; text-decoration: none; }}
  #arco path {{ fill: none; stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  #plogo {{ position: absolute; left: 210px; top: 250px; width: 660px; height: 270px; border-radius: 66px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; overflow: hidden; }} #plogo img {{ position: absolute; left: 60px; top: 2px; width: 540px; height: 264px; object-fit: contain; opacity: 0; }}
  #plogo i {{ position: absolute; left: -170px; top: -40px; width: 90px; height: 360px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(69,217,133,0), rgba(69,217,133,.4), rgba(69,217,133,0)); }}
  /* teléfono */
  .p3 {{ position: absolute; inset: 0; perspective: 1700px; perspective-origin: 540px 1100px; }}
  #tel {{ position: absolute; left: 626px; top: 860px; width: 390px; height: 800px; border-radius: 68px; background: linear-gradient(145deg, #56615b, #0c1310 22%, #0c1310 78%, #46514b); box-shadow: 0 60px 110px rgba(2,14,8,.55), 0 14px 30px rgba(2,14,8,.4); opacity: 0; }}
  #pan {{ position: absolute; inset: 13px; border-radius: 56px; background: #fff; overflow: hidden; }} #feed {{ position: absolute; left: 0; top: 66px; width: 364px; height: 2240px; }} #isl {{ position: absolute; left: 127px; top: 16px; width: 110px; height: 32px; border-radius: 16px; background: #0c1310; }} #ptop {{ position: absolute; left: 0; top: 0; width: 100%; height: 66px; background: #fff; }}
  .po {{ position: absolute; left: 0; width: 364px; height: 560px; border-top: 2px solid #eef3f0; }} .po .pa {{ position: absolute; left: 20px; top: 20px; width: 60px; height: 60px; border-radius: 50%; background: #eaf5ee; }} .pa svg {{ position: absolute; left: 14px; top: 11px; width: 32px; height: 38px; }} .po img {{ position: absolute; left: 0; top: 96px; width: 364px; height: 290px; }}
  .pc {{ position: absolute; left: 14px; top: 398px; width: 250px; height: 50px; }} .pc path {{ fill: none; stroke: #24382c; stroke-width: 5; stroke-linejoin: round; stroke-linecap: round; }}
  #bri {{ position: absolute; inset: 0; border-radius: 56px; background: linear-gradient(115deg, rgba(255,255,255,.34), rgba(255,255,255,0) 34%); }}
  .on {{ position: absolute; left: 356px; top: 1300px; width: 190px; height: 190px; border-radius: 50%; border: 9px solid #7ff0ac; opacity: 0; }}
  /* visor 360 */
  #vis path {{ fill: none; stroke: #14693a; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
  #bru {{ position: absolute; left: 445px; top: 1500px; width: 190px; height: 190px; border-radius: 50%; background: #fff; box-shadow: 0 24px 54px rgba(11,36,21,.3); opacity: 0; }} #bru svg {{ position: absolute; inset: 0; width: 190px; height: 190px; overflow: visible; }}
  /* asistente */
  .gl {{ position: absolute; border-radius: 44px; background: #fff; box-shadow: 0 26px 60px rgba(2,14,8,.42); opacity: 0; }}
  #noc {{ background: radial-gradient(70% 40% at 50% 30%, #123a52 0%, rgba(18,58,82,0) 75%), linear-gradient(180deg, #04101f, #071c26 55%, #0a2417); opacity: 0; }} #noc i {{ position: absolute; border-radius: 50%; background: #fff; }}
  .d24 {{ position: absolute; top: 330px; font-weight: 800; font-size: 640px; letter-spacing: -.05em; line-height: 1; width: 520px; text-align: center; opacity: 0; background: linear-gradient(180deg, #8df5b6 0%, #45d985 45%, #1fae57 100%); -webkit-background-clip: text; background-clip: text; color: transparent; }}
  .ast {{ position: absolute; width: 250px; height: 250px; opacity: 0; }} #lun {{ width: 190px; height: 190px; }}
  /* CRM */
  #tab {{ position: absolute; left: 60px; top: 1010px; width: 960px; height: 540px; transform-origin: 50% 100%; opacity: 0; }}
  .co {{ position: absolute; top: 0; width: 300px; height: 520px; border-radius: 40px; background: #f3f7f3; box-shadow: 0 30px 70px rgba(2,14,8,.42); }} .co i {{ position: absolute; left: 26px; top: 32px; width: 30px; height: 30px; border-radius: 50%; }} .co u {{ left: 72px; top: 37px; height: 20px; border-radius: 10px; background: #b3c4ba; }}
  .fc {{ position: absolute; width: 268px; height: 120px; border-radius: 30px; background: #fff; box-shadow: 0 14px 30px rgba(11,36,21,.2); opacity: 0; }} .fc u, #fsel u {{ left: 118px; }} .ca {{ position: absolute; left: 16px; top: 16px; width: 88px; height: 88px; border-radius: 50%; overflow: hidden; }} .ca img {{ position: absolute; left: 6px; top: 10px; width: 78px; height: 78px; object-fit: contain; }}
  #fsel {{ position: absolute; left: 736px; top: 1238px; width: 268px; height: 120px; border-radius: 30px; background: #fff; box-shadow: 0 22px 50px rgba(2,14,8,.45); opacity: 0; overflow: hidden; transform-origin: 0 0; }}
  .okk {{ position: absolute; width: 74px; height: 74px; border-radius: 50%; background: linear-gradient(160deg, #3fce7b, #17803f); box-shadow: 0 12px 26px rgba(2,14,8,.4); opacity: 0; }} .okk svg {{ position: absolute; inset: 15px; width: 44px; height: 44px; }}
  #hil path {{ fill: none; stroke: #45d985; stroke-width: 9; stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  /* mensaje */
  #bar {{ position: absolute; left: 90px; top: 1290px; width: 900px; height: 150px; border-radius: 75px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; }} #bar .av {{ position: absolute; left: 22px; top: 22px; width: 106px; height: 106px; border-radius: 50%; background: #eaf5ee; }} .av svg {{ position: absolute; left: 26px; top: 22px; width: 54px; height: 62px; }}
  #bar .go {{ position: absolute; right: 22px; top: 22px; width: 106px; height: 106px; border-radius: 50%; background: linear-gradient(160deg, #35c56e, #17803f); }} .go svg {{ position: absolute; inset: 24px; width: 58px; height: 58px; }} .go path {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; }}
  #bar u {{ height: 26px; border-radius: 13px; background: #bccbc2; transform-origin: 0 50%; }}
  #s2 {{ z-index: 2; }} #txt {{ z-index: 3; }}      /* el logo va por delante del velo para que el blanco sea limpio */
  #cie, #por2 {{ z-index: 30; }} #flash {{ z-index: 40; background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{vid("base", "base_v001.mp4", 0, 968 / 30, 0)}

<div class="esc" id="s1"><div id="arcg" class="full"><svg id="arco" class="full" viewBox="0 0 1080 1920"><path pathLength="100" d="M252 640 C340 560 420 700 540 640 S740 560 806 660" stroke="#45d985" stroke-width="26" opacity=".32"/><path pathLength="100" d="M252 640 C340 560 420 700 540 640 S740 560 806 660" stroke="#eafff2" stroke-width="7"/><path pathLength="100" d="M252 640 C360 720 430 560 540 610 S720 720 806 660" stroke="#8df5b6" stroke-width="4"/></svg></div>
  {vid("sil1", "sil_0066.webm", 66 / 30, 34 / 30, 1)}
  {ico("casa", "casa", 1.12, 36, 2, 200, 1180, 680, 567)}{ico("ch0", "chispa", 2.8, 26, 3, 92, 480, 320, 320)}{ico("ch1", "chispa", 2.88, 24, 4, 646, 500, 320, 320)}</div>

<div class="esc" id="s2">{tj("k0", "sansebastian", 34, 1190, 310)}{tj("k1", "dormitorio", 736, 1190, 310)}
  <div id="plogo"><img id="plg" src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe"><i></i></div>{ico("iso", "iso", 4.0, 75, 5, 340, 232, 400, 457)}</div>

<div class="esc" id="s3"><div class="on" id="on0"></div><div class="on" id="on1"></div><div class="on" id="on2"></div>
  <div class="p3"><div id="tel"><div id="pan"><div id="feed">{TEL}</div><div id="ptop"></div><div id="isl"></div><div id="bri"></div></div></div></div>
  {ico("meg", "megafono", 9.92, 50, 6, 20, 1120, 520, 470)}{ico("co0", "corazon", 9.5, 45, 7, 560, 800, 190, 190)}{ico("co1", "corazon", 10.25, 40, 8, 860, 740, 160, 160)}{ico("co2", "corazon", 10.7, 27, 9, 690, 700, 140, 140)}</div>

<div class="esc" id="s4"><svg id="vis" class="full" viewBox="0 0 1080 1920" style="opacity:0"><path d="M70 760 L70 700 Q70 660 110 660 L170 660"/><path d="M1010 760 L1010 700 Q1010 660 970 660 L910 660"/><path d="M70 1300 L70 1360 Q70 1400 110 1400 L170 1400"/><path d="M1010 1300 L1010 1360 Q1010 1400 970 1400 L910 1400"/></svg>
  <div id="bru"><svg viewBox="0 0 190 190"><circle cx="95" cy="95" r="70" fill="none" stroke="#d3e4da" stroke-width="7"/><g id="cono"><path d="M95 95 L62 28 A75 75 0 0 1 128 28 Z" fill="#45d985"/></g><circle cx="95" cy="95" r="15" fill="#14693a"/><path d="M-34 68 L-62 95 L-34 122 M224 68 L252 95 L224 122" fill="none" stroke="#14693a" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>

<div class="esc" id="s5"><div id="s5m" class="full"><div class="full" id="noc">{EST}</div><img class="ast" id="sol" src="assets/img/3d/sol.png" alt=""><img class="ast" id="lun" src="assets/img/3d/luna.png" alt="">
  <div class="d24" id="n2" style="left:-20px" data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion>2</div><div class="d24" id="n4" style="left:556px" data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion>4</div>{vid("sil5", "sil_0514.webm", 514 / 30, 70 / 30, 10)}
  {ico("bur", "burbuja", 15.5, 70, 11, -45, 350, 500, 500)}
  <div class="gl" id="m0" style="left:120px;top:1230px;width:560px;height:128px"><u style="left:46px;top:38px;width:380px;height:20px"></u><u style="left:46px;top:74px;width:270px;height:20px;opacity:.55"></u></div>
  <div class="gl" id="m1" style="left:420px;top:1390px;width:540px;height:128px;background:linear-gradient(160deg,#35c56e,#17803f)"><u style="left:46px;top:38px;width:420px;height:20px;background:#fff"></u><u style="left:46px;top:74px;width:300px;height:20px;background:#fff;opacity:.6"></u></div></div></div>

<div class="esc" id="s6"><div class="p3"><div id="tab">{TAB}<svg id="hil" style="position:absolute;left:0;top:0;width:960px;height:520px" viewBox="0 0 960 520"><path id="z0" pathLength="100" d="M150 150 C230 40 380 60 460 420"/><path id="z1" pathLength="100" d="M490 420 C560 520 720 470 800 290"/></svg>{"".join(ficha(k) for k in range(6))}</div></div>
  <div id="fsel"><div class="ca" style="background:#23a74f22"><img src="assets/img/3d/avatar0.png" alt=""></div><u style="top:32px;width:118px"></u><u style="top:62px;width:78px;opacity:.5"></u></div><div class="okk" id="ok6" style="left:958px;top:1206px">{CK}</div></div>

<div class="esc" id="s7">{ico("bar7", "barrio", 26.35, 58, 12, -60, 640, 1200, 844)}{vid("sil7", "sil_0780.webm", 780 / 30, 66 / 30, 13)}
  {ico("tec", "burbuja", 24.8, 24, 14, -70, 690, 470, 470)}<div id="org" class="full" style="opacity:0">{"".join(f'<div class="fc" id="og{k}" style="left:{744}px;top:{760 + k * 134}px"><div class="ca" style="background:{COL[a]}22"><img src="assets/img/3d/avatar{a}.png" alt=""></div><u style="top:32px;width:{w}px"></u><u style="top:62px;width:{w - 34}px;opacity:.5"></u></div>' for k, (a, w) in enumerate(((1, 122), (4, 104), (2, 116))))}</div></div>

<div class="esc" id="s8"><div id="bar"><div class="av">{ISO}</div><u id="bu0" style="left:164px;top:42px;width:430px"></u><u id="bu1" style="left:164px;top:84px;width:290px;opacity:.55"></u><div class="go" id="go">{ENV}</div></div>
  {ico("avi", "avion", 29.98, 45, 15, 640, 1080, 460, 400)}{ico("cal", "calendario", 30.3, 60, 16, 250, 1060, 580, 600)}</div>

<div class="vt" id="vt"></div>
<div class="full" id="txt">
  {sm("a0", "¿y si pudieras")}{bg("a1", "vender", 234, 250, "vd")}{sm("a2", "tu")}{bg("a3", "propiedad", 234, 210)}{sm("a4", "con ayuda de la")}{bg("a5", "inteligencia", 240, 170)}{bg("a6", "artificial?", 250, 210, "vd")}
  {sm("b0", "en", 132, size=84)}{sm("b1", "estamos")}{bg("b2", "transformando", 236, 170, "vd", 990)}{sm("b3", "la forma de")}{bg("b4", "vender", 226, 230)}{sm("b5", "tu inmueble", 468, size=84)}{sm("b6", "en", 128, size=84)}{bg("b7", "Cusco", 176, 260, "vd")}
  {sm("c0", "utilizamos")}{bg("c1", "marketing", 234, 200)}{bg("c2", "digital", 240, 240, "vd")}{sm("c3", "para")}{bg("c4", "promocionar", 236, 170, "", 980)}{sm("c5", "tu")}{bg("c6", "propiedad", 234, 205, "vd")}
  {sm("d0", "recorridos")}{bg("d1", "virtuales", 234, 220)}{bg("d2", "360°", 138, 350, "vd")}{sm("d3", "para que los", 176, "os")}{bg("d4", "compradores", 262, 170, "vo", 980)}{sm("d5", "lo vean", 176, "os", 84)}{bg("d6", "mejor", 256, 300, "vo")}
  {sm("e0", "y un")}{bg("e1", "asistente", 232, 215, "vd")}{sm("e2", "con")}{bg("e3", "inteligencia", 236, 165)}{bg("e4", "artificial", 244, 200, "vd")}{sm("e5", "disponible las", 160, size=88)}{bg("e6", "horas", 1290, 290)}
  {sm("f0", "además, nuestro")}{bg("f1", "sistema", 234, 230)}{bg("f2", "CRM", 150, 380, "vd")}{sm("f3", "permite")}{bg("f4", "organizar", 234, 215)}{sm("f5", "los")}{bg("f6", "contactos", 234, 210, "vd")}{sm("f7", "y dar")}{bg("f8", "seguimiento", 236, 175, "vd", 980)}{sm("f9", "a cada")}{bg("f10", "oportunidad", 236, 170)}{bg("f11", "comercial", 246, 210, "vd")}
  {sm("g0", "más", size=88)}{bg("g1", "tecnología", 236, 185)}{sm("g2", "más", size=88)}{bg("g3", "organización", 240, 160, "", 930)}{sm("g4", "y una nueva forma de", size=72)}{bg("g5", "vender", 230, 235)}{bg("g6", "propiedades", 240, 175, "vd", 980)}
  {sm("h0", "ya", size=88)}{bg("h1", "sabes", 226, 250)}{bg("h2", "escríbenos", 160, 185, "vd", 980)}{sm("h3", "ahora mismo", 372, size=88)}{sm("h4", "y agendamos una", size=76)}{bg("h5", "reunión", 234, 235, "vd")}
</div>

<div class="esc" id="cie"><img class="full" id="ci" src="assets/img/cierre-habita-oficial.png" alt="Habita.pe Grupo Inmobiliario · Vende rápido · Compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe"></div>
<svg id="por2" class="full" viewBox="0 0 1080 1920" style="opacity:0"><g id="pi2">{ISOP}</g></svg>
<div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" src="{AUDIO}" data-track-index="30"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}; const $ = s => document.querySelector(s);
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  const SP = (id, ts) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .26, ease: "power3.out" }}, ts[k] - .03));      // cada palabra con su voz
  const BG = (id, t, st = .02) => ft("#" + id + " .i", {{ opacity: 0, y: 70, scale: .86, filter: "blur(9px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .4, ease: "expo.out", stagger: st }}, t - .04);
  const BGX = (id, t, d, st = .018) => ft("#" + id + " .i", {{ opacity: 0, x: 420 * d, skewX: -18 * d, filter: "blur(12px)" }}, {{ opacity: 1, x: 0, skewX: 0, filter: "blur(0px)", duration: .45, ease: "expo.out", stagger: {{ each: st, from: d > 0 ? "start" : "end" }} }}, t - .06);
  const BGR = (id, t, st = .03) => ft("#" + id + " .i", {{ opacity: 0, rotationX: -95, y: 34, transformPerspective: 700, transformOrigin: "50% 100%" }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .46, ease: "back.out(1.5)", stagger: st }}, t - .05);
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: "-=34", filter: "blur(8px)", duration: .15, ease: "power2.in" }}, t));
  const LADO = (ids, t, d) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, x: 760 * d, filter: "blur(16px)", duration: .2, ease: "power3.in" }}, t));
  const UP = (id, t, top = 146, px = 84) => {{ const e = $("#" + id), s = px / +e.dataset.px; tl.to(e, {{ scale: s, y: top - e.dataset.y, duration: .3, ease: "power3.inOut" }}, t); }};      // la palabra grande sube y deja sitio a la siguiente
  const ON = (id, a, b) => {{ tl.set("#" + id, {{ opacity: 1 }}, a); if (b) tl.set("#" + id, {{ opacity: 0 }}, b); }};
  const FL = (t, o = .5, d = .3) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const POP = (s, t, d = .45, e = "back.out(1.5)") => ft(s, {{ opacity: 0, scale: .4 }}, {{ opacity: 1, scale: 1, duration: d, ease: e }}, t);
  const VT = (t, o, d = .25) => tl.to("#vt", {{ opacity: o, duration: d, ease: "sine.inOut" }}, t);

  // ---------- S1 · vender con inteligencia artificial
  tl.set("#vt", {{ opacity: .85 }}, 0); ON("s1", 0, 3.6); SP("a0", [.06, .23, .36]); BG("a1", .75, .03); OUT("a0 a1", 1.03); SP("a2", [1.14]); BG("a3", 1.29); OUT("a2 a3", 1.66);
  tl.set("#casa", {{ opacity: 1 }}, 1.12); ft("#casa", {{ y: 160, scale: .7 }}, {{ y: 0, scale: 1, duration: .5, ease: "back.out(1.4)" }}, 1.12); tl.to("#casa", {{ y: 700, scale: .7, duration: .36, ease: "power3.in" }}, 1.96); tl.to("#casa", {{ opacity: 0, duration: .04 }}, 2.28);
  SP("a4", [1.76, 1.89, 2.17, 2.25]); BG("a5", 2.35, .022); OUT("a4", 2.72); UP("a5", 2.72); BG("a6", 2.88, .022);
  tl.set("#ch0, #ch1", {{ opacity: 1 }}, 2.8); ft("#arco path", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .3, ease: "power2.inOut", stagger: .04 }}, 2.88); ft("#arcg", {{ opacity: 1 }}, {{ opacity: .5, duration: .05, repeat: 1, yoyo: true }}, 3.1);
  LADO("a5 a6 ch0 ch1", 3.33, -1); tl.to("#arcg", {{ opacity: 0, duration: .08 }}, 3.23);

  // ---------- S2 · Habita.pe transforma la forma de vender en Cusco
  ON("s2", 3.9, 8.1); tl.set("#vt", {{ opacity: .5 }}, 3.6); SP("b0", [4.06]); FL(4.05, .35, .25);
  tl.set("#iso", {{ opacity: 1 }}, 4.0); ft("#iso", {{ y: -190, scale: .9 }}, {{ y: 0, scale: 1, duration: .28, ease: "back.out(1.3)" }}, 4.02); tl.to("#iso", {{ x: -188, y: -92, scale: .34, duration: .32, ease: "power3.inOut" }}, 4.32); ft("#plogo", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: 1, duration: .36, ease: "back.out(1.4)" }}, 4.36);
  ft("#plg", {{ opacity: 0, clipPath: "inset(0px 81% 0px 0px)" }}, {{ opacity: 1, clipPath: "inset(0px 0% 0px 0px)", duration: .36, ease: "power3.out" }}, 4.58); tl.to("#iso", {{ opacity: 0, duration: .1 }}, 4.68); ft("#plogo i", {{ x: 0 }}, {{ x: 1040, duration: .5, ease: "power2.inOut" }}, 4.72); tl.to("#plogo", {{ scale: .55, y: -80, opacity: 0, filter: "blur(8px)", duration: .2, ease: "power2.in" }}, 5.1); OUT("b0", 5.08);
  VT(5.1, .9); SP("b1", [5.21]); BGR("b2", 5.49); OUT("b1 b2", 6.02); SP("b3", [6.15, 6.23, 6.39]); BG("b4", 6.47, .03); SP("b5", [6.83, 6.97]);
  ft("#k0", {{ opacity: 0, x: -360, y: 260, rotation: -26 }}, {{ opacity: 1, x: 0, y: 0, rotation: -6, duration: .6, ease: "expo.out" }}, 6.45); ft("#k1", {{ opacity: 0, x: 360, y: 260, rotation: 26 }}, {{ opacity: 1, x: 0, y: 0, rotation: 6, duration: .6, ease: "expo.out" }}, 6.6); ft("#k0 img, #k1 img", {{ scale: 1.25 }}, {{ scale: 1, duration: 1, ease: "power2.out" }}, 6.45);
  tl.to("#k0", {{ x: -420, rotation: -20, duration: .28, ease: "power3.in" }}, 7.2); tl.to("#k1", {{ x: 420, rotation: 20, duration: .28, ease: "power3.in" }}, 7.24);
  OUT("b3 b4 b5", 7.18); SP("b6", [7.34]); BG("b7", 7.49, .035); tl.to("#b6, #b7", {{ scale: 1.9, y: "-=120", opacity: 0, filter: "blur(14px)", duration: .24, ease: "power2.in" }}, 8.0);

  // ---------- S3 · marketing digital
  ON("s3", 8.2, 11.9); SP("c0", [8.28]); BG("c1", 8.85); OUT("c0", 9.26); UP("c1", 9.26); BG("c2", 9.41, .03); OUT("c1 c2", 9.8);
  ft("#tel", {{ opacity: 0, y: 1100, rotationY: 62, rotationX: 24, rotationZ: 14 }}, {{ opacity: 1, y: 0, rotationY: -17, rotationX: 5, rotationZ: 3, duration: .85, ease: "expo.out" }}, 8.72); tl.to("#tel", {{ rotationY: 9, rotationZ: -2, y: -16, duration: 1.74, ease: "sine.inOut" }}, 9.57);
  ft("#feed", {{ y: 0 }}, {{ y: -560, duration: .5, ease: "power3.inOut" }}, 9.24); tl.to("#feed", {{ y: -1120, duration: .5, ease: "power3.inOut" }}, 10.3); tl.to("#feed", {{ y: -1500, duration: .5, ease: "power3.inOut" }}, 10.95);
  tl.set("#pc1", {{ fill: "#e2485a", stroke: "#e2485a" }}, 9.76); tl.set("#pc2", {{ fill: "#e2485a", stroke: "#e2485a" }}, 10.82);
  [["#co0", 9.5, -60, 1.35], ["#co1", 10.25, 40, 1.2], ["#co2", 10.7, -30, .85]].forEach(([s, t, x, d]) => {{ tl.set(s, {{ opacity: 1 }}, t); ft(s, {{ y: 180, x: 0 }}, {{ y: -110, x: x, duration: d, ease: "power1.out" }}, t); tl.to(s, {{ opacity: 0, duration: .2 }}, t + d - .2); }});
  SP("c3", [9.97]); BG("c4", 10.18, .016); OUT("c3 c4", 10.62); SP("c5", [10.78]); BG("c6", 10.89, .024);
  tl.set("#meg", {{ opacity: 1 }}, 9.92); ft("#meg", {{ x: -420, rotation: -24 }}, {{ x: 0, rotation: 0, duration: .5, ease: "back.out(1.3)" }}, 9.92); [10.3, 10.62, 10.94].forEach((t, k) => ft("#on" + k, {{ opacity: .9, scale: .25 }}, {{ opacity: 0, scale: 2.6, duration: .7, ease: "power2.out" }}, t));
  tl.to("#tel, #meg, #co2, #c5, #c6", {{ y: "-=1990", duration: 17 / 30, ease: "power2.inOut" }}, 340 / 30);      // se van pegados al deslizamiento de la base

  // ---------- S4 · recorridos 360
  ON("s4", 11.7, 15.5); SP("d0", [11.74]); BG("d1", 12.13); OUT("d0 d1", 12.52); BGR("d2", 12.69, .05); ft("#d2", {{ scale: 1 }}, {{ scale: 1.06, duration: .7, ease: "none" }}, 12.75); tl.to("#d2", {{ scale: 1.7, opacity: 0, filter: "blur(12px)", duration: .18, ease: "power2.in" }}, 13.36);
  VT(13.4, 0, .3); SP("d3", [13.6, 13.74, 13.82]); BG("d4", 13.97, .018); OUT("d3 d4", 14.38); SP("d5", [14.49, 14.61]); BG("d6", 14.79, .035);
  ft("#vis", {{ opacity: 0, scale: 1.18, transformOrigin: "540px 1030px" }}, {{ opacity: .85, scale: 1, duration: .5, ease: "expo.out" }}, 13.9); tl.to("#vis", {{ scale: .9, duration: .35, ease: "back.out(1.6)" }}, 14.56); POP("#bru", 14.0, .45); ft("#cono", {{ rotation: -120, svgOrigin: "95 95" }}, {{ rotation: 40, duration: 1.2, ease: "power1.inOut" }}, 14.0);
  LADO("vis bru", 15.0, -1); LADO("d5 d6", 15.08, -1);

  // ---------- S5 · asistente, 24 horas
  ON("s5", 15.4, 19.5); VT(15.3, .85); SP("e0", [15.45, 15.57]); BG("e1", 15.69, .024); OUT("e0 e1", 16.12); SP("e2", [16.21]); BG("e3", 16.35, .02); OUT("e2", 16.68); UP("e3", 16.68); BG("e4", 16.83, .024); OUT("e3 e4", 17.34);
  tl.set("#bur", {{ opacity: 1 }}, 15.5); ft("#bur", {{ y: 90, scale: .6 }}, {{ y: 0, scale: 1, duration: .45, ease: "back.out(1.5)" }}, 15.5); tl.to("#bur", {{ y: -18, duration: .7, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 16.0); tl.to("#bur", {{ opacity: 0, scale: .5, duration: .2, ease: "power2.in" }}, 17.3);
  [["#m0", 16.2, -1], ["#m1", 16.6, 1]].forEach(([s, t, d]) => {{ ft(s, {{ opacity: 0, y: 90, x: 60 * d, scale: .7 }}, {{ opacity: 1, y: 0, x: 0, scale: 1, duration: .45, ease: "back.out(1.4)" }}, t); ft(s + " u", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: .3, ease: "power2.out", stagger: .1 }}, t + .16); tl.to(s, {{ opacity: 0, y: 70, duration: .22, ease: "power2.in" }}, 17.28 + (d > 0 ? .06 : 0)); }});
  VT(17.5, .1, .4); tl.to("#noc", {{ opacity: .9, duration: .5, ease: "sine.inOut" }}, 17.5); SP("e5", [17.51, 17.97]);
  const ar = {{ a: 0 }}, par = () => {{ [["#sol", 0], ["#lun", -78]].forEach(([s, d]) => {{ const g = (ar.a + d) * Math.PI / 180, h = d ? 95 : 125; $(s).style.transform = "translate(" + (540 - 740 * Math.cos(g) - h).toFixed(1) + "px," + (1150 - 1000 * Math.sin(g) - h).toFixed(1) + "px)"; }}); }};
  tl.set("#sol, #lun", {{ opacity: 1 }}, 17.42); tl.fromTo(ar, {{ a: 24 }}, {{ a: 200, duration: 1.05, ease: "power2.inOut", onUpdate: par, immediateRender: false }}, 17.42);
  ft("#n2", {{ opacity: 0, x: 330, scale: .6 }}, {{ opacity: 1, x: 0, scale: 1, duration: .5, ease: "expo.out" }}, 18.08); ft("#n4", {{ opacity: 0, x: -330, scale: .6 }}, {{ opacity: 1, x: 0, scale: 1, duration: .5, ease: "expo.out" }}, 18.14);
  BG("e6", 18.63, .03); tl.to("#e5", {{ opacity: 0, duration: .12 }}, 19.0); tl.set("#e6", {{ opacity: 0 }}, 19.44);
  const cq = {{ f: 566.5 }}, pcq = () => {{ const x = Math.min(1, Math.max(0, (cq.f - 566.5) / 17)), n = 2.6, k = x < .5 ? .5 * Math.pow(2 * x, n) : 1 - .5 * Math.pow(2 - 2 * x, n), g = (k * 360).toFixed(3), m = k <= 0 ? "none" : "conic-gradient(from 0deg at 540px 380px, transparent " + g + "deg, #000 " + (k * 360 + .15).toFixed(3) + "deg)"; [$("#s5m"), $("#e6"), $("#e5")].forEach((e, j) => {{ const y = j ? 380 - (j == 1 ? 1290 : 160) : 380, x0 = j == 2 ? 500 : 540, v = k <= 0 ? "none" : m.replace("540px 380px", x0 + "px " + y + "px"); e.style.webkitMaskImage = v; e.style.maskImage = v; }}); }};
  tl.fromTo(cq, {{ f: 566 }}, {{ f: 584, duration: 18 / 30, ease: "none", onUpdate: pcq, immediateRender: false }}, 566 / 30);

  // ---------- S6 · CRM
  ON("s6", 19.3, 24.6); VT(19.1, .76, .2); SP("f0", [19.22, 19.47]); BG("f1", 19.77, .02); OUT("f0 f1", 20.08); BG("f2", 20.19, .05); OUT("f2", 20.84);
  ft("#tab", {{ opacity: 0, y: 900, rotationX: 58 }}, {{ opacity: 1, y: 0, rotationX: 20, duration: .75, ease: "expo.out" }}, 20.0); tl.to("#tab", {{ rotationX: 0, duration: .8, ease: "power2.inOut" }}, 21.2);
  const DES = {json.dumps([[d[0] - fx(c), d[1] - fy(r), d[2]] for d, (c, r) in zip(DES, FI)])}; DES.forEach(([x, y, r], k) => {{ const s = "#fc" + k; ft(s, {{ opacity: 0, x: x * 1.5, y: y + 320, rotation: r * 3, scale: .5 }}, {{ opacity: 1, x: x, y: y, rotation: r, scale: 1, duration: .5, ease: "back.out(1.3)" }}, 20.3 + k * .06); tl.to(s, {{ x: 0, y: 0, rotation: 0, duration: .5, ease: "expo.inOut" }}, 21.16 + k * .07); }});
  SP("f3", [20.99]); BG("f4", 21.31, .02); OUT("f3 f4", 21.6); SP("f5", [21.71]); BG("f6", 21.81, .02); [0, 1, 2, 3, 4, 5].forEach(k => tl.to("#fc" + k, {{ scale: 1.06, duration: .11, yoyo: true, repeat: 1, ease: "power2.out" }}, 21.86 + k * .04)); OUT("f5 f6", 22.12);
  SP("f7", [22.19, 22.37]); BG("f8", 22.55, .018); OUT("f7 f8", 22.98);
  tl.to("#fc0", {{ scale: 1.1, boxShadow: "0 0 0 7px #45d985, 0 26px 50px rgba(11,36,21,.38)", zIndex: 5, duration: .2 }}, 22.3); ft("#z0", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .45, ease: "power2.inOut" }}, 22.5); tl.to("#fc0", {{ x: 330, duration: .45, ease: "power2.inOut" }}, 22.5); tl.to("#fc0", {{ y: -70, duration: .2, ease: "power2.out" }}, 22.5); tl.to("#fc0", {{ y: {fy(2) - fy(0)}, duration: .27, ease: "power2.in" }}, 22.7); tl.to("#z0", {{ opacity: 0, duration: .25 }}, 23.05);
  SP("f9", [23.07, 23.15]); BG("f10", 23.43, .018); ft("#z1", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .45, ease: "power2.inOut" }}, 23.36); tl.to("#fc0", {{ x: 660, duration: .45, ease: "power2.inOut" }}, 23.36); tl.to("#fc0", {{ y: {fy(1) - fy(0)}, duration: .45, ease: "back.out(1.6)" }}, 23.4); tl.to("#z1", {{ opacity: 0, duration: .25 }}, 23.86);
  OUT("f9", 23.8); UP("f10", 23.8); BG("f11", 23.97, .022); POP("#ok6", 23.86, .3, "back.out(2)"); ft("#ok6 .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .2, ease: "power2.out" }}, 23.94);
  tl.set("#fsel", {{ opacity: 1 }}, 24.03); tl.set("#fc0", {{ opacity: 0 }}, 24.03); tl.to("#ok6", {{ opacity: 0, scale: .4, duration: .12 }}, 24.05); ft("#fsel", {{ x: 0, y: 0, scaleX: 1, scaleY: 1, borderRadius: "30px 30px 30px 30px / 30px 30px 30px 30px" }}, {{ x: -417, y: -189, scaleX: 1.6493, scaleY: 2.6833, borderRadius: "29.7px 29.7px 29.7px 29.7px / 18.3px 18.3px 18.3px 18.3px", duration: .24, ease: "power2.inOut" }}, 24.03); tl.to("#fsel .ca, #fsel u", {{ opacity: 0, duration: .12 }}, 24.05); tl.to("#fsel", {{ opacity: 0, duration: .1 }}, 24.27);
  tl.to("#tab", {{ y: 900, opacity: 0, duration: .27, ease: "power2.in" }}, 24.05); tl.to("#f10, #f11", {{ opacity: 0, scale: "+=.3", filter: "blur(12px)", duration: .2, ease: "power2.in" }}, 24.4); VT(24.3, 0, .2);

  // ---------- S7 · más tecnología, más organización
  ON("s7", 24.6, 28.25); VT(24.66, .78, .2); SP("g0", [24.72]); BGX("g1", 24.85, -1); LADO("g0 g1", 25.32, -1); SP("g2", [25.53]); BGX("g3", 25.71, 1, .014); OUT("g2 g3", 26.2);
  tl.set("#tec", {{ opacity: 1 }}, 24.8); ft("#tec", {{ x: 260, y: 60, scale: .3 }}, {{ x: 0, y: 0, scale: 1, duration: .45, ease: "back.out(1.5)" }}, 24.8); tl.to("#tec", {{ x: -380, opacity: 0, duration: .25, ease: "power3.in" }}, 25.34);
  tl.set("#org", {{ opacity: 1 }}, 25.5); [0, 1, 2].forEach(k => {{ ft("#og" + k, {{ opacity: 0, x: 380, rotation: [14, -12, 16][k] }}, {{ opacity: 1, x: 0, rotation: 0, duration: .45, ease: "back.out(1.3)" }}, 25.62 + k * .09); tl.to("#og" + k, {{ x: 420, opacity: 0, duration: .24, ease: "power3.in" }}, 26.2 + k * .04); }});
  SP("g4", [26.35, 26.45, 26.65, 26.95, 27.17]); BG("g5", 27.29, .028); OUT("g4", 27.48); UP("g5", 27.48); BG("g6", 27.63, .02);
  tl.set("#bar7", {{ opacity: 1 }}, 26.35); tl.to("#bar7", {{ scale: 1.05, transformOrigin: "50% 100%", duration: 1.6, ease: "none" }}, 26.35); tl.to("#bar7", {{ y: 1250, duration: .28, ease: "power3.in" }}, 27.94); tl.to("#g5, #g6", {{ y: "-=520", opacity: 0, filter: "blur(10px)", duration: .2, ease: "power3.in" }}, 28.16);

  // ---------- S8 · escríbenos
  ON("s8", 28.5, 32.3); SP("h0", [28.66]); BG("h1", 28.8, .035); OUT("h0 h1", 29.06); BG("h2", 29.16, .024); SP("h3", [29.8, 30.02]); OUT("h2 h3", 30.18);
  ft("#bar", {{ opacity: 0, scaleX: .2, y: 80 }}, {{ opacity: 1, scaleX: 1, y: 0, duration: .45, ease: "expo.out" }}, 29.1); ft("#bu0", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .32, ease: "steps(9)" }}, 29.36); ft("#bu1", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .22, ease: "steps(6)" }}, 29.68); tl.to("#go", {{ scale: .8, duration: .08, yoyo: true, repeat: 1 }}, 29.92);
  tl.set("#avi", {{ opacity: 1 }}, 29.98); ft("#avi", {{ x: 60, y: 120, scale: .35 }}, {{ x: -60, y: -120, scale: 1, duration: .3, ease: "power2.out" }}, 29.98); tl.to("#avi", {{ x: 520, y: -820, scale: .55, duration: .45, ease: "power2.in" }}, 30.24); tl.to("#avi", {{ opacity: 0, duration: .05 }}, 30.68); tl.to("#bar", {{ opacity: 0, y: 90, scale: .9, duration: .2, ease: "power2.in" }}, 30.14);
  SP("h4", [30.26, 30.42, 31.0]); BG("h5", 31.14, .026); tl.set("#cal", {{ opacity: 1 }}, 30.32); ft("#cal", {{ y: 380, scale: .6 }}, {{ y: 0, scale: 1, duration: .55, ease: "back.out(1.3)" }}, 30.32); OUT("h4 h5", 31.88); tl.to("#cal", {{ opacity: 0, scale: .5, duration: .2, ease: "power2.in" }}, 31.56); VT(31.82, 0, .25);

  // ---------- cierre: se entra por la puerta del isotipo a la imagen oficial
  const tr = (s, y0) => "translate(540 " + y0 + ") scale(" + s.toFixed(4) + ") translate(-256 -396)";
  const pz = {{ s: .2 }}, p2 = () => {{ const s = pz.s, y0 = 1190 + Math.max(0, s - 1.5) * 40, X = x => (540 + (x - 256) * s).toFixed(1), Y = y => (y0 + (y - 396) * s).toFixed(1), r = (65 * s).toFixed(1); $("#pi2").setAttribute("transform", tr(s, y0));
    $("#cie").style.clipPath = "path('M" + X(191) + " " + Y(447) + " L" + X(191) + " " + Y(384) + " A" + r + " " + r + " 0 0 1 " + X(321) + " " + Y(384) + " L" + X(321) + " " + Y(447) + " Z')"; }};
  tl.set("#cie, #por2", {{ opacity: 1 }}, 31.6); tl.fromTo(pz, {{ s: .2 }}, {{ s: 1.5, duration: .24, ease: "expo.out", onUpdate: p2, immediateRender: false }}, 31.6); tl.fromTo(pz, {{ s: 1.5 }}, {{ s: 44, duration: .42, ease: "power3.in", onUpdate: p2, immediateRender: false }}, 31.8);
  tl.set("#por2", {{ opacity: 0 }}, 32.22); tl.set("#ci", {{ filter: "blur(26px)" }}, 31.6); tl.fromTo("#ci", {{ filter: "blur(26px)" }}, {{ filter: "blur(0px)", duration: .4, ease: "power2.out", immediateRender: false }}, 31.9); ft("#ci", {{ scale: 1.14 }}, {{ scale: 1, duration: 1.1, ease: "expo.out" }}, 31.85); tl.to("#ci", {{ scale: 1.03, duration: {TOTAL - 32.95:.2f}, ease: "none" }}, 32.95);
  window.__timelines["main"] = tl;
</script></body></html>
"""
(R / "index.html").write_text(html); print("ok", TOTAL)
