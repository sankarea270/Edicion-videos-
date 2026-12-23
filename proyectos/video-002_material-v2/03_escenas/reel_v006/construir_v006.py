"""Vídeo 2 de Habita.pe (agentes), v006 (23-12-2026). Pedido: «bajar efectos y música, subir la voz, y mejorar efectos y transiciones
acorde al avance del vídeo 1». Mismo guion, tomas y material aprobado (CRM en portátil, chat cliente→Habita, 3 imágenes del usuario,
isotipo a la altura del ombligo); se rehace la dirección visual con el sistema del vídeo 1: Inter Tight, frase pequeña + palabra grande,
texto detrás de él, encuadre que se convierte en tarjeta, e iris. Transiciones propias: barras que suben (crecer/nivel).
Sin cifras inventadas. Uso (desde 03_escenas/reel_v006): python3 construir_v006.py"""
import json, pathlib, math
R = pathlib.Path(__file__).parent; ED = json.load(open(R / "../../edl_v006.json")); E = {e["seg"]: e for e in ED["segmentos"]}
FIN = ED["fin_voz"]; TOTAL = round(FIN + 4, 4); C2, C3, C4, C5, C6, C7 = (E[k]["inicio"] for k in range(2, 8))
ISO = (R / "assets/img/iso-habita.svg").read_text(); AUDIO = "assets/audio/mezcla_v006.wav"
def vid(id_, src, ini, dur, tr, cls="full"):
    return f'<video id="{id_}" class="clip {cls}" data-start="{ini}" data-duration="{round(dur, 4)}" data-media-start="0" src="assets/{src}" muted playsinline data-track-index="{tr}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(i, s, y, x="", size=64): return f'<div class="t sm {x}" id="{i}" style="top:{y}px;font-size:{size}px" data-layout-allow-overlap>{pal(s)}</div>'
def bg(i, s, y, size, x=""): return f'<div class="t bg {x}" id="{i}" style="top:{y}px;font-size:{size}px" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
CK = '<svg viewBox="0 0 100 100"><path class="ck" pathLength="100" d="M22 52 L43 73 L80 30"/></svg>'
# --- ecosistema: seis módulos que el propio guion nombra después
IC = {"tasaciones": '<path d="M14 50 L50 18 L86 50 M24 44 L24 84 L76 84 L76 44 M40 62 L48 70 L62 54"/>', "mercado": '<path d="M16 16 L16 84 L88 84 M30 66 L46 48 L58 58 L82 28"/>',
      "IA": '<path d="M50 12 C53 38 62 47 88 50 C62 53 53 62 50 88 C47 62 38 53 12 50 C38 47 47 38 50 12 Z"/>', "CRM": '<circle cx="50" cy="34" r="16"/><path d="M18 86 C18 64 32 58 50 58 C68 58 82 64 82 86"/>',
      "chatbots": '<path d="M14 22 L86 22 L86 68 L46 68 L26 84 L28 68 L14 68 Z M34 45 L34 46 M50 45 L50 46 M66 45 L66 46"/>', "marketing": '<path d="M16 42 L16 60 L34 60 L72 82 L72 20 L34 42 Z M84 40 L84 62 M34 60 L40 84"/>'}
POS = [(70, 760), (70, 1020), (70, 1280), (850, 760), (850, 1020), (850, 1280)]
nod = "".join(f'<div class="no" id="no{k}" style="left:{x}px;top:{y}px"><div class="nc"><svg viewBox="0 0 100 100">{IC[n]}</svg></div><b>{n}</b></div>' for k, ((x, y), n) in enumerate(zip(POS, IC)))
def cab(k):
    x, y = POS[k]; y += 80; a = x + 165 if k < 3 else x - 5; b = 318 if k < 3 else 762; ty = 1080 + (y - 1100) * .55; return f"M{a} {y} C{(a + b) / 2} {y} {(a + b) / 2} {ty} {b} {ty}"
