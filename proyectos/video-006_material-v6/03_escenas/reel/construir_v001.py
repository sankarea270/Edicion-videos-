"""Vídeo 6 de Habita.pe, v001 (30-12-2026): tomas T1V6–T8V6 con el estilo Habita, sin iconos ni efectos básicos. Genera index.html.
Uso (desde 03_escenas/reel): python3 construir_v001.py. Tiempos: 01_transcripcion/palabras_montaje.json. La base (tomas, reencuadres, barrido de luz, acelerón y subida al cielo) sale de ../../montar_v001.py.
Hilo: una casa real de habita.pe viaja de la venta tradicional (recorte de periódico) a la plataforma: el papel se rasga, la foto cobra color, se enciende al atardecer, entra en la web del móvil, se levanta de la pantalla, se vuelve anuncio y su portón abre la siguiente toma.
Dirección: Poppins 600/800, frase pequeña + palabra grande con la voz; blanco / verde #45d985–#23A74F, azul del logo #2A98D5, noche #06140c. Nada de iconos: fotos reales, papel, la web real y clips de manos (stock libre, ilustrativo).
Sin cifras, precios ni datos inventados."""
import json, pathlib
from fontTools.ttLib import TTFont
R = pathlib.Path(__file__).parent; ISO = (R / "assets/img/iso-habita.svg").read_text(); FU = {w: R / f"assets/fonts/poppins-latin-{w}-normal.woff2" for w in (600, 800)}; TOTAL = 1346 / 30; AUDIO = "assets/audio/mezcla_v001.wav"
TF = TTFont(FU[800]); CM, HM = TF.getBestCmap(), TF["hmtx"]
def cabe(s, px, ancho, tr=-.045): return min(px, int(ancho / (sum(HM[CM.get(ord(c), CM[97])][0] for c in s) / TF["head"].unitsPerEm + tr * len(s))))
def vid(id_, src, ini, dur, tr, cls="full", ms=0): return f'<video id="{id_}" class="clip {cls}" data-start="{round(ini, 4)}" data-duration="{round(dur, 4)}" data-media-start="{ms}" src="assets/video/{src}" muted playsinline data-track-index="{tr}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(id_, s, y=150, x="", size=78, st=""): return f'<div class="t sm {x}" id="{id_}" style="top:{y}px;font-size:{cabe(s, size, 960)}px;{st}" data-layout-allow-overlap>{pal(s)}</div>'
def bg(id_, s, y=232, size=230, x="", an=950, st=""): return f'<div class="t bg {x}" id="{id_}" data-px="{cabe(s, size, an)}" data-y="{y}" style="top:{y}px;font-size:{cabe(s, size, an)}px;{st}" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
def foto(id_, img, x, y, w, h, cls="", st="", ex=""): return f'<div class="fo {cls}" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}"><img src="assets/img/{img}" alt="">{ex}</div>'
SEL = f'<b class="sel">{ISO}</b>'
VIS = '<svg id="vis" viewBox="0 0 440 530" preserveAspectRatio="none"><path d="M4 84 V34 Q4 4 34 4 H84"/><path d="M356 4 H406 Q436 4 436 34 V84"/><path d="M436 446 V496 Q436 526 406 526 H356"/><path d="M84 526 H34 Q4 526 4 496 V446"/></svg>'
FLE = '<svg id="cur" viewBox="0 0 60 80"><path d="M6 4 L6 62 L20 49 L30 74 L41 69 L31 45 L50 44 Z" fill="#0b2415" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></svg>'
AC = (("casas", "casas.jpg"), ("terrenos", "terrenos.jpg"), ("departamentos", "departamentos.jpg"))
PIN = "".join(f'<div class="pin" id="pi{k}" style="left:{x}px;top:{y}px"><span><img src="assets/img/{i}" alt=""></span></div>' for k, (x, y, i) in enumerate(((590, 400, "casas.jpg"), (320, 430, "terrenos.jpg"), (836, 440, "departamentos.jpg"))))

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>Habita.pe — La nueva forma de comprar y vender (vídeo 6, v001)</title>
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
  .os.sm {{ color: #0b2415; text-shadow: 0 0 22px rgba(255,255,255,.85); }}
  .vo .i {{ background: linear-gradient(180deg, #2fc36b 0%, #1a9a4a 50%, #0f6a33 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; padding: .06em .05em .2em 0; margin: -.06em -.05em -.2em 0; filter: drop-shadow(0 10px 22px rgba(2,14,8,.3)); }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 640px; background: linear-gradient(180deg, rgba(4,46,29,.9), rgba(4,46,29,.72) 46%, rgba(4,46,29,.26) 80%, rgba(4,46,29,0)); opacity: 0; }}
  .p3 {{ position: absolute; inset: 0; perspective: 2000px; perspective-origin: 540px 1000px; }}
  .fo {{ position: absolute; border-radius: 40px; border: 9px solid #fff; background: #fff; overflow: hidden; box-shadow: 0 34px 80px rgba(2,14,8,.5), 0 8px 22px rgba(2,14,8,.28); opacity: 0; }} .fo img, .fo video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; }}
  .sel {{ position: absolute; left: 0; bottom: 0; width: 92px; height: 92px; border-radius: 0 34px 0 0; background: #fff; }} .sel svg {{ position: absolute; left: 20px; top: 16px; width: 50px; height: 60px; }}
  /* 1 · periódico */
  #per {{ position: absolute; left: 130px; top: 1040px; width: 820px; height: 1085px; transform-origin: 50% 49.09%; box-shadow: 0 40px 90px rgba(2,14,8,.55), 0 6px 18px rgba(2,14,8,.35); opacity: 0; }} #per img {{ position: absolute; inset: 0; width: 100%; height: 100%; }} #per svg {{ position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; mix-blend-mode: multiply; }}
  #ras {{ position: absolute; inset: 0; opacity: 0; z-index: 20; }} .mi {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; filter: drop-shadow(0 0 26px rgba(2,14,8,.55)); }}
  /* 2 · la ficha: impresa → digital → atardecer */
  #fic {{ position: absolute; left: 130px; top: 1190px; width: 820px; height: 532px; transform-style: preserve-3d; opacity: 0; }} .ca {{ position: absolute; inset: 0; border-radius: 40px; border: 9px solid #fff; background: #fff; overflow: hidden; backface-visibility: hidden; box-shadow: 0 34px 80px rgba(2,14,8,.5); }} .ca img {{ position: absolute; left: 0; top: 0; width: 802px; height: 514px; }} #cb {{ transform: rotateY(180deg); }}
  #ca {{ border-color: #e9e2ce; border-radius: 6px; }}
  .luz {{ position: absolute; width: 8px; margin-left: -4px; border-radius: 4px; background: #fff; box-shadow: 0 0 26px 8px rgba(141,245,182,.85), 0 0 90px 30px rgba(69,217,133,.45); }}
  #plogo, #plog2 {{ position: absolute; left: 210px; top: 215px; width: 660px; height: 250px; border-radius: 60px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.4); opacity: 0; overflow: hidden; }} #plogo img, #plog2 img {{ position: absolute; left: 60px; top: -7px; width: 540px; height: 264px; object-fit: contain; }}
  /* 3 · visor y abanico */
  #vis {{ position: absolute; left: 280px; top: 1090px; width: 520px; height: 632px; opacity: 0; overflow: visible; }} #vis path {{ fill: none; stroke: #fff; stroke-width: 8; stroke-linecap: round; filter: drop-shadow(0 2px 8px rgba(2,14,8,.5)); }}
  #gr {{ position: absolute; left: -209px; top: 0; width: 1498px; height: 1920px; opacity: 0; }}
  /* 4 · móvil con la web real */
  #tel {{ position: absolute; left: 286px; top: 640px; width: 508px; height: 1028px; border-radius: 82px; background: linear-gradient(145deg, #59645e, #0c1310 20%, #0c1310 80%, #48534d); box-shadow: 0 70px 130px rgba(2,14,8,.6), 0 16px 36px rgba(2,14,8,.4); transform-style: preserve-3d; transform-origin: 254px 601.6px; opacity: 0; }}
  #pan {{ position: absolute; left: 14px; top: 14px; width: 480px; height: 1000px; border-radius: 68px; background: #fff; overflow: hidden; }} #web {{ position: absolute; left: 0; top: 0; width: 480px; height: 1936.4px; }} #bri {{ position: absolute; inset: 0; background: linear-gradient(118deg, rgba(255,255,255,.3), rgba(255,255,255,0) 32%); }}
  #pop {{ position: absolute; left: 14px; top: 294px; width: 480px; height: 615.4px; transform-origin: 50% 100%; opacity: 0; border-radius: 0; overflow: hidden; }} #pop img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  #hal {{ position: absolute; left: -60px; top: 520px; width: 1200px; height: 1200px; background: radial-gradient(closest-side, rgba(141,245,182,.55), rgba(69,217,133,.18) 55%, rgba(69,217,133,0)); opacity: 0; }}
  #gw {{ position: absolute; overflow: hidden; background: #fff; opacity: 0; box-shadow: 0 34px 80px rgba(2,14,8,.5); }} #gw img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-position: 71% 50%; transform-origin: 62% 62%; }}
  #gw::after {{ content: ""; position: absolute; left: 0; top: 0; width: 100%; height: 34%; background: linear-gradient(180deg, rgba(4,46,29,.85), rgba(4,46,29,.55) 50%, rgba(4,46,29,0)); }}
  #por {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1960px; opacity: 0; }} #por img {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }} #por i {{ position: absolute; left: 0; top: 1912px; width: 1080px; height: 48px; background: linear-gradient(180deg, #2b110a, #120705 40%, #000); box-shadow: 0 40px 70px rgba(2,14,8,.6); }} #d9 .i {{ text-shadow: 0 6px 0 rgba(40,12,4,.35), 0 18px 46px rgba(20,6,2,.55); }}
  /* 5 · acordeón, filtro y valle */
  .ac {{ position: absolute; top: 1240px; height: 440px; border-radius: 40px; border: 9px solid #fff; background: #fff; overflow: hidden; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; }} .ac img {{ position: absolute; left: 50%; top: 0; width: 700px; height: 422px; margin-left: -350px; }}
  #sli {{ position: absolute; left: 60px; top: 1640px; width: 960px; height: 104px; border-radius: 52px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.45); opacity: 0; }} #sli i {{ position: absolute; left: 60px; top: 46px; width: 840px; height: 12px; border-radius: 6px; background: #dfe9e3; }} #slf {{ position: absolute; left: 60px; top: 46px; width: 840px; height: 12px; border-radius: 6px; background: linear-gradient(90deg, #1fae57, #45d985); transform-origin: 0 50%; }} #slk {{ position: absolute; left: 60px; top: 21px; width: 62px; height: 62px; margin-left: -31px; border-radius: 50%; background: #fff; border: 9px solid #23a74f; box-shadow: 0 10px 24px rgba(2,14,8,.3); }}
  #val {{ position: absolute; left: 50px; top: 1190px; width: 980px; height: 566px; transform-style: preserve-3d; opacity: 0; }} #vaf {{ position: absolute; inset: 0; border-radius: 44px; border: 9px solid #fff; background: #fff; overflow: hidden; box-shadow: 0 40px 90px rgba(2,14,8,.55); }} #vaf img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .pin {{ position: absolute; width: 0; height: 0; opacity: 0; transform-origin: 0 0; }} .pin span {{ position: absolute; left: -84px; top: -206px; width: 168px; height: 168px; border-radius: 50% 50% 50% 0; transform: rotate(-45deg); background: #23a74f; border: 8px solid #fff; overflow: hidden; box-shadow: -8px 12px 26px rgba(2,14,8,.45); }} .pin img {{ position: absolute; left: -42px; top: -42px; width: 236px; height: 236px; transform: rotate(45deg); }}
  /* 6 · inteligencia artificial */
  #red {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background-image: radial-gradient(circle, rgba(190,255,214,.95) 0 3.4px, rgba(190,255,214,0) 4.6px); background-size: 45px 45px; opacity: 0; }}
  #bar {{ position: absolute; left: 80px; top: 1190px; width: 920px; height: 140px; border-radius: 70px; box-shadow: 0 30px 70px rgba(2,14,8,.5); overflow: hidden; opacity: 0; background: #1fae57; }} #bar .gi {{ position: absolute; left: 50%; top: 50%; width: 1100px; height: 1100px; margin: -550px 0 0 -550px; background: conic-gradient(#45d985, #2a98d5, #8df5b6, #23a74f, #2a98d5, #45d985); }} #bar .in {{ position: absolute; inset: 7px; border-radius: 66px; background: #fff; }}
  #bar .q {{ position: absolute; left: 56px; top: 0; height: 140px; line-height: 142px; font-weight: 600; font-size: 58px; letter-spacing: -.02em; color: #0b2415; white-space: nowrap; }} #bar .q span {{ opacity: 0; }} #bar .q i {{ display: inline-block; width: 6px; height: 64px; margin-left: 6px; border-radius: 3px; background: #23a74f; vertical-align: -10px; }}
  .an {{ box-shadow: 0 0 0 0 #45d985; }}
  /* 7 · herramientas, asesoría, acompañamiento, firma */
  #nav {{ position: absolute; left: 40px; top: 750px; width: 1000px; height: 744px; border-radius: 44px; background: #eef4f0; overflow: hidden; box-shadow: 0 50px 110px rgba(2,14,8,.6); opacity: 0; }} #nav > img {{ position: absolute; left: 0; top: 98px; width: 1000px; height: 646px; }} #nav > i {{ position: absolute; top: 38px; width: 22px; height: 22px; border-radius: 50%; background: #c4d3ca; }} #dir {{ position: absolute; left: 150px; top: 20px; width: 700px; height: 58px; border-radius: 29px; background: #fff; text-align: center; line-height: 59px; font-weight: 600; font-size: 32px; letter-spacing: -.01em; color: #14693a; }}
  #cur {{ position: absolute; left: 0; top: 0; width: 66px; height: 88px; opacity: 0; filter: drop-shadow(0 6px 10px rgba(2,14,8,.4)); }}
  .cl {{ position: absolute; left: 50px; top: 750px; width: 980px; height: 762px; border-radius: 48px; border: 9px solid #fff; background: #fff; overflow: hidden; box-shadow: 0 50px 110px rgba(2,14,8,.6); opacity: 0; }} .cl video {{ position: absolute; left: 0; top: 0; width: 100%; height: 100%; }}
  #hil path {{ fill: none; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  /* 8 · escríbenos */
  #msg {{ position: absolute; left: 90px; top: 1225px; width: 900px; height: 210px; border-radius: 105px 105px 26px 105px; background: linear-gradient(160deg, #35c56e, #17803f); box-shadow: 0 36px 80px rgba(2,14,8,.5); transform-origin: 100% 100%; opacity: 0; text-align: center; line-height: 208px; font-weight: 800; font-size: 128px; letter-spacing: -.04em; color: #fff; white-space: nowrap; }} #msg span {{ opacity: 0; }} #msg i {{ display: inline-block; width: 9px; height: 118px; margin-left: 8px; border-radius: 5px; background: #fff; vertical-align: -16px; }}
  #txt {{ z-index: 3; }} #tfi {{ z-index: 25; opacity: 1; }} #cie {{ z-index: 30; }} #flash {{ z-index: 40; background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL:.4f}" data-width="1080" data-height="1920">
{vid("base", "base_v001.mp4", 0, 1180 / 30, 0)}
<div class="vt" id="vt"></div>

<div class="esc" id="s1"><div class="p3"><div id="per"><img src="assets/img/diario.jpg" alt=""><svg viewBox="0 0 1860 2460"><path id="rot" pathLength="100" d="M1330 560 C1060 470 640 480 480 640 C330 800 330 1560 450 1760 C590 1930 1230 1920 1400 1780 C1530 1620 1540 860 1420 660 C1360 570 1200 520 1010 512" fill="none" stroke="#1fae57" stroke-width="40" stroke-linecap="round" stroke-dasharray="100" stroke-dashoffset="100"/></svg></div></div></div>
<div id="ras"><img class="mi" id="ra" src="assets/img/rasga_i.png" alt=""><img class="mi" id="rb" src="assets/img/rasga_d.png" alt=""></div>

<div class="esc" id="s2"><div class="p3"><div id="fic"><div class="ca" id="ca"><img src="assets/img/casa_trama.jpg" alt=""></div><div class="ca" id="cb"><img src="assets/img/casa_dia.jpg" alt=""><img id="cn" src="assets/img/casa_noche.jpg" alt=""></div></div></div>
  <div class="luz" id="lz" style="left:0;top:1160px;height:592px;opacity:0"></div><div id="plogo"><img src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe"></div></div>

<div class="esc" id="s3">{"".join(foto(f"ab{k}", "casa_ficha.jpg", 340, 1150, 400, 512) for k in (0, 4, 1, 3, 2))}{VIS}<img id="gr" src="assets/img/casa_ficha.jpg" alt=""></div>

<div class="esc" id="s4"><div id="hal"></div><div class="p3"><div id="tel"><div id="pan"><img id="web" src="assets/img/web_movil.jpg" alt="Web de Habita.pe en el móvil"><div id="bri"></div></div><div id="pop"><img src="assets/img/casa_ficha.jpg" alt=""></div></div></div>
  {foto("f0", "casa_ficha.jpg", 60, 690, 420, 747, "", "", SEL)}{foto("f1", "casa_noche.jpg", 520, 690, 500, 426, "", "", SEL)}{foto("f2", "casa_dia.jpg", 520, 1156, 500, 281, "", "", SEL)}
  <div id="gw" style="left:520px;top:1156px;width:500px;height:281px;border-radius:40px"><img src="assets/img/casa_dia.jpg" alt=""></div></div>

<div class="esc" id="s5">{"".join(f'<div class="ac" id="ac{k}" style="left:{60 + k * 325.33:.1f}px;width:309.3px"><img src="assets/img/{i}" alt="{n}"></div>' for k, (n, i) in enumerate(AC))}
  <div id="sli"><i></i><div id="slf"></div><div id="slk"></div></div><div class="p3"><div id="val"><div id="vaf"><img src="assets/img/valle.jpg" alt=""></div>{PIN}</div></div></div>

<div class="esc" id="s6"><div id="red"></div>{bg("g2", "artificial", 392, 214, "vd", 990)}{vid("sil6", "sil_0733.webm", 733 / 30, 26 / 30, 1)}
  {foto("r0", "casas.jpg", 80, 1366, 293, 300, "an")}{foto("r1", "terraza.jpg", 393, 1366, 293, 300, "an")}{foto("r2", "departamentos.jpg", 707, 1366, 293, 300, "an")}</div>

<div class="esc" id="s7"><div class="p3"><div id="nav"><i style="left:40px"></i><i style="left:74px"></i><i style="left:108px"></i><div id="dir">habita.pe</div><img src="assets/img/web_escritorio.jpg" alt="Web de Habita.pe"></div>
  <div class="cl" id="c7a">{vid("v7a", "asesoria.mp4", 29.3, 2.1, 2, "")}</div><div class="cl" id="c7b">{vid("v7b", "acuerdo.mp4", 30.35, 1.6, 3, "", .3)}</div></div>{FLE}
  {foto("j0", "casa_dia.jpg", 60, 690, 560, 364)}<div class="cl" id="c7c" style="left:250px;top:990px;width:770px;height:786px">{vid("v7c", "firma.mp4", 32.2, 1.45, 4, "")}</div>
  <svg id="hil" class="full" style="top:30px" viewBox="0 0 1080 1920"><path pathLength="100" d="M150 960 C90 1230 120 1560 330 1590 C520 1610 470 1420 560 1440 C640 1460 520 1610 610 1600 C690 1590 680 1470 740 1480 C800 1492 720 1600 800 1590 C870 1580 900 1530 960 1500" stroke="#fff" stroke-width="22" opacity=".9"/><path pathLength="100" d="M150 960 C90 1230 120 1560 330 1590 C520 1610 470 1420 560 1440 C640 1460 520 1610 610 1600 C690 1590 680 1470 740 1480 C800 1492 720 1600 800 1590 C870 1580 900 1530 960 1500" stroke="#1fae57" stroke-width="12"/></svg></div>
<div id="bar"><div class="gi"></div><div class="in"></div><div class="q" id="q0">{"".join(f"<span>{'&nbsp;' if c == ' ' else c}</span>" for c in "casa en Cusco")}<i id="ct"></i></div></div>

<div class="esc" id="s8">{bg("h9", "Cusco", 300, 340, "vo", 1000)}{vid("sil8", "sil_1072.webm", 1072 / 30, 33 / 30, 5)}{foto("k0", "casas.jpg", 60, 1260, 380, 300)}{foto("k1", "terrenos.jpg", 640, 1260, 380, 300)}
  <div id="plog2"><img src="assets/img/Logo-Habita-Pe-Peru.png" alt="Habita.pe"></div><div id="msg">{"".join(f"<span>{c}</span>" for c in "Escríbenos")}<i id="cm"></i></div></div>

<div class="full" id="txt">
  {sm("a0", "¿todavía buscas")}{bg("a1", "propiedades", 238, 180)}{sm("a2", "o intentas")}{bg("a3", "vender", 230, 240)}{sm("a4", "la tuya", 478, size=84)}{sm("a5", "de manera")}{bg("a6", "tradicional?", 238, 190, "vd", 980)}
  {sm("b0", "el mercado")}{bg("b1", "inmobiliario", 240, 170)}{sm("b2", "está", size=84)}{bg("b3", "cambiando", 236, 200, "vd", 980)}{sm("b4", "y en", 118, size=80)}{sm("b5", "queremos que")}{bg("b6", "seas parte", 236, 210)}
  <div class="full" id="tx2">{sm("b7", "de esa")}{bg("b8", "transformación", 240, 160, "vd", 990)}</div>
  {sm("c0", "si quieres")}{bg("c1", "vender", 230, 240)}{sm("c2", "te ayudamos a")}{bg("c3", "mostrar", 232, 225, "vd")}{sm("c4", "tu propiedad", 470, size=88)}{sm("c5", "a")}{bg("c6", "compradores", 238, 175, "", 980)}{bg("c7", "potenciales", 244, 190, "vd", 980)}
  {sm("d0", "con una", 170)}{bg("d1", "plataforma", 258, 190)}{sm("d2", "diseñada", 470, size=88)}{sm("d3", "para darle mayor", 170)}{bg("d4", "visibilidad", 258, 220, "vd", 980)}{sm("d5", "a tu propiedad", 486, size=88)}{sm("d6", "y una estrategia de", 170)}{bg("d7", "promoción", 258, 205, "vd", 980)}{sm("d8", "para facilitar su", 170)}
  {sm("e0", "y si quieres")}{bg("e1", "comprar", 232, 225, "vd")}{sm("e2", "encuentra", size=84)}{bg("e3", "casas", 226, 270)}{bg("e4", "terrenos", 234, 225)}{bg("e5", "departamentos", 244, 150, "", 990)}{sm("e6", "según tu")}{bg("e7", "presupuesto", 240, 180, "", 970)}{sm("e8", "y", size=84)}{bg("e9", "ubicación", 234, 205, "vd", 970)}
  {sm("g0", "con", 112, size=84)}{bg("g1", "inteligencia", 196, 176, "", 960)}{sm("g3", "que te ayuda a")}{bg("g4", "buscar", 230, 240)}{bg("g5", "opciones", 240, 220, "vd")}{sm("g6", "según lo que estás")}{bg("g7", "buscando", 236, 205, "vd", 960)}
  {sm("i0", "todo esto con", 170)}{bg("i1", "herramientas", 262, 165, "", 980)}{bg("i2", "digitales", 272, 235, "vd")}{bg("i3", "asesoría", 216, 225)}{bg("i4", "legal", 262, 290, "vd")}{sm("i5", "y", 150, size=84)}{bg("i6", "acompañamiento", 250, 140, "", 1000)}{bg("i7", "total", 262, 290, "vd")}{sm("i8", "desde la", 150)}{bg("i9", "promoción", 238, 205, "", 980)}{sm("i10", "hasta la", 150)}{bg("i11", "firma", 220, 300, "vd")}
  {sm("h0", "descubre una")}{bg("h1", "nueva forma", 238, 180, "vd", 990)}{sm("h2", "de", size=84)}{bg("h3", "comprar", 232, 225)}{bg("h4", "y vender", 240, 225, "vd")}{bg("h5", "propiedades", 200, 180, "", 980)}{sm("h6", "en", 178, "os", 92)}{sm("h7", "con", 118, size=80)}
</div>
<div class="esc" id="tfi">{vid("vfi", "firma_0987.webm", 987 / 30, 21 / 30, 6)}</div>
<div class="esc" id="spo" style="z-index:10"><div id="por"><img src="assets/img/porton.jpg" alt=""><i></i>{bg("d9", "venta", 700, 430, "", 1000)}</div></div>
<div class="luz" id="lb" style="left:0;top:-40px;height:2000px;z-index:9;opacity:0"></div>

<div class="esc" id="cie"><img class="full" id="ci" src="assets/img/cierre-habita-oficial.png" alt="Habita.pe Grupo Inmobiliario · Vende rápido · Compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe"></div>
<div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL:.4f}" src="{AUDIO}" data-track-index="30"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}; const $ = s => document.querySelector(s);
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  const SP = (id, ts) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .26, ease: "power3.out" }}, ts[k] - .03));      // cada palabra con su voz
  const BG = (id, t, st = .018) => ft("#" + id + " .i", {{ opacity: 0, y: 84, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .42, ease: "expo.out", stagger: st }}, t - .05);
  const BGT = (id, t, k = 46) => {{ const L = [...document.querySelectorAll("#" + id + " .i")], c = (L.length - 1) / 2; L.forEach((e, j) => ft(e, {{ opacity: 0, x: (j - c) * k, filter: "blur(14px)" }}, {{ opacity: 1, x: 0, filter: "blur(0px)", duration: .55, ease: "expo.out" }}, t - .06)); }};      // se junta desde los lados
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: "-=34", filter: "blur(8px)", duration: .15, ease: "power2.in" }}, t));
  const UP = (id, t, top = 146, px = 84) => {{ const e = $("#" + id), s = px / +e.dataset.px; tl.to(e, {{ scale: s, y: top - e.dataset.y, duration: .3, ease: "power3.inOut" }}, t); }};      // la palabra grande sube y deja sitio a la siguiente
  const ON = (id, a, b) => {{ tl.set("#" + id, {{ opacity: 1 }}, a); if (b) tl.set("#" + id, {{ opacity: 0 }}, b); }};
  const FL = (t, o = .5, d = .3) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const VT = (t, o, d = .25) => tl.to("#vt", {{ opacity: o, duration: d, ease: "sine.inOut" }}, t);
  const io = (k, n) => k < .5 ? .5 * Math.pow(2 * k, n) : 1 - .5 * Math.pow(2 - 2 * k, n);

  // ---------- 1 · la manera tradicional: el anuncio en el periódico
  tl.set("#vt", {{ opacity: .85 }}, 0); ON("s1", 0, 3.97); SP("a0", [.2, .73]); BG("a1", 1.08); OUT("a0 a1", 1.5); SP("a2", [1.6, 1.72]); BG("a3", 2.06, .026); SP("a4", [2.4, 2.48]); OUT("a2 a3", 2.66); OUT("a4", 2.96); SP("a5", [2.76, 2.86]); BG("a6", 3.18); OUT("a5 a6", 3.72);
  ft("#per", {{ opacity: 0, y: 1000, rotation: 16, rotationX: 40 }}, {{ opacity: 1, y: 0, rotation: -5, rotationX: 14, duration: .6, ease: "expo.out" }}, .56); tl.set("#rot", {{ opacity: 0 }}, 0); tl.set("#rot", {{ opacity: 1 }}, 1.1); ft("#rot", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .5, ease: "power2.inOut" }}, 1.08);
  tl.to("#per", {{ rotation: 3, rotationX: 8, y: 26, scale: 1.05, duration: .5, ease: "power3.inOut" }}, 2.0); tl.to("#per", {{ rotation: 1.5, scale: 1.08, duration: .88, ease: "sine.inOut" }}, 2.52); tl.to("#rot", {{ opacity: 0, duration: .25 }}, 3.2);
  tl.to("#per", {{ rotation: 0, rotationX: 0, y: -612.6, scale: 2.48, duration: .52, ease: "power3.in" }}, 3.43);

  // ---------- 2 · el papel se rasga y la casa cambia
  ON("ras", 118.5 / 30, 4.5); tl.to("#ra", {{ x: -930, y: 120, rotation: -11, duration: .46, ease: "power2.in" }}, 3.99); tl.to("#rb", {{ x: 950, y: -60, rotation: 9, duration: .46, ease: "power2.in" }}, 4.01);
  ON("s2", 4.2, 268 / 30); SP("b0", [4.14, 4.22]); BG("b1", 4.58); OUT("b0 b1", 4.88); SP("b2", [4.97]); BG("b3", 5.22); OUT("b2 b3", 5.6);
  ft("#fic", {{ opacity: 0, y: 760, rotationX: -40, rotationY: 0, rotation: -7 }}, {{ opacity: 1, y: 0, rotationX: 0, rotation: -3, duration: .6, ease: "expo.out" }}, 4.45); tl.to("#fic", {{ rotationY: -180, rotation: 0, duration: .62, ease: "power3.inOut" }}, 5.08); tl.to("#fic", {{ y: -14, duration: 1.1, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 5.75);
  SP("b4", [5.73, 5.83]); ft("#plogo", {{ opacity: 0, clipPath: "inset(0px 100% 0px 0px round 60px)" }}, {{ opacity: 1, clipPath: "inset(0px 0% 0px 0px round 60px)", duration: .45, ease: "expo.out" }}, 5.9); OUT("b4", 6.5); tl.to("#plogo", {{ opacity: 0, y: -70, scale: .92, duration: .2, ease: "power2.in" }}, 6.46); tl.set("#plogo", {{ y: 1450, scale: .46 }}, 6.7); tl.to("#plogo", {{ opacity: 1, y: 1382, duration: .42, ease: "expo.out" }}, 6.72);      // no cruza su cara: se va arriba y vuelve como sello de la foto
  SP("b5", [6.66, 7.03]); BG("b6", 7.12, .024); OUT("b5 b6", 7.49); SP("b7", [7.62, 7.68]); BG("b8", 7.83, .016);
  tl.set("#cn", {{ clipPath: "inset(0px 100% 0px 0px)" }}, 0); ft("#lz", {{ opacity: 1, x: 130 }}, {{ opacity: 1, x: 950, duration: .46, ease: "power2.inOut" }}, 7.83); ft("#cn", {{ clipPath: "inset(0px 100% 0px 0px)" }}, {{ clipPath: "inset(0px 0% 0px 0px)", duration: .46, ease: "power2.inOut" }}, 7.83); tl.to("#lz", {{ opacity: 0, duration: .06 }}, 8.28);
  const bz = {{ f: 250 }}, pb = () => {{ const x = 1080 * (1 - io(Math.min(1, Math.max(0, (bz.f - 250) / 16)), 2.4)), c = "inset(0px " + (1080 - x).toFixed(1) + "px 0px 0px)"; $("#s2").style.clipPath = c; $("#tx2").style.clipPath = c; $("#lb").style.transform = "translateX(" + x.toFixed(1) + "px)"; }};      // misma curva que montar_v001.py
  tl.set("#lb", {{ opacity: 1 }}, 250 / 30); tl.fromTo(bz, {{ f: 250 }}, {{ f: 266, duration: 16 / 30, ease: "none", onUpdate: pb, immediateRender: false }}, 250 / 30); tl.set("#lb", {{ opacity: 0 }}, 267 / 30);

  // ---------- 3 · mostrar tu propiedad a compradores potenciales
  ON("s3", 8.9, 12.34); SP("c0", [8.75, 8.88]); BG("c1", 9.12, .026); OUT("c0 c1", 9.36); SP("c2", [9.51, 9.57, 9.95]); BG("c3", 10.0, .024); SP("c4", [10.34, 10.44]); OUT("c2 c3 c4", 10.9); SP("c5", [11.03]); BG("c6", 11.07, .014); OUT("c5", 11.5); UP("c6", 11.48); BG("c7", 11.6, .016);
  ft("#ab2", {{ opacity: 0, y: 420, scale: .8 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "expo.out" }}, 9.1); ft("#ab2 img", {{ filter: "blur(16px) brightness(.8)", scale: 1.16 }}, {{ filter: "blur(16px) brightness(.8)", scale: 1.16, duration: .02 }}, 9.1); tl.to("#ab2 img", {{ filter: "blur(0px) brightness(1)", scale: 1, duration: .34, ease: "power2.inOut" }}, 9.7);
  ft("#vis", {{ opacity: 0, scale: 1.45 }}, {{ opacity: 1, scale: 1.12, duration: .4, ease: "power3.out" }}, 9.4); tl.to("#vis", {{ scale: .94, duration: .16, ease: "power2.inOut" }}, 9.76); tl.to("#vis", {{ scale: 1, duration: .14, ease: "power2.out" }}, 9.92); FL(10.02, .8, .34); tl.to("#vis", {{ opacity: 0, scale: 1.2, duration: .2 }}, 10.5);
  [0, 1, 3, 4].forEach(k => {{ const d = k - 2, s = "#ab" + k; tl.set(s, {{ opacity: 1 }}, 10.98); ft(s, {{ x: 0, y: 0, rotation: 0, scale: .92 }}, {{ x: d * 212, y: Math.abs(d) * Math.abs(d) * 20, rotation: d * 7, scale: 1 - .07 * Math.abs(d), duration: .55, ease: "back.out(1.25)" }}, 11.03 + Math.abs(d) * .05); tl.to(s, {{ x: d * 330, y: -40 + Math.abs(d) * 30, opacity: 0, rotation: d * 12, duration: .3, ease: "power2.in" }}, 11.86); }}); tl.to("#ab2", {{ y: -26, duration: .3, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 11.1);
  tl.set("#gr", {{ opacity: 1 }}, 11.92); ft("#gr", {{ scale: .255, y: 446, borderRadius: 120 }}, {{ scale: 1, y: 0, borderRadius: 0, duration: .4, ease: "power3.in" }}, 11.9); tl.set("#ab2", {{ opacity: 0 }}, 12.1); OUT("c6 c7", 12.1); VT(12.1, .15, .2);

  // ---------- 4 · la plataforma real, la foto se levanta y se vuelve anuncio
  ON("s4", 12.3, 18.8); tl.set("#web", {{ y: -936.4 }}, 0); VT(12.5, .3, .3); ft("#tel", {{ opacity: 1, scale: 3.12, y: -281.6, rotationY: 0, rotationX: 0, rotation: 0 }}, {{ opacity: 1, scale: 1.1, y: 40, rotationY: -20, rotationX: 7, rotation: 3, duration: .6, ease: "power4.out" }}, 12.3); ft("#web", {{ y: -936.4 }}, {{ y: 0, duration: .62, ease: "power3.inOut" }}, 12.74); ft("#hal", {{ opacity: 0 }}, {{ opacity: .6, duration: .6 }}, 12.6);
  tl.to("#tel", {{ rotationY: 14, rotation: -2, duration: 1.05, ease: "sine.inOut" }}, 12.95); SP("d0", [12.43, 12.59]); BG("d1", 12.79); SP("d2", [13.45]); OUT("d0 d1 d2", 13.86);
  tl.to("#web", {{ y: -936.4, duration: .55, ease: "power3.inOut" }}, 13.92); tl.to("#tel", {{ rotationX: 58, rotationY: 0, rotation: 0, y: 120, scale: 1.16, duration: .62, ease: "power3.inOut" }}, 14.0);
  SP("d3", [13.98, 14.18, 14.45]); BG("d4", 14.75); SP("d5", [15.38, 15.53, 15.66]); OUT("d3 d4 d5", 16.09);
  tl.set("#pop", {{ opacity: 1 }}, 14.6); ft("#pop", {{ rotationX: 0, scale: 1, borderRadius: 0 }}, {{ rotationX: -56, scale: 1.12, borderRadius: 26, duration: .62, ease: "back.out(1.15)" }}, 14.62); tl.to("#hal", {{ opacity: 1, scale: 1.12, duration: .5 }}, 14.7); tl.to("#tel", {{ rotationY: 0, rotation: -5, duration: 1.0, ease: "sine.inOut" }}, 15.2);
  tl.to("#tel", {{ y: 1650, duration: .36, ease: "power3.in" }}, 16.14); tl.set("#tel", {{ opacity: 0 }}, 16.52); tl.to("#hal", {{ opacity: .55, duration: .3 }}, 16.3);
  SP("d6", [16.27, 16.35, 16.48, 16.93]); BG("d7", 17.01); OUT("d6 d7", 17.5);
  [["#f0", "inset(100% 0% 0% 0% round 40px)", 16.24, -26], ["#f1", "inset(0% 0% 0% 100% round 40px)", 16.42, 20], ["#f2", "inset(0% 100% 0% 0% round 40px)", 16.6, -16]].forEach(([s, c, t, d]) => {{ ft(s, {{ opacity: 1, clipPath: c }}, {{ opacity: 1, clipPath: "inset(0% 0% 0% 0% round 40px)", duration: .5, ease: "expo.out" }}, t); ft(s + " img", {{ scale: 1.32 }}, {{ scale: 1.04, duration: 1.2, ease: "power2.out" }}, t); ft(s, {{ y: 0 }}, {{ y: d, duration: .98, ease: "sine.inOut" }}, t + .02); }});
  SP("d8", [17.63, 17.83, 18.35]); ft("#gw", {{ opacity: 1, left: 520, top: 1140, width: 500, height: 281, borderRadius: 40 }}, {{ opacity: 1, left: 0, top: 0, width: 1080, height: 1920, borderRadius: 0, duration: .5, ease: "power3.inOut" }}, 17.62); tl.to("#f0", {{ x: -560, duration: .34, ease: "power3.in" }}, 17.6); tl.to("#f1", {{ y: -900, duration: .34, ease: "power3.in" }}, 17.62);
  ft("#gw img", {{ scale: 1 }}, {{ scale: 3.4, duration: .52, ease: "power3.in" }}, 18.02); ON("spo", 18.36, 19.42); ft("#por", {{ opacity: 0, scale: .44, filter: "blur(9px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: .2, ease: "power2.out" }}, 18.38); OUT("d8", 18.46); BGT("d9", 18.53, 60);
  tl.to("#por", {{ y: -40, duration: .06, ease: "power1.in" }}, 18.83); tl.to("#por", {{ y: -2010, duration: .42, ease: "power2.inOut" }}, 18.9);

  // ---------- 5 · casas, terrenos, departamentos · presupuesto · ubicación
  ON("s5", 19.9, 23.7); VT(18.9, .85, .1); SP("e0", [19.1, 19.22, 19.35]); BG("e1", 19.61, .024); OUT("e0 e1", 19.86); SP("e2", [19.95]);
  const X3 = w => {{ let x = 60; return w.map(a => {{ const r = {{ left: x, width: a }}; x += a + 16; return r; }}); }}, AC = (t, w, on, d = .42) => X3(w).forEach((r, k) => {{ tl.to("#ac" + k, Object.assign({{ duration: d, ease: "power3.inOut" }}, r), t); tl.to("#ac" + k + " img", {{ filter: on.includes(k) ? "brightness(1) saturate(1)" : "brightness(.55) saturate(.5)", duration: .3 }}, t + .05); }});
  [0, 1, 2].forEach(k => ft("#ac" + k, {{ opacity: 0, y: 620 }}, {{ opacity: 1, y: 0, duration: .55, ease: "expo.out" }}, 19.98 + k * .07)); AC(20.3, [592, 168, 168], [0]); AC(20.72, [168, 592, 168], [1]); AC(21.18, [168, 168, 592], [2]);
  BG("e3", 20.46, .03); OUT("e3", 20.72); BG("e4", 20.85, .02); OUT("e4", 21.16); BG("e5", 21.35, .014); OUT("e2 e5", 21.94);
  SP("e6", [22.05, 22.33]); BG("e7", 22.43, .014); OUT("e6 e7", 22.8); SP("e8", [22.88]); BG("e9", 23.05, .02);
  AC(21.96, [309.33, 309.33, 309.33], [0, 1, 2], .36); [0, 1, 2].forEach(k => tl.to("#ac" + k, {{ y: -70, height: 400, duration: .36, ease: "power3.inOut" }}, 21.96)); ft("#sli", {{ opacity: 0, y: 160, scaleX: .7 }}, {{ opacity: 1, y: 0, scaleX: 1, duration: .4, ease: "expo.out" }}, 22.0);
  ft("#slf", {{ scaleX: 1 }}, {{ scaleX: .3, duration: .5, ease: "power2.inOut" }}, 22.3); ft("#slk", {{ x: 840 }}, {{ x: 252, duration: .5, ease: "power2.inOut" }}, 22.3); tl.to("#ac2 img", {{ filter: "brightness(.45) saturate(.2)", duration: .16 }}, 22.48); tl.to("#ac1 img", {{ filter: "brightness(.45) saturate(.2)", duration: .16 }}, 22.58); tl.to("#ac0", {{ boxShadow: "0 0 0 9px #45d985, 0 30px 70px rgba(2,14,8,.45)", y: -96, duration: .24, ease: "back.out(2)" }}, 22.6);
  tl.to("#ac0, #ac1, #ac2, #sli", {{ y: 700, opacity: 0, duration: .24, ease: "power3.in", stagger: .02 }}, 22.87); ft("#val", {{ opacity: 0, y: 620, rotationX: 62 }}, {{ opacity: 1, y: 0, rotationX: 26, duration: .6, ease: "expo.out" }}, 22.84); [0, 1, 2].forEach(k => ft("#pi" + k, {{ opacity: 0, y: -460, scale: .8, rotationX: -26 }}, {{ opacity: 1, y: 0, scale: 1, rotationX: -26, duration: .4, ease: "bounce.out" }}, 23.0 + k * .08));
  tl.to("#val", {{ scale: 1.7, opacity: 0, filter: "blur(12px)", duration: .2, ease: "power2.in" }}, 23.46); tl.to("#e8, #e9", {{ scale: "+=.35", opacity: 0, filter: "blur(12px)", duration: .18, ease: "power2.in" }}, 23.48); VT(23.5, 0, .2);

  // ---------- 6 · inteligencia artificial
  ON("s6", 23.8, 27.55); SP("g0", [23.86]); BG("g1", 24.0, .018); BGT("g2", 24.5, 34); const rd = {{ r: 0 }}, pr = () => {{ const a = rd.r, m = "radial-gradient(circle at 540px 1100px, transparent " + Math.max(0, a - 420) + "px, #000 " + Math.max(1, a - 120) + "px, transparent " + (a + 1) + "px)"; $("#red").style.webkitMaskImage = m; $("#red").style.maskImage = m; }};
  tl.set("#red", {{ opacity: .9 }}, 24.44); tl.fromTo(rd, {{ r: 60 }}, {{ r: 1750, duration: .82, ease: "power1.out", onUpdate: pr, immediateRender: false }}, 24.44); tl.set("#red", {{ opacity: 0 }}, 25.27); OUT("g0 g1 g2", 24.94); VT(25.0, .72, .3);
  SP("g3", [25.06, 25.18, 25.25, 25.42]); BG("g4", 25.5, .02); OUT("g4", 25.72); BG("g5", 25.8, .018); OUT("g3 g5", 26.12); SP("g6", [26.22, 26.44, 26.52, 26.66]); BG("g7", 26.88, .016); OUT("g6 g7", 27.36);
  ft("#bar", {{ opacity: 0, y: 240, scaleX: .3 }}, {{ opacity: 1, y: 0, scaleX: 1, duration: .5, ease: "expo.out" }}, 25.0); ft("#bar .gi", {{ rotation: 0 }}, {{ rotation: 540, duration: 2.9, ease: "none" }}, 25.0); document.querySelectorAll("#q0 span").forEach((e, k) => tl.set(e, {{ opacity: 1 }}, 25.3 + k * .036)); tl.set("#ct", {{ x: -360 }}, 0); document.querySelectorAll("#q0 span").forEach((e, k) => tl.set("#ct", {{ x: e.offsetLeft + e.offsetWidth - $("#ct").offsetLeft + 4 }}, 25.3 + k * .036));
  [0, 1, 2].forEach(k => {{ ft("#r" + k, {{ opacity: 0, y: -150, scale: .7 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "back.out(1.3)" }}, 25.8 + k * .08); tl.to("#r" + k, k ? {{ x: 0, scale: .93, opacity: .8, duration: .3, ease: "power2.inOut" }} : {{ scale: 1.08, boxShadow: "0 0 0 10px #45d985, 0 34px 80px rgba(2,14,8,.5)", duration: .34, ease: "back.out(1.6)" }}, 26.86); tl.to("#r" + k, {{ y: 640, opacity: 0, duration: .28, ease: "power3.in" }}, 27.24 + k * .03); }});

  // ---------- 7 · herramientas digitales, asesoría legal, acompañamiento, de la promoción a la firma
  ON("s7", 27.3, 1004 / 30); VT(27.35, .3, .2); SP("i0", [27.54, 27.83, 28.13]); BG("i1", 28.25, .016); OUT("i0", 28.7); UP("i1", 28.7, 166); BG("i2", 28.83, .02); OUT("i1 i2", 29.3);
  tl.to("#q0", {{ opacity: 0, duration: .14 }}, 27.24); tl.to("#bar", {{ x: 110, y: -420, width: 700, height: 58, duration: .44, ease: "power3.inOut" }}, 27.3); tl.to("#bar", {{ opacity: 0, duration: .12 }}, 27.78); ft("#nav", {{ opacity: 0, y: 620, scale: .9, rotationX: 0, rotationY: 0 }}, {{ opacity: 1, y: 0, scale: 1, rotationX: 0, rotationY: 0, duration: .5, ease: "expo.out" }}, 27.36);
  tl.to("#nav", {{ rotationY: -13, rotationX: 6, rotation: 1, y: 40, duration: .64, ease: "power2.inOut" }}, 27.95); tl.to("#nav", {{ rotationY: 0, rotationX: 0, rotation: 0, scale: 1.06, x: 0, duration: .6, ease: "power2.inOut" }}, 28.6);
  ft("#cur", {{ opacity: 0, x: 980, y: 1700 }}, {{ opacity: 1, x: 612, y: 1172, duration: .6, ease: "power3.inOut" }}, 28.34); tl.to("#cur", {{ scale: .78, duration: .08, yoyo: true, repeat: 1, transformOrigin: "6px 4px" }}, 28.96); tl.to("#cur", {{ opacity: 0, duration: .12 }}, 29.2);
  const DE = (s, t) => tl.to(s, {{ y: -96, x: 0, scale: .88, filter: "brightness(.5)", duration: .5, ease: "power3.out" }}, t);
  DE("#nav", 29.34); ft("#c7a", {{ opacity: 1, x: 1150, rotationY: -46 }}, {{ opacity: 1, x: 0, rotationY: 0, duration: .6, ease: "expo.out" }}, 29.32); BG("i3", 29.44, .02); OUT("i3", 29.86); BGT("i4", 30.05, 60); OUT("i4", 30.32); ft("#v7a", {{ scale: 1.12 }}, {{ scale: 1, duration: 1.4, ease: "power1.out" }}, 29.32);
  tl.to("#nav", {{ opacity: 0, duration: .15 }}, 30.36); DE("#c7a", 30.38); ft("#c7b", {{ opacity: 1, y: 1300, rotationX: -40 }}, {{ opacity: 1, y: 0, rotationX: 0, duration: .62, ease: "expo.out" }}, 30.36); SP("i5", [30.43]); BG("i6", 30.49, .016); OUT("i5 i6", 31.02); BGT("i7", 31.2, 60); OUT("i7", 31.48); ft("#v7b", {{ scale: 1.1 }}, {{ scale: 1, duration: 1.3, ease: "power1.out" }}, 30.36);
  tl.to("#c7a", {{ opacity: 0, duration: .15 }}, 31.4); tl.to("#c7b", {{ x: -1160, rotationY: 40, duration: .36, ease: "power3.in" }}, 31.36); SP("i8", [31.6, 31.83]); BG("i9", 31.93, .018); OUT("i8 i9", 32.36); ft("#j0", {{ opacity: 0, x: 700, rotation: 12 }}, {{ opacity: 1, x: 0, rotation: -4, duration: .55, ease: "expo.out" }}, 31.6); ft("#j0 img", {{ scale: 1.25 }}, {{ scale: 1.04, duration: 1.4, ease: "power2.out" }}, 31.6);
  ft("#c7c", {{ opacity: 0, y: 900, rotation: 12 }}, {{ opacity: 1, y: 0, rotation: 2, duration: .6, ease: "expo.out" }}, 32.2); tl.set("#hil", {{ opacity: 0 }}, 0); tl.set("#hil", {{ opacity: 1 }}, 32.14); ft("#hil path", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .85, ease: "power1.inOut", stagger: .03 }}, 32.1); SP("i10", [32.49, 32.73]); BG("i11", 32.84, .024); tl.set("#i10, #i11", {{ opacity: 0 }}, 1004 / 30);

  // ---------- 8 · en Cusco, con Habita.pe
  ON("s8", 33.4, 39.3); VT(33.1, 0, .2); tl.set("#txt, #vt", {{ zIndex: 26 }}, 1004 / 30); tl.set("#txt", {{ zIndex: 3 }}, 34); tl.set("#vt", {{ zIndex: "auto" }}, 34); VT(33.45, .85, .22); SP("h0", [33.43, 33.85]); BG("h1", 33.98, .016); OUT("h0 h1", 34.42); SP("h2", [34.55]); BG("h3", 34.65, .018); OUT("h2", 34.86); UP("h3", 34.84); BG("h4", 34.93, .018); OUT("h3 h4", 35.26); BG("h5", 35.36, .016); OUT("h5", 35.72); VT(35.72, 0, .25);
  ft("#k0", {{ opacity: 0, y: 500, x: -120, rotation: -14 }}, {{ opacity: 1, y: 0, x: 0, rotation: -5, duration: .5, ease: "expo.out" }}, 34.5); ft("#k1", {{ opacity: 0, y: 500, x: 120, rotation: 14 }}, {{ opacity: 1, y: 0, x: 0, rotation: 5, duration: .5, ease: "expo.out" }}, 34.58); tl.to("#k0", {{ x: 580, rotation: 5, duration: .55, ease: "power3.inOut" }}, 34.92); tl.to("#k0", {{ y: 150, scale: 1.14, duration: .275, ease: "sine.out", yoyo: true, repeat: 1 }}, 34.92); tl.to("#k1", {{ x: -580, rotation: -5, duration: .55, ease: "power3.inOut" }}, 34.92); tl.to("#k1", {{ y: -40, scale: .86, duration: .275, ease: "sine.out", yoyo: true, repeat: 1 }}, 34.92); tl.to("#k0, #k1", {{ y: 720, opacity: 0, duration: .3, ease: "power3.in", stagger: .04 }}, 35.62);
  SP("h6", [35.9]); BGT("h9", 36.07, 90); OUT("h6 h9", 36.52); VT(36.5, .8, .2); SP("h7", [36.76]); ft("#plog2", {{ opacity: 0, clipPath: "inset(0px 100% 0px 0px round 60px)" }}, {{ opacity: 1, clipPath: "inset(0px 0% 0px 0px round 60px)", duration: .5, ease: "expo.out" }}, 36.86); OUT("h7 plog2", 37.62); VT(37.6, 0, .3);
  ft("#msg", {{ opacity: 0, scale: .3, y: 60 }}, {{ opacity: 1, scale: 1, y: 0, duration: .42, ease: "back.out(1.35)" }}, 37.74); document.querySelectorAll("#msg span").forEach((e, k) => {{ tl.set(e, {{ opacity: 1 }}, 37.88 + k * .05); }}); tl.set("#cm", {{ x: -760 }}, 0); document.querySelectorAll("#msg span").forEach((e, k) => tl.set("#cm", {{ x: e.offsetLeft + e.offsetWidth - $("#cm").offsetLeft + 6 }}, 37.88 + k * .05)); tl.set("#cm", {{ opacity: 0 }}, 38.5);
  tl.to("#msg", {{ y: 3420, duration: .6, ease: "power2.inOut" }}, 1158 / 30);

  // ---------- cierre oficial
  ON("cie", 1176 / 30); ft("#ci", {{ scale: 1 }}, {{ scale: 1.03, duration: {TOTAL - 1176 / 30:.3f}, ease: "none" }}, 1176 / 30);
  window.__timelines["main"] = tl;
</script></body></html>
"""
(R / "index.html").write_text(html); print("ok", TOTAL)