cables = "".join(f'<path class="cb" pathLength="100" d="{cab(k)}"/><path class="cp" pathLength="100" d="{cab(k)}"/>' for k in range(6))
ticks = "".join(f'<path class="tk" d="M{540 + 372 * math.sin(a):.1f} {920 - 372 * math.cos(a):.1f} L{540 + 420 * math.sin(a):.1f} {920 - 420 * math.cos(a):.1f}"/>' for a in (math.tau * k / 24 for k in range(24)))
esc = "".join(f'<div class="ec" id="ec{k}" style="left:{34 + k * 206}px;height:{250 + k * 165}px"></div>' for k in range(5))
bars = "".join(f'<div class="br" id="br{k}" style="left:{k * 216 - 1}px"></div>' for k in range(5))
FL = ["consulta", "visita", "cierre"]
flujo = "".join(f'<div class="fj" id="fj{k}" style="top:{690 + k * 250}px"><div class="nu"><span>{k + 1}</span>{CK}</div><b>{n}</b><i></i></div>' for k, n in enumerate(FL))
def panel(k, src, dur, ini, h): return f'<div class="pa" id="pa{k}"><div class="pv" id="pv{k}">{vid(f"vp{k}", f"broll/{src}.mp4", ini, dur, 8 + k, "pvv")}</div><div class="ps"></div><div class="oc" id="oc{k}">{CK}</div><div class="pt">{h}</div></div>'
def lin(i, s, size, x=""): return f'<div class="pl {x}" id="{i}" style="font-size:{size}px" data-layout-allow-overlap>{let(s) if size > 90 else pal(s)}</div>'

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" /><title>Habita.pe — Agentes inmobiliarios (vídeo 2, v006)</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-600-normal.woff2") format("woff2"); font-weight: 600; font-display: block; }}
  @font-face {{ font-family: "Inter Tight"; src: url("assets/fonts/inter-tight-latin-800-normal.woff2") format("woff2"); font-weight: 800; font-display: block; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #06140c; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Inter Tight", sans-serif; background: #06140c; }}
  .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }} video, img {{ object-fit: cover; }}
  .esc {{ position: absolute; inset: 0; overflow: hidden; opacity: 0; }}
  .t {{ position: absolute; left: 50px; width: 980px; text-align: center; color: #fff; }}
  .sm {{ font-weight: 600; letter-spacing: -.012em; line-height: 1.12; text-shadow: 0 2px 18px rgba(2,14,8,.6); }}
  .bg {{ font-weight: 800; letter-spacing: -.048em; line-height: 1; left: 0; width: 1080px; white-space: nowrap; }} .bg .i {{ text-shadow: 0 8px 34px rgba(2,14,8,.42); }}
  .w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; }}
  .vd .i {{ background: linear-gradient(180deg, #8df5b6 0%, #45d985 45%, #1fae57 100%); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; padding: .06em .05em .16em 0; margin: -.06em -.05em -.16em 0; filter: drop-shadow(0 8px 20px rgba(2,14,8,.38)); }}
  .os {{ color: #0b2415; }} .os.sm, .os .i {{ text-shadow: none; }} .vo {{ color: #14803d; }} .vo .i {{ text-shadow: none; }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 940px; background: linear-gradient(180deg, rgba(3,16,9,.8), rgba(3,16,9,.55) 45%, rgba(3,16,9,0)); opacity: 0; }}
  .vb {{ position: absolute; left: 0; bottom: 0; width: 1080px; height: 1080px; background: linear-gradient(0deg, rgba(3,16,9,.74), rgba(3,16,9,.62) 55%, rgba(3,16,9,0)); opacity: 0; }}
  .claro {{ background: radial-gradient(90% 55% at 82% 8%, #cdeedb 0%, rgba(205,238,219,0) 70%), radial-gradient(80% 50% at 8% 96%, #cfe6f4 0%, rgba(207,230,244,0) 70%), #f3f7f3; }}
  .noche {{ background: radial-gradient(80% 46% at 78% 10%, #14522f 0%, rgba(20,82,47,0) 72%), radial-gradient(80% 44% at 10% 96%, #0e3a4d 0%, rgba(14,58,77,0) 72%), #06140c; }}
  .ck {{ fill: none; stroke: #fff; stroke-width: 13; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }}
  /* barras de transición y escalones */
  #bars {{ z-index: 35; }} .br {{ position: absolute; top: 0; width: 218px; height: 1920px; background: linear-gradient(180deg, #45d985, #1c8f49 55%, #0d5a2c); transform: scaleY(0); }}
  .ec {{ position: absolute; top: auto; bottom: 860px; width: 188px; border-radius: 26px 26px 0 0; background: linear-gradient(180deg, rgba(69,217,133,.95), rgba(28,143,73,.82) 70%, rgba(28,143,73,.5)); box-shadow: inset 0 5px 0 rgba(255,255,255,.75); opacity: 0; }}
  /* logo */
  .pil {{ position: absolute; left: 230px; top: 1280px; width: 620px; height: 226px; border-radius: 60px; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.4); opacity: 0; overflow: hidden; }} .pil img {{ position: absolute; left: 80px; top: 38px; width: 460px; height: 150px; object-fit: contain; }}
  .pil i {{ position: absolute; left: -160px; top: -40px; width: 90px; height: 320px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(69,217,133,0), rgba(69,217,133,.45), rgba(69,217,133,0)); }}
  /* ecosistema */
  #cab {{ position: absolute; inset: 0; }} .cb, .cp {{ fill: none; stroke-linecap: round; stroke-dasharray: 100; stroke-dashoffset: 100; }} .cb {{ stroke: #a9d3b8; stroke-width: 6; }} .cp {{ stroke: #1fae57; stroke-width: 10; stroke-dasharray: 18 182; stroke-dashoffset: 18; opacity: 0; }}
  .no {{ position: absolute; width: 160px; height: 210px; opacity: 0; }} .nc {{ position: absolute; left: 0; top: 0; width: 160px; height: 160px; border-radius: 46px; background: #fff; box-shadow: 0 18px 44px rgba(11,36,21,.14); }} .nc svg {{ position: absolute; inset: 38px; width: 84px; height: 84px; }}
  .nc svg * {{ fill: none; stroke: #17803f; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }} .no b {{ position: absolute; left: -30px; width: 220px; top: 172px; text-align: center; font-weight: 800; font-size: 34px; letter-spacing: -.03em; color: #0b2415; }}
  #aro {{ position: absolute; left: 302px; top: 762px; width: 476px; height: 636px; border-radius: 62px; border: 8px solid #45d985; opacity: 0; }}
  /* panel de herramientas */
  #pan {{ position: absolute; left: 90px; top: 1130px; width: 900px; height: 420px; border-radius: 48px; background: rgba(6,26,15,.86); box-shadow: inset 0 0 0 2px rgba(255,255,255,.18), 0 34px 80px rgba(2,14,8,.45); opacity: 0; overflow: hidden; }}
  .cara {{ position: absolute; inset: 0; opacity: 0; }} .cara svg.g {{ position: absolute; inset: 0; width: 900px; height: 420px; }} .li {{ fill: none; stroke: #fff; stroke-width: 9; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }} .lv {{ stroke: #6ff0a4; }}
  #scan {{ position: absolute; left: 60px; top: 60px; width: 330px; height: 8px; border-radius: 4px; background: #6ff0a4; box-shadow: 0 0 34px 8px rgba(69,217,133,.6); opacity: 0; }}
  .et {{ position: absolute; font-weight: 800; font-size: 44px; letter-spacing: -.03em; color: #fff; }} #ran {{ position: absolute; left: 450px; top: 222px; width: 380px; height: 22px; border-radius: 11px; background: rgba(255,255,255,.18); }} #ran i {{ position: absolute; left: 0; top: 0; height: 22px; width: 380px; border-radius: 11px; background: linear-gradient(90deg, #1fae57, #8df5b6); transform-origin: 0 50%; }}
  #per {{ position: absolute; left: 430px; top: 205px; width: 56px; height: 56px; border-radius: 50%; background: #fff; box-shadow: 0 8px 22px rgba(0,0,0,.4); }}
  .ba {{ position: absolute; bottom: 60px; width: 92px; border-radius: 18px 18px 6px 6px; background: rgba(255,255,255,.2); transform-origin: 50% 100%; }} .ba.v {{ background: linear-gradient(180deg, #6ff0a4, #1c8f49); }}
  .sk {{ position: absolute; left: 250px; height: 30px; border-radius: 15px; background: linear-gradient(90deg, #6ff0a4, rgba(255,255,255,.5)); transform-origin: 0 50%; }} #est2 {{ position: absolute; left: 60px; top: 130px; width: 150px; height: 150px; }} .es path {{ fill: #6ff0a4; }} #est {{ position: absolute; left: 900px; top: 130px; width: 104px; height: 104px; opacity: 0; }}
  /* CRM */
  #lap {{ position: absolute; left: 60px; top: 800px; width: 960px; height: 640px; border-radius: 48px; overflow: hidden; box-shadow: 0 36px 90px rgba(11,36,21,.28); opacity: 0; }} #lap img {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
  .ch {{ position: absolute; height: 92px; line-height: 92px; padding: 0 38px 0 96px; border-radius: 46px; background: #fff; box-shadow: 0 18px 44px rgba(11,36,21,.22); font-weight: 800; font-size: 40px; letter-spacing: -.03em; color: #0b2415; white-space: nowrap; opacity: 0; }} .ch::before {{ content: ""; position: absolute; left: 30px; top: 26px; width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(160deg, #45d985, #17803f); }}
  .fj {{ position: absolute; left: 90px; width: 900px; height: 190px; border-radius: 56px; background: #fff; box-shadow: 0 22px 54px rgba(11,36,21,.13); opacity: 0; }} .fj b {{ position: absolute; left: 220px; top: 54px; font-weight: 800; font-size: 72px; letter-spacing: -.045em; line-height: 1.1; color: #0b2415; }}
  .fj > i {{ position: absolute; right: 56px; top: 82px; width: 190px; height: 26px; border-radius: 13px; background: linear-gradient(90deg, #45d985, #17803f); transform-origin: 0 50%; }}
  .nu {{ position: absolute; left: 44px; top: 32px; width: 126px; height: 126px; border-radius: 50%; background: linear-gradient(160deg, #3fce7b, #17803f); }} .nu span {{ position: absolute; inset: 0; line-height: 126px; text-align: center; color: #fff; font-weight: 800; font-size: 74px; }} .nu svg {{ position: absolute; inset: 20px; width: 86px; height: 86px; }}
  #hilo {{ position: absolute; left: 189px; top: 780px; width: 16px; height: 520px; border-radius: 8px; background: #45d985; transform-origin: 50% 0; }}
  /* chat y 24 horas */
  .bu {{ position: absolute; border-radius: 52px; padding: 38px 48px; font-weight: 600; font-size: 60px; line-height: 1.16; letter-spacing: -.02em; color: #fff; opacity: 0; }} #bu1 {{ left: 60px; top: 640px; width: 820px; background: rgba(255,255,255,.15); box-shadow: inset 0 0 0 2px rgba(255,255,255,.14); border-bottom-left-radius: 14px; }}
  #bu2 {{ left: 100px; top: 890px; width: 920px; padding-left: 176px; background: linear-gradient(140deg, #2fbf68, #17803f); border-bottom-right-radius: 14px; box-shadow: 0 26px 70px rgba(23,128,63,.5); }} #bu2 .av {{ position: absolute; left: 38px; top: 46px; width: 104px; height: 104px; border-radius: 50%; background: #fff; }} #bu2 .av svg {{ position: absolute; left: 25px; top: 21px; width: 54px; height: 62px; }}
  #dots {{ position: absolute; left: 180px; top: 92px; }} #chat {{ position: absolute; inset: 0; }} #dots i {{ display: inline-block; width: 26px; height: 26px; margin-right: 16px; border-radius: 50%; background: #fff; }}
  #rel {{ position: absolute; inset: 0; }} .tk {{ stroke: #6ff0a4; stroke-width: 15; stroke-linecap: round; opacity: .16; }}
  /* fotos */
  .cf {{ position: absolute; left: 230px; top: 1040px; width: 620px; height: 660px; border-radius: 48px; overflow: hidden; box-shadow: 0 34px 80px rgba(2,14,8,.5); opacity: 0; }} .cf img {{ position: absolute; inset: 0; width: 100%; height: 100%; }} #cf2 img {{ top: -14%; height: 122%; }}
  /* paneles */
  .pa {{ position: absolute; left: 0; width: 1080px; height: 1920px; top: 1920px; overflow: hidden; background: #06140c; }} #pa0 {{ top: 0; }} .pv {{ position: absolute; left: 50%; top: 50%; width: 1160px; height: 652px; margin: -326px 0 0 -580px; }} .pvv {{ position: absolute; left: 0; top: 0; width: 1160px; height: 652px; }}
  .ps {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(4,20,11,.12), rgba(4,20,11,.2) 45%, rgba(4,20,11,.86)); }} .pt {{ position: absolute; left: 0; bottom: 11%; width: 1080px; height: 190px; }} #pa2 .pt {{ height: 270px; bottom: 9%; }} .pl {{ position: absolute; left: 0; width: 1080px; top: 0; text-align: center; font-weight: 800; letter-spacing: -.048em; line-height: 1; color: #fff; white-space: nowrap; }} .pl.sb {{ top: 188px; font-weight: 600; letter-spacing: -.012em; }} .pl .i {{ text-shadow: 0 8px 34px rgba(2,14,8,.5); }}
  .oc {{ position: absolute; left: 900px; top: 60px; width: 120px; height: 120px; border-radius: 50%; background: linear-gradient(160deg, #45d985, #17803f); box-shadow: 0 16px 40px rgba(2,14,8,.45); opacity: 0; }} .oc svg {{ position: absolute; inset: 20px; width: 80px; height: 80px; }}
  .cu {{ position: absolute; inset: 0; }} .cu path {{ fill: none; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; stroke: #6ff0a4; stroke-width: 22; opacity: 0; }}
  /* únete */
  #ci7 {{ position: absolute; left: 440px; top: 960px; width: 270px; height: 270px; border-radius: 50%; background: #fff; box-shadow: 0 30px 70px rgba(2,14,8,.42); opacity: 0; }} #ci7 svg {{ position: absolute; left: 68px; top: 60px; width: 134px; height: 150px; }} .on {{ position: absolute; left: 440px; top: 960px; width: 270px; height: 270px; border-radius: 50%; border: 6px solid #6ff0a4; opacity: 0; }}
  #form {{ position: absolute; left: 110px; top: 960px; width: 860px; height: 620px; border-radius: 56px; background: #fff; opacity: 0; }} #form .av {{ position: absolute; left: 50px; top: 46px; width: 130px; height: 130px; border-radius: 50%; background: #eaf5ee; }} #form .av svg {{ position: absolute; left: 34px; top: 30px; width: 62px; height: 70px; }}
  #form u {{ position: absolute; left: 212px; top: 50px; text-decoration: none; font-weight: 600; font-size: 44px; letter-spacing: -.02em; color: #3d5a49; }} #form b {{ position: absolute; left: 210px; top: 96px; font-weight: 800; font-size: 86px; line-height: 1; letter-spacing: -.05em; color: #0b2415; }}
  .cam {{ position: absolute; left: 50px; width: 760px; height: 78px; border-radius: 26px; background: #edf4ef; }} .cam i {{ position: absolute; left: 30px; top: 27px; height: 24px; border-radius: 12px; background: #8fb8a0; transform-origin: 0 50%; }} .cam svg {{ position: absolute; right: 18px; top: 13px; width: 52px; height: 52px; }} .cam .ck {{ stroke: #1c9a4c; stroke-width: 15; }}
  #btn {{ position: absolute; left: 50px; top: 502px; width: 760px; height: 80px; line-height: 80px; border-radius: 40px; background: #1c8f49; color: #fff; text-align: center; font-weight: 800; font-size: 42px; letter-spacing: -.02em; }}
  #cie {{ z-index: 30; }} #flash {{ z-index: 40; background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">

<div class="esc" id="s1" style="opacity:1"><div class="full" id="c1">{vid("v1", "video/T1.mp4", 0, E[1]["duracion"], 0)}<div class="vt" id="vt1" style="opacity:1"></div>
  {sm("a0", "¿eres", 120, size=74)}{bg("a1", "agente", 175, 292)}{esc}{vid("v1s", "video/T1_sil.webm", 0, E[1]["duracion"], 1)}</div><div class="vb" id="vb1"></div>
  {bg("a2", "inmobiliario", 1180, 176, "vd")}{sm("a3", "y quieres llevar tu", 1120, size=70)}{bg("a4", "carrera", 1195, 262)}{sm("a5", "al siguiente", 1120, size=76)}{bg("a6", "nivel?", 1200, 300, "vd")}</div>

<div class="esc claro" id="s2"><svg id="cab" viewBox="0 0 1080 1920" width="1080" height="1920">{cables}</svg><div id="aro"></div><div class="full" id="c2">{vid("v2", "video/T2.mp4", C2, E[2]["duracion"], 2)}</div><div class="vb" id="vb2"></div>
  {sm("b0", "en", 1195, size=70)}<div class="pil" id="lo2"><img src="assets/img/logo.png" alt="Habita.pe"><i></i></div>{sm("b1", "ponemos a tu", 1160, size=70)}{bg("b2", "disposición", 1230, 196, "vd")}
  {sm("b3", "todo un", 170, "os", 66)}{bg("b4", "ecosistema", 235, 188, "os")}{bg("b5", "tecnológico", 410, 180, "vo")}{sm("b6", "para", 180, "os", 70)}{bg("b7", "potenciar", 245, 218, "vo")}{bg("b8", "tu trabajo", 465, 150, "os")}{nod}</div>

<div class="esc" id="s3"><div class="full" id="c3">{vid("v3", "video/T3.mp4", C3, E[3]["duracion"], 3)}</div><div class="vt" id="vt3"></div>
  {bg("d0", "tasaciones", 150, 194)}{bg("d1", "automáticas", 325, 168, "vd")}{sm("d2", "análisis de", 165, size=70)}{bg("d3", "mercado", 230, 236, "vd")}{sm("d4", "herramientas de", 135, size=66)}{bg("d5", "inteligencia", 195, 176)}{bg("d6", "artificial", 350, 176, "vd")}
  <div id="est" class="es"><svg viewBox="0 0 100 100"><path d="M50 2 C54 34 66 46 98 50 C66 54 54 66 50 98 C46 66 34 54 2 50 C34 46 46 34 50 2 Z"/></svg></div>
  <div id="pan"><div class="cara" id="ca0"><svg class="g" viewBox="0 0 900 420"><path class="li" pathLength="100" d="M66 210 L225 82 L384 210 M104 184 L104 348 L346 348 L346 184"/><path class="li" pathLength="100" d="M196 348 L196 262 L254 262 L254 348"/></svg><div id="scan"></div><div class="et" style="left:450px;top:128px">valor estimado</div><div id="ran"><i></i></div><div id="per"></div></div>
   <div class="cara" id="ca1">{"".join(f'<div class="ba {"v" if k == 3 else ""}" id="ba{k}" style="left:{74 + k * 126}px;height:{h}px"></div>' for k, h in enumerate([120, 176, 150, 244, 206, 280]))}<svg class="g" viewBox="0 0 900 420"><path class="li lv" pathLength="100" d="M80 268 L246 212 L372 236 L498 140 L624 176 L820 60"/><path class="li lv" pathLength="100" d="M768 54 L824 56 L816 112"/></svg></div>
   <div class="cara" id="ca2"><div id="est2" class="es"><svg viewBox="0 0 100 100"><path d="M50 2 C54 34 66 46 98 50 C66 54 54 66 50 98 C46 66 34 54 2 50 C34 46 46 34 50 2 Z"/></svg></div>{"".join(f'<div class="sk" id="sk{k}" style="top:{102 + k * 62}px;width:{w}px"></div>' for k, w in enumerate([560, 480, 540, 300]))}</div></div></div>

<div class="esc claro" id="s4">{bg("e0", "CRM", 150, 280, "vo")}{sm("e1", "para gestionar", 430, "os", 70)}{bg("e2", "clientes", 500, 216, "os")}
  <div id="lap"><img src="assets/img/crm-portatil-habita.jpg" alt="Panel CRM Habby de Habita.pe en un portátil"></div><div class="ch" id="ch0" style="left:90px;top:1310px">nuevo cliente</div><div class="ch" id="ch1" style="left:570px;top:860px">visita agendada</div><div class="ch" id="ch2" style="left:520px;top:1395px">en seguimiento</div>
  {bg("e3", "automatizar", 190, 176, "os")}{bg("e4", "procesos", 360, 222, "vo")}<div id="hilo"></div>{flujo}
  <div class="full noche" id="s4d" style="opacity:0">{bg("f0", "y chatbots", 190, 196, "vd")}{sm("f1", "que atienden", 405, size=80)}<div id="chat"><div class="bu" id="bu1">Hola, ¿el departamento sigue disponible?</div><div class="bu" id="bu2"><div class="av">{ISO}</div><div id="dots"><i></i><i></i><i></i></div><span id="b2t">¡Hola! Sí, sigue disponible. ¿Te agendo una visita?</span></div></div>
   <svg id="rel" viewBox="0 0 1080 1920" width="1080" height="1920">{ticks}</svg>{bg("f2", "24", 675, 480, "vd")}{bg("f3", "horas", 1385, 210)}{bg("f4", "por ti", 1570, 140, "vd")}</div></div>

<div class="esc" id="s5"><div class="full" id="c5">{vid("v5", "video/T5.mp4", C5, E[5]["duracion"], 4)}</div><div class="vt" id="vt5"></div>
  {sm("g0", "además, tendrás", 130, size=68)}{sm("g1", "a tu disposición", 208, size=68)}{bg("g2", "total", 285, 230, "vd")}{sm("g3", "una agencia de", 160, size=70)}{bg("g4", "marketing", 230, 218, "vd")}{sm("g5", "para promocionar tus", 175, size=70)}{bg("g6", "propiedades", 250, 178, "vd")}
  <div class="cf" id="cf0"><img src="assets/img/m1-dron.jpg" alt="Dron" style="object-position:78% 50%"></div><div class="cf" id="cf1"><img src="assets/img/m2-fotografo.jpg" alt="Fotógrafo con cámara 360" style="object-position:22% 50%"></div><div class="cf" id="cf2"><img src="assets/img/m3-lotes-3d.jpg" alt="Lotes en plano 3D" style="object-position:52% 50%"></div></div>

<div class="esc noche" id="s6"><div class="full" id="cre">{sm("i0", "para seguir", 560, size=84)}{bg("i1", "creciendo", 650, 228, "vd")}<svg class="cu" id="cu6" viewBox="0 0 1080 1920" width="1080" height="1920"><path pathLength="100" d="M120 1420 L360 1250 L540 1330 L930 990"/><path pathLength="100" d="M770 985 L935 985 L935 1150"/></svg></div>
  {panel(0, "capacitacion", 4.0, C6, lin("h0", "capacitación", 172))}{panel(1, "legal", 2.8, 30.4, lin("h1", "respaldo legal", 150))}{panel(2, "equipo", 1.8, 31.4333, lin("h2", "un equipo", 172) + lin("h3", "que te acompaña", 66, "sb"))}</div>

<div class="esc" id="s7"><div class="full" id="c7">{vid("v7", "video/T7.mp4", C7, E[7]["duracion"], 5)}<div class="vt" id="vt7"></div>{bg("j1", "únete", 165, 372, "vd")}<svg class="cu" id="cu7" viewBox="0 0 1080 1920" width="1080" height="1920"><path pathLength="100" d="M60 1010 L330 800 L560 880 L980 520"/><path pathLength="100" d="M830 512 L986 512 L986 668"/></svg>{bg("j5", "crecer", 165, 316, "vd")}{vid("v7s", "video/T7_sil.webm", C7, E[7]["duracion"], 6)}</div><div class="vb" id="vb7"></div>
  {sm("j0", "ya sabes,", 170, size=84)}<div class="on" id="on0"></div><div class="on" id="on1"></div><div id="ci7">{ISO}</div>{sm("j2", "al equipo de Habita.pe", 1290, size=78)}
  <div id="form"><div class="av">{ISO}</div><u>completa nuestro</u><b>formulario</b>{"".join(f'<div class="cam" id="cm{k}" style="top:{218 + k * 94}px"><i style="width:{w}px"></i>{CK}</div>' for k, w in enumerate([330, 440, 260]))}<div id="btn">enviar</div></div>
  {sm("j4", "y empieza a", 105, size=74)}{sm("j6", "con", 1130, size=74)}{bg("j7", "nosotros", 1205, 230)}</div>

<div class="full" id="bars">{bars}</div>
<div class="esc" id="cie"><img class="full" id="cii" src="assets/img/cierre.png" alt="Habita.pe Grupo Inmobiliario · Vende rápido · Compra inteligente · 928 240 004 / 917 442 678 · www.habita.pe"></div><div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" src="{AUDIO}" data-track-index="30"></audio></div>
<script>
  window.__timelines = window.__timelines || {{}}; const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }};
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  const SM = (id, t, st = .05) => ft("#" + id + " .i", {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .3, ease: "power3.out", stagger: st }}, t);
  const WD = (id, ts) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .3, ease: "power3.out" }}, ts[k]));
  const BG = (id, t, st = .02) => ft("#" + id + " .i", {{ opacity: 0, y: 70, scale: .86, filter: "blur(9px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .4, ease: "expo.out", stagger: st }}, t);
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: -34, filter: "blur(8px)", duration: .18, ease: "power2.in" }}, t));
  const ON = (id, a, b) => {{ tl.set("#" + id, {{ opacity: 1 }}, a); if (b) tl.set("#" + id, {{ opacity: 0 }}, b); }};
  const FA = (s, a, b, t, d = .28) => ft(s, {{ opacity: a }}, {{ opacity: b, duration: d }}, t);
  const FL = (t, o = .4, d = .25) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const CAM = (s, a, b, d, t, e = "none") => ft(s, a, Object.assign({{ duration: d, ease: e }}, b), t);
  const POP = (s, t, d = .4) => ft(s, {{ opacity: 0, scale: .5, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: d, ease: "back.out(1.6)" }}, t);
  const CHK = (s, t) => {{ ft(s + " .ck", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .28, ease: "power2.out" }}, t); }};
  const FLE = (s, g, t) => [1, 2].forEach(k => {{ const e = s + " path:nth-child(" + k + ")"; tl.set(e, {{ opacity: 1 }}, t + (k - 1) * g + .05); ft(e, {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .5, ease: "power2.inOut" }}, t + (k - 1) * g); }});
  const BARS = t => [0, 1, 2, 3, 4].forEach(k => {{ const s = "#br" + k; ft(s, {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: .24, ease: "power3.in" }}, t - .36 + k * .03); ft(s, {{ scaleY: 1, transformOrigin: "50% 0%" }}, {{ scaleY: 0, duration: .34, ease: "power3.out" }}, t + .02 + k * .04); }});

  // ---------- S1
  tl.set("#s1", {{ opacity: 0 }}, {C2}); CAM("#c1", {{ scale: 1.16, transformOrigin: "440px 420px" }}, {{ scale: 1.04 }}, .8, 0, "expo.out"); CAM("#c1", {{ scale: 1.04 }}, {{ scale: 1.08 }}, 1.6, .82);
  SM("a0", 0, 0); BG("a1", .34); FA("#vb1", 0, 1, .72); BG("a2", .76, .02); OUT("a0 a1 a2", 1.4); FA("#vt1", 1, 0, 1.45);
  WD("a3", [1.53, 1.65, 2.11, 2.38]); BG("a4", 2.49); CAM("#c1", {{ scale: 1.08 }}, {{ scale: 1.26 }}, .34, 2.43, "power3.inOut"); OUT("a3 a4", 2.9);
  CAM("#c1", {{ scale: 1.26 }}, {{ scale: 1 }}, .45, 2.94, "power3.inOut"); CAM("#c1", {{ scale: 1 }}, {{ scale: 1.05 }}, .84, 3.4); WD("a5", [3.0, 3.13]);
  [0, 1, 2, 3, 4].forEach(k => ft("#ec" + k, {{ opacity: 0, scaleY: 0, transformOrigin: "50% 100%" }}, {{ opacity: 1, scaleY: 1, duration: .42, ease: "expo.out" }}, 3.1 + k * .1)); BG("a6", 3.48, .03); BARS({C2});

  // ---------- S2 · Habita.pe → ecosistema
  ON("s2", {C2}, {C3}); CAM("#c2", {{ scale: 1.14, y: 0, clipPath: "inset(0px 0px 0px 0px round 0px)", transformOrigin: "540px 590px" }}, {{ scale: 1.03 }}, .6, {C2}, "expo.out"); CAM("#c2", {{ scale: 1.03 }}, {{ scale: 1.07 }}, 1.95, 4.84);
  FA("#vb2", 0, 1, 4.4); SM("b0", 4.42); ft("#lo2", {{ opacity: 0, y: 90, scale: .8 }}, {{ opacity: 1, y: 0, scale: 1, duration: .42, ease: "back.out(1.4)" }}, 4.5); ft("#lo2 i", {{ x: 0 }}, {{ x: 960, duration: .5, ease: "power2.inOut" }}, 4.7);
  OUT("b0 lo2", 5.0); WD("b1", [5.12, 5.6, 5.92]); BG("b2", 6.07); OUT("b1 b2", 6.74); FA("#vb2", 1, 0, 6.74, .2);
  CAM("#c2", {{ scale: 1.07, y: 0, clipPath: "inset(0px 0px 0px 0px round 0px)" }}, {{ scale: .75, y: 490, clipPath: "inset(180px 240px 920px 240px round 72px)" }}, .55, 6.8, "power3.inOut");
  SM("b3", 6.98, .16); BG("b4", 7.36); BG("b5", 7.76); ft(".cb", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .45, ease: "power2.out", stagger: .07 }}, 7.24);
  [0, 3, 1, 4, 2, 5].forEach((n, k) => POP("#no" + n, 7.1 + k * .11)); OUT("b3 b4 b5", 8.42); SM("b6", 8.56); BG("b7", 8.86);
  tl.set(".cp", {{ opacity: 1 }}, 8.8); ft(".cp", {{ strokeDashoffset: 18 }}, {{ strokeDashoffset: -100, duration: .55, ease: "power1.in", stagger: .05, repeat: 1 }}, 8.82); ft("#aro", {{ opacity: 0, scale: .96 }}, {{ opacity: 1, scale: 1, duration: .35, ease: "back.out(2)" }}, 9.3);
  ft(".nc", {{ scale: 1 }}, {{ scale: 1.1, duration: .14, yoyo: true, repeat: 1, stagger: .05 }}, 8.86); BG("b8", 9.82);
  OUT("b6 b7 b8", 10.16); tl.to(".no, #aro, #cab", {{ opacity: 0, duration: .15 }}, 10.12); CAM("#c2", {{ scale: .75, y: 490, clipPath: "inset(180px 240px 920px 240px round 72px)", filter: "blur(0px)" }}, {{ scale: 1.2, y: 0, clipPath: "inset(0px 0px 0px 0px round 0px)", filter: "blur(10px)" }}, .3, 10.1, "power3.in");

  // ---------- S3 · herramientas: un panel que gira y cambia de función
  ON("s3", {C3}, {C4}); CAM("#c3", {{ scale: 1.22, filter: "blur(10px)", transformOrigin: "540px 700px" }}, {{ scale: 1, filter: "blur(0px)" }}, .5, {C3}, "expo.out"); CAM("#c3", {{ scale: 1 }}, {{ scale: 1.04 }}, 3.4, 10.92); FA("#vt3", 0, 1, {C3}, .2);
  BG("d0", 10.48); BG("d1", 11.42); ft("#pan", {{ opacity: 0, y: 260, scale: .9, rotationX: 0, transformPerspective: 1500 }}, {{ opacity: 1, y: 0, scale: 1, duration: .5, ease: "expo.out" }}, 10.62); tl.set("#ca0", {{ opacity: 1 }}, 10.5); tl.set("#ran i, #sc", {{ scaleX: 0 }}, 10.4);
  ft("#ca0 .li", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .5, ease: "power2.inOut", stagger: .15 }}, 10.72); tl.set("#scan", {{ opacity: 1 }}, 11.2); ft("#scan", {{ y: 0 }}, {{ y: 290, duration: .5, ease: "sine.inOut", yoyo: true, repeat: 1 }}, 11.2); tl.set("#scan", {{ opacity: 0 }}, 12.2);
  ft("#ran i", {{ scaleX: 0 }}, {{ scaleX: .72, duration: .7, ease: "power3.inOut" }}, 11.42); ft("#per", {{ x: 0 }}, {{ x: 272, duration: .7, ease: "power3.inOut" }}, 11.42);
  const GIRO = (a, b, t) => {{ ft("#pan", {{ rotationX: 0 }}, {{ rotationX: 88, duration: .16, ease: "power2.in" }}, t); tl.set(a, {{ opacity: 0 }}, t + .16); tl.set(b, {{ opacity: 1 }}, t + .16); ft("#pan", {{ rotationX: -88 }}, {{ rotationX: 0, duration: .36, ease: "expo.out" }}, t + .17); }};
  OUT("d0 d1", 12.62); GIRO("#ca0", "#ca1", 12.66); WD("d2", [12.8, 13.2]); BG("d3", 13.58); tl.set(".ba", {{ scaleY: 0 }}, 12.7); ft(".ba", {{ scaleY: 0 }}, {{ scaleY: 1, duration: .45, ease: "expo.out", stagger: .06 }}, 12.86); ft("#ca1 .li", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .5, ease: "power2.inOut", stagger: .4 }}, 13.1);
  OUT("d2 d3", 13.9); GIRO("#ca1", "#ca2", 13.94); WD("d4", [14.0, 14.5]); BG("d5", 14.76); BG("d6", 15.42); tl.set(".sk", {{ scaleX: 0 }}, 13.9); ft(".sk", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .5, ease: "power2.out", stagger: .16 }}, 14.6); ft("#est2", {{ scale: .3, rotation: -140 }}, {{ scale: 1, rotation: 0, duration: .7, ease: "power3.out" }}, 14.2); tl.to("#est2", {{ scale: .82, duration: .45, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 15);
  ft("#est", {{ opacity: 0, scale: 0, rotation: -120 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: .5, ease: "power3.out" }}, 14.8); CAM("#c3", {{ scale: 1.04 }}, {{ scale: 1.1 }}, 1.6, 14.35);
  OUT("d4 d5 d6 est", 15.98); tl.to("#pan", {{ scale: 2.6, opacity: 0, filter: "blur(12px)", duration: .22, ease: "power3.in" }}, 15.95); tl.to("#c3", {{ scale: 1.3, filter: "blur(12px)", duration: .2, ease: "power3.in" }}, 15.97);

  // ---------- S4 · CRM (sale de la pantalla del portátil), procesos, chatbots, 24 horas
  ON("s4", {C4}, {C5} + .55); ft("#lap", {{ opacity: 1, y: -160, scale: 2.1 }}, {{ opacity: 1, y: 0, scale: 1, duration: .75, ease: "expo.out" }}, {C4}); ft("#lap img", {{ scale: 2.7, transformOrigin: "56% 48%" }}, {{ scale: 1.25, transformOrigin: "56% 48%", duration: .85, ease: "expo.out" }}, {C4}); tl.to("#lap img", {{ scale: 1.12, duration: 1.3, ease: "none" }}, 17.03);
  BG("e0", 16.37, .04); WD("e1", [16.62, 16.72]); BG("e2", 17.64); POP("#ch0", 17.1); POP("#ch1", 17.42); POP("#ch2", 17.78);
  OUT("e0 e1 e2", 18.24); tl.to("#lap, #ch0, #ch1, #ch2", {{ x: -1150, rotation: -5, duration: .34, ease: "power3.in", stagger: .02 }}, 18.16); BG("e3", 18.4); BG("e4", 19.26);
  tl.set("#hilo", {{ scaleY: 0 }}, {C4}); tl.set(".fj > i", {{ scaleX: 0 }}, {C4}); ft("#hilo", {{ scaleY: 0 }}, {{ scaleY: 1, duration: .8, ease: "power1.inOut" }}, 18.75);
  [0, 1, 2].forEach(k => {{ const s = "#fj" + k, t = 18.42 + k * .1, c = 18.86 + k * .27; ft(s, {{ opacity: 0, x: 700, rotation: 4 }}, {{ opacity: 1, x: 0, rotation: 0, duration: .5, ease: "expo.out" }}, t); ft(s + " > i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .24, ease: "power2.out" }}, c); tl.to(s + " .nu span", {{ opacity: 0, scale: .4, duration: .12 }}, c + .08); CHK(s, c + .12); ft(s + " .nu", {{ scale: 1 }}, {{ scale: 1.14, duration: .12, yoyo: true, repeat: 1 }}, c + .1); }});
  tl.set("#s4d", {{ opacity: 1 }}, 19.74); ft("#s4d", {{ clipPath: "circle(0px at 197px 1285px)" }}, {{ clipPath: "circle(1700px at 197px 1285px)", duration: .42, ease: "power2.inOut" }}, 19.74);
  tl.set(".fj, #hilo, #e3, #e4", {{ opacity: 0 }}, 20.1);
  tl.set(".tk", {{ opacity: 0 }}, 19.7); BG("f0", 19.94); WD("f1", [20.56, 20.66]); POP("#bu1", 19.92, .35); POP("#bu2", 20.24, .35); tl.set("#b2t", {{ opacity: 0 }}, 19.7); [0, 1, 2].forEach(k => ft("#dots i:nth-child(" + (k + 1) + ")", {{ y: 0 }}, {{ y: -16, duration: .08, yoyo: true, repeat: 1 }}, 20.3 + k * .05)); tl.set("#dots", {{ opacity: 0 }}, 20.52); FA("#b2t", 0, 1, 20.52, .15);
  OUT("f0 f1", 21.2); ft("#chat", {{ y: 0, scale: 1, transformOrigin: "540px 640px" }}, {{ y: -524, scale: .74, duration: .45, ease: "power3.inOut" }}, 21.18);
  tl.set(".tk", {{ opacity: .16 }}, 21.3); tl.to(".tk", {{ opacity: 1, duration: .1, stagger: .038 }}, 21.36); ft("#rel", {{ scale: .7, rotation: -40, transformOrigin: "540px 920px" }}, {{ scale: 1, rotation: 0, duration: .8, ease: "expo.out" }}, 21.3); BG("f2", 21.4, .06); BG("f3", 21.92, .03); BG("f4", 22.46, .03);
  tl.to("#s4d", {{ scale: 1.7, transformOrigin: "540px 920px", duration: .5, ease: "power3.in" }}, {C5} - .1);

  // ---------- S5 · iris desde el reloj
  ON("s5", {C5}, {C6} + .3); ft("#s5", {{ clipPath: "circle(40px at 540px 920px)" }}, {{ clipPath: "circle(1500px at 540px 920px)", duration: .5, ease: "power3.inOut" }}, {C5}); CAM("#c5", {{ scale: 1.3, transformOrigin: "540px 0px" }}, {{ scale: 1.1 }}, .7, {C5}, "expo.out"); CAM("#c5", {{ scale: 1.1 }}, {{ scale: 1.13 }}, 2.1, 23.66); FA("#vt5", 0, 1, {C5}, .3);
  WD("g0", [23.1, 23.52]); WD("g1", [24.1, 24.18, 24.3]); BG("g2", 25.42, .035); CAM("#c5", {{ scale: 1.13 }}, {{ scale: 1.2 }}, .16, 25.76, "power2.in"); OUT("g0 g1 g2", 25.74); CAM("#c5", {{ scale: 1.2 }}, {{ scale: 1.1 }}, .4, 25.92, "expo.out"); CAM("#c5", {{ scale: 1.1 }}, {{ scale: 1.13 }}, 2.8, 26.34);
  WD("g3", [25.92, 26.24, 26.48]); BG("g4", 26.67); OUT("g3 g4", 27.1); WD("g5", [27.28, 27.38, 28.0]); BG("g6", 28.34);
  const P = {{ transformPerspective: 1700 }}, EN = (s, t) => {{ ft(s, {{ ...P, opacity: 0, x: 620, rotationY: -62, scale: .8 }}, {{ opacity: 1, x: 0, rotationY: 0, scale: 1, duration: .5, ease: "expo.out" }}, t); ft(s + " img", {{ scale: 1.2 }}, {{ scale: 1.03, duration: 1.4, ease: "power2.out" }}, t); }}, AT = (s, t, x, z) => {{ tl.to(s, {{ x: x, rotationY: 34, scale: z, filter: "brightness(.62)", duration: .5, ease: "expo.out" }}, t); }};
  EN("#cf0", 26.98); EN("#cf1", 27.66); AT("#cf0", 27.66, -330, .84); EN("#cf2", 28.34); AT("#cf1", 28.34, -330, .84); tl.to("#cf0", {{ x: -560, scale: .7, opacity: 0, duration: .5, ease: "expo.out" }}, 28.34);

  // ---------- S6 · la pantalla se reparte: capacitación / respaldo legal / equipo
  ON("s6", {C6}, {C7}); ft("#s6", {{ y: 1920 }}, {{ y: 0, duration: .34, ease: "expo.out" }}, {C6}); tl.to("#s5", {{ y: -500, duration: .3, ease: "power2.out" }}, {C6});
  ft("#pv0", {{ scale: 3.5 }}, {{ scale: 3.1, duration: 1.2, ease: "power2.out" }}, {C6}); ft("#pv0", {{ scale: 3.1 }}, {{ scale: 1.6, duration: .5, ease: "power3.inOut" }}, 30.38); ft("#pv0", {{ scale: 1.6 }}, {{ scale: 1.03, duration: .5, ease: "power3.inOut" }}, 31.4);
  ft("#pa0", {{ height: 1920 }}, {{ height: 955, duration: .5, ease: "power3.inOut" }}, 30.38); ft("#pa1", {{ top: 1920, height: 960 }}, {{ top: 965, height: 955, duration: .5, ease: "power3.inOut" }}, 30.38); ft("#pv1", {{ scale: 2.3 }}, {{ scale: 1.55, duration: .9, ease: "power3.out" }}, 30.4);
  ft("#pa0", {{ height: 955 }}, {{ height: 633, duration: .5, ease: "power3.inOut" }}, 31.4); ft("#pa1", {{ top: 965, height: 955 }}, {{ top: 643, height: 633, duration: .5, ease: "power3.inOut" }}, 31.4); ft("#pv1", {{ scale: 1.55 }}, {{ scale: 1.03, duration: .5, ease: "power3.inOut" }}, 31.4); ft("#pa2", {{ top: 1920, height: 640 }}, {{ top: 1286, height: 634, duration: .5, ease: "power3.inOut" }}, 31.4); ft("#pv2", {{ scale: 1.7 }}, {{ scale: 1.03, duration: .9, ease: "power3.out" }}, 31.42);
  BG("h0", 29.38); BG("h1", 30.5); BG("h2", 31.62); SM("h3", 31.94, .12); [[0, 29.75], [1, 30.95], [2, 32.0]].forEach(([k, t]) => {{ POP("#oc" + k, t, .35); CHK("#oc" + k, t + .1); }});
  tl.to("#pa0", {{ y: -700, duration: .36, ease: "power3.in" }}, 32.7); tl.to("#pa2", {{ y: 700, duration: .36, ease: "power3.in" }}, 32.7); tl.to("#pa1", {{ scaleY: 0, opacity: 0, duration: .3, ease: "power3.in" }}, 32.72);
  WD("i0", [32.94, 33.13]); BG("i1", 33.38); FLE("#cu6", .3, 33.12); BARS({C7});

  // ---------- S7 · únete
  tl.set("#s7", {{ opacity: 1 }}, {C7}); tl.set("#s7", {{ opacity: 0 }}, {FIN} + .2); CAM("#c7", {{ scale: 1.22, transformOrigin: "560px 560px" }}, {{ scale: 1.02 }}, .7, {C7}, "expo.out"); CAM("#c7", {{ scale: 1.02 }}, {{ scale: 1.07 }}, 1.7, 34.75); FA("#vt7", 0, 1, {C7}, .2);
  WD("j0", [34.05, 34.48]); OUT("j0", 34.82); BG("j1", 34.95, .04); OUT("j1", 36.02); FA("#vt7", 1, 0, 36.02); FA("#vb7", 0, 1, 35.15); WD("j2", [35.21, 35.55, 35.9, 36.19]);
  CAM("#c7", {{ scale: 1.07 }}, {{ scale: 1.2 }}, .4, 36.1, "power3.inOut"); CAM("#c7", {{ scale: 1.2 }}, {{ scale: 1.23 }}, 2.3, 36.52);
  ft("#ci7", {{ opacity: 0, scale: .3 }}, {{ opacity: 1, scale: 1, duration: .45, ease: "back.out(1.7)" }}, 36.17); ft("#ci7 svg", {{ rotation: -25, scale: .6, transformOrigin: "50% 50%" }}, {{ rotation: 0, scale: 1, duration: .5, ease: "back.out(1.7)" }}, 36.22); [0, 1].forEach(k => ft("#on" + k, {{ opacity: .9, scale: .95 }}, {{ opacity: 0, scale: 1.75, duration: .7, ease: "power2.out" }}, 36.4 + k * .2));
  OUT("j2", 37.1); tl.set("#form", {{ opacity: 1 }}, 37.2); ft("#form", {{ clipPath: "circle(135px at 465px 135px)" }}, {{ clipPath: "circle(1000px at 465px 135px)", duration: .5, ease: "power3.inOut" }}, 37.2); tl.to("#ci7", {{ opacity: 0, scale: .5, duration: .25, ease: "power2.in" }}, 37.22);
  tl.set(".cam i", {{ scaleX: 0 }}, 37); ft("#form u", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: .3, ease: "power3.out" }}, 37.36); ft("#form b", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: .35, ease: "expo.out" }}, 37.86);
  [0, 1, 2].forEach(k => {{ const s = "#cm" + k, t = 37.62 + k * .22; ft(s + " i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .26, ease: "power1.inOut" }}, t); CHK(s, t + .22); }}); ft("#btn", {{ scale: 1 }}, {{ scale: .93, duration: .09, yoyo: true, repeat: 1 }}, 38.5); tl.to("#form", {{ y: 900, rotation: 6, opacity: 0, duration: .32, ease: "power3.in" }}, 38.66); FA("#vb7", 1, 0, 38.7);
  CAM("#c7", {{ scale: 1.23 }}, {{ scale: 1 }}, .45, 38.82, "power3.inOut"); CAM("#c7", {{ scale: 1 }}, {{ scale: 1.05 }}, 1.8, 39.28); FA("#vt7", 0, 1, 38.85); WD("j4", [38.86, 38.95, 39.28]); BG("j5", 39.38, .035); FLE("#cu7", .35, 39.42);
  FA("#vb7", 0, 1, 39.85); SM("j6", 39.97); BG("j7", 40.4);

  // ---------- cierre oficial
  tl.set("#cie", {{ opacity: 1 }}, 40.8); ft("#cie", {{ clipPath: "circle(0px at 540px 1320px)" }}, {{ clipPath: "circle(1480px at 540px 1320px)", duration: .42, ease: "power3.inOut" }}, 40.8); ft("#cii", {{ scale: 1.14 }}, {{ scale: 1, duration: .9, ease: "expo.out" }}, 40.9); tl.to("#cii", {{ scale: 1.035, duration: {TOTAL} - 41.85, ease: "none" }}, 41.82);
  window.__timelines["main"] = tl;
</script></body></html>
"""
(R / "index.html").write_text(html.replace('"#ran i, #sc"', '"#ran i"')); print("ok", TOTAL)
