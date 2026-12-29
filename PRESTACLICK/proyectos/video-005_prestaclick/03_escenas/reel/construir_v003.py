"""Vídeo 5 de Prestaclick, v003 (29-12-2026): «mejora ese con referencia al último que sacamos, mejorando efectos, transiciones y más». Genera index.html.
Uso (desde 03_escenas/reel): python3 construir_v003.py. Tiempos: 01_transcripcion/palabras_montaje.json. La base (tomas, cámara y transiciones) sale de ../../montar_v003.py y los objetos 3D de ../../02_recursos/3d.
Dirección: Rubik; frase pequeña + palabra grande sincronizada con la voz (blanco / lima #DEF989) y la palabra clave en la caja lima del logo; azul noche #021242, azul #002BE8, lavanda #CAD2F8, crema #F8F7F4. Todo lo que cuenta la voz es un objeto 3D de marca que además hace la transición.
Se mantiene lo pedido en la v002: sin animación de la «P» al final, música del usuario, voz más alta. Sin cifras inventadas: solo el contacto de la imagen de cierre."""
import json, pathlib, sys
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
R = pathlib.Path(__file__).parent; TOTAL = 27.3; AUDIO = "assets/audio/mezcla_v003.wav"; f = lambda n: n / 30
TF = instancer.instantiateVariableFont(TTFont(R / "assets/fonts/Rubik-variable.ttf"), {"wght": 800}); CM, HM = TF.getBestCmap(), TF["hmtx"]
def cabe(s, px, ancho, tr=-.035): return min(px, int(ancho / (sum(HM[CM.get(ord(c), CM[97])][0] for c in s) / TF["head"].unitsPerEm + tr * len(s))))
def vid(id_, src, a, b, tr, st="", cls="full"): return f'<video id="{id_}" class="clip {cls}" data-start="{round(f(a), 4)}" data-duration="{round(f(b - a), 4)}" data-media-start="0" src="assets/video/{src}" muted playsinline data-track-index="{tr}" style="{st}"></video>'
def d3(n, a, b, tr, x, y, w, h): return vid("o_" + n, f"v3_{n}.webm", a, b, tr, f"left:{x}px;top:{y}px;width:{w}px;height:{h}px", "obj")
def caja(id_, n, a, b, tr, x, y, w, h, st=""): return f'<div class="ic" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;{st}">{vid(id_ + "v", f"v3_{n}.webm", a, b, tr, "", "")}</div>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w"><span class="i">{"&nbsp;" if c == " " else c}</span></span>' for c in s)
def sm(id_, s, y=140, x="", size=74): return f'<div class="t sm {x}" id="{id_}" style="top:{y}px;font-size:{cabe(s, size, 940, -.01)}px" data-layout-allow-overlap>{pal(s)}</div>'
def bg(id_, s, y=215, size=230, x="", an=960): return f'<div class="t bg {x}" id="{id_}" data-px="{cabe(s, size, an)}" data-y="{y}" style="top:{y}px;font-size:{cabe(s, size, an)}px" data-layout-allow-overlap data-layout-allow-occlusion>{let(s)}</div>'
def ch(id_, s, y=230, size=170, an=820): return f'<div class="t cw" id="{id_}" style="top:{y}px" data-layout-allow-overlap><div class="ch" style="font-size:{cabe(s, size, an)}px">{let(s)}</div></div>'
def pil(id_, s, y, x, w, n, a, tr): return f'<div class="pil" id="{id_}" style="left:{x}px;top:{y}px;width:{w}px"><div class="pic" id="{id_}i">{vid(id_ + "v", f"v3_{n}.webm", a, 383, tr, "", "")}</div><span>{s}</span></div>'
ONDA = lambda cx, cy, rs, an, id_, w=14, col="#DEF989": f'<svg id="{id_}" class="full on" viewBox="0 0 1080 1920">' + "".join(f'<path d="{arco(cx, cy, r, a, b)}" stroke="{col}" stroke-width="{w}"/>' for r in rs for a, b in an) + "</svg>"
import math
def arco(cx, cy, r, a, b): p = lambda t: f"{cx + r * math.cos(math.radians(t)):.1f} {cy - r * math.sin(math.radians(t)):.1f}"; return f"M{p(a)} A{r} {r} 0 0 0 {p(b)}"
TIC = "".join(f'<line x1="{540 + 452 * math.sin(math.radians(k * 6)):.1f}" y1="{1190 - 452 * math.cos(math.radians(k * 6)):.1f}" x2="{540 + (486 if k % 5 else 506) * math.sin(math.radians(k * 6)):.1f}" y2="{1190 - (486 if k % 5 else 506) * math.cos(math.radians(k * 6)):.1f}" stroke-width="{6 if k % 5 else 11}"/>' for k in range(60))
BOL = [(44, 700, 62, "a"), (1040, 596, 40, "l"), (66, 1040, 34, "l"), (1046, 1330, 84, "a"), (120, 1640, 96, "l"), (930, 1690, 60, "a"), (560, 1800, 44, "a"), (1000, 116, 34, "a"), (96, 128, 26, "l")]
ESF = "".join(f'<i class="bo {c}" id="bo{k}" style="left:{x - r}px;top:{y - r}px;width:{2 * r}px;height:{2 * r}px"></i>' for k, (x, y, r, c) in enumerate(BOL))

html = f"""<!doctype html>
<html lang="es" data-resolution="portrait"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<title>Prestaclick — ¿Necesitas un poco de dinero extra? (vídeo 5, v003)</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
  @font-face {{ font-family: "Rubik"; src: url("assets/fonts/Rubik-variable.ttf") format("truetype"); font-weight: 300 900; font-display: block; }}
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #021242; }}
  #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; font-family: "Rubik", sans-serif; background: #021242; }}
  .full {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }} .obj {{ position: absolute; }} video, img {{ object-fit: cover; }}
  .t {{ position: absolute; left: 0; width: 1080px; text-align: center; color: #fff; white-space: nowrap; }}
  .sm {{ font-weight: 600; letter-spacing: -.012em; line-height: 1.12; text-shadow: 0 2px 16px rgba(2,18,66,.72), 0 1px 4px rgba(2,18,66,.5); }}
  .bg {{ font-weight: 800; letter-spacing: -.035em; line-height: 1.02; transform-origin: 50% 0%; }} .bg .i {{ text-shadow: 0 8px 34px rgba(2,18,66,.55), 0 2px 6px rgba(2,18,66,.35); }}
  .w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; }}
  .li {{ color: #DEF989; }} .nv {{ color: #021242; }} .az {{ color: #002BE8; }} .nv.sm, .nv .i, .az .i {{ text-shadow: none; }}
  .ch {{ display: inline-block; padding: .05em .2em .1em; border-radius: .17em; background: #DEF989; color: #021242; font-weight: 800; letter-spacing: -.035em; line-height: 1.02; box-shadow: 0 18px 44px rgba(2,18,66,.36); opacity: 0; transform: rotate(-2.5deg); }}
  .vt {{ position: absolute; left: 0; top: 0; width: 1080px; height: 640px; background: linear-gradient(180deg, rgba(2,18,66,.74), rgba(2,18,66,.58) 46%, rgba(2,18,66,.2) 80%, rgba(2,18,66,0)); opacity: 0; }}
  .ic {{ position: absolute; opacity: 0; }} .ic video, .pic video {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: contain; }}
  .on path {{ fill: none; stroke-linecap: round; opacity: 0; }}
  /* escena gráfica clara */
  #g4 {{ background: radial-gradient(62% 42% at 50% 62%, #ffffff 0%, #f3f5ff 40%, #dfe5ff 74%, #c3cefb 100%); opacity: 0; overflow: hidden; }}
  #dia line {{ stroke: #b4c0f6; stroke-linecap: round; }} #dia {{ opacity: 0; }}
  .bo {{ position: absolute; border-radius: 50%; }} .bo.a {{ background: radial-gradient(circle at 34% 28%, #9db0ff 0%, #3f63ff 34%, #002BE8 66%, #0019a0 100%); }} .bo.l {{ background: radial-gradient(circle at 34% 28%, #fbffe6 0%, #DEF989 46%, #b7db55 100%); }}
  .som {{ position: absolute; left: 190px; width: 700px; height: 130px; border-radius: 50%; background: radial-gradient(50% 50% at 50% 50%, rgba(2,18,66,.34), rgba(2,18,66,0)); opacity: 0; }}
  .pil {{ position: absolute; height: 132px; border-radius: 66px; background: #fff; box-shadow: 0 22px 50px rgba(2,18,66,.22), inset 0 -5px 0 rgba(202,210,248,.8); color: #021242; font-weight: 700; font-size: 72px; letter-spacing: -.02em; line-height: 124px; opacity: 0; }} .pil span {{ position: absolute; left: 164px; top: 0; }}
  .pic {{ position: absolute; left: 4px; top: -14px; width: 156px; height: 156px; }}
  /* logo, contacto y cierre */
  #plo {{ position: absolute; left: 130px; top: 196px; width: 820px; height: 262px; border-radius: 64px; background: #fff; box-shadow: 0 30px 74px rgba(2,18,66,.42); opacity: 0; overflow: hidden; }} #plo img {{ position: absolute; left: 60px; top: 50px; width: 700px; height: 162px; object-fit: contain; }}
  #plo b {{ position: absolute; left: -190px; top: -60px; width: 100px; height: 390px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(202,210,248,0), rgba(202,210,248,.7), rgba(202,210,248,0)); }}
  #num {{ position: absolute; left: 150px; top: 1236px; width: 780px; height: 168px; border-radius: 84px; background: linear-gradient(160deg, #2c54ff, #002BE8 46%, #0020b4); box-shadow: 0 30px 70px rgba(2,18,66,.45), inset 0 3px 0 rgba(255,255,255,.3); color: #fff; font-weight: 700; font-size: 92px; letter-spacing: .005em; line-height: 166px; text-align: center; padding-left: 60px; opacity: 0; }} #num .i {{ transform-origin: 50% 80%; }}
  #cie, #ri1, #ri2 {{ opacity: 0; }} #cie {{ background: #F8F7F4; }} #ri1 {{ background: #DEF989; }} #ri2 {{ background: #002BE8; }}
  #flash {{ background: #fff; opacity: 0; pointer-events: none; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
{vid("base", "base_v003.mp4", 0, 716, 0)}
<div class="vt" id="vt"></div>

<!-- detrás de ella: palabra, dinero, siluetas -->
{bg("c1", "liquidez?", 236, 236, "li")}{bg("g1", "mejor", 250, 310, "li")}
{d3("cinta_a", 185, 242, 1, 0, 780, 1080, 780)}{d3("torres", 648, 718, 2, 0, 700, 1080, 1220)}
{vid("sil3", "sil_0185.webm", 185, 243, 3)}{vid("sil5", "sil_0439.webm", 439, 472, 3)}{vid("sil6", "sil_0648.webm", 648, 716, 3)}

<!-- delante -->
{d3("cartera", 32, 86, 4, 40, 620, 1000, 1300)}{d3("recibo", 102, 137, 5, 120, 700, 840, 1220)}{d3("carrito", 141, 181, 6, 0, 860, 1080, 980)}{d3("cinta_d", 185, 242, 7, 0, 780, 1080, 780)}
{caja("est", "estrella", 441, 471, 8, 26, 566, 366, 366)}{d3("balanza", 466, 533, 9, 60, 400, 960, 1520)}
<div id="okk"><svg viewBox="0 0 100 100"><path id="ckk" pathLength="100" d="M24 52 L43 71 L77 32"/></svg></div>
{ONDA(536, 852, (150, 210, 270), ((-30, 14), (166, 210)), "sen")}
{d3("cadena", 553, 587, 10, 0, 960, 1080, 740)}
<div id="num">{let("917 661 758")}</div>{caja("bur", "burbuja", 620, 660, 11, 14, 1036, 380, 380)}

<!-- escena gráfica -->
<div class="full" id="g4"><svg class="full" viewBox="0 0 1080 1920" id="aro"><g fill="none" stroke="#ffffff"><circle cx="540" cy="1190" r="560" stroke-width="3" opacity=".9"/><circle cx="540" cy="1190" r="720" stroke-width="3" opacity=".7"/><circle cx="540" cy="1190" r="900" stroke-width="3" opacity=".5"/></g></svg>
  <svg class="full" viewBox="0 0 1080 1920" id="dia">{TIC}<circle id="lap" pathLength="100" cx="540" cy="1190" r="430" fill="none" stroke="#002BE8" stroke-width="12" stroke-linecap="round" stroke-dasharray="0 100" transform="rotate(-90 540 1190)"/></svg>{ESF}
  <div class="som" id="so1" style="top:1500px"></div>{ONDA(540, 1130, (400, 466, 532), ((-8, 42), (138, 188)), "son", 16, "#002BE8")}</div>
{d3("crono", 234, 308, 12, 60, 600, 960, 1320)}{d3("timbre", 306, 383, 13, 80, 0, 1000, 1920)}
{pil("p0", "rápida", 540, 116, 470, "rayo", 341, 14)}{pil("p1", "personalizada", 700, 270, 704, "persona", 353, 15)}

<div class="full" id="txt">
  {sm("a0", "¡oye,", 150, size=96)}{bg("a1", "tú!", 215, 330, "li")}{sm("a2", "¿necesitas un poco de")}{bg("a3", "dinero", 212, 250)}{ch("a4", "extra?", 262, 220)}
  {sm("b0", "tal vez tienes un", 112)}{bg("b1", "gasto", 178, 230)}{bg("b2", "pendiente", 190, 200, "li")}{sm("b3", "¿necesitas hacer una", 112)}{bg("b4", "compra?", 178, 230, "li")}
  {sm("c0", "¿o simplemente necesitas", 150)}
  {sm("d0", "porque sabemos que tu", 206, "nv", 76)}{bg("d1", "tiempo", 280, 260, "nv")}{ch("d2", "vale", 356, 250)}{sm("e0", "te ofrecemos una", 206, "nv", 76)}{bg("e1", "atención", 284, 230, "az")}{sm("f0", "y sin", 214, "nv", 84)}{bg("f1", "complicaciones", 306, 170, "nv", 970)}{bg("f2", "innecesarias", 330, 190, "az", 960)}
  {sm("g0", "y lo", 196, size=96)}{sm("h0", "puedes", 130, size=80)}{bg("h1", "cotizar", 205, 250, "li")}{bg("h2", "tu artículo", 232, 200)}{sm("i0", "desde tu", 130, size=80)}{bg("i1", "celular", 208, 250, "li")}{sm("j0", "sin", 106, size=88)}{ch("j1", "compromiso", 252, 170, 860)}
  {sm("k0", "somos", 92, size=80)}{bg("l0", "escríbenos", 220, 220, "li")}{sm("m0", "y conoce cuánto podemos", 118)}{ch("m1", "prestarte", 262, 190)}
</div>
{d3("papeles", 374, 449, 16, 0, 0, 1080, 1920)}{d3("hero", 69, 94, 17, 0, 0, 1080, 1920)}

<div class="full" id="ri1"></div><div class="full" id="ri2"></div><div class="full" id="cie"><img class="full" id="ci" src="assets/img/cierre-prestaclick.png" alt="¡Te prestamos en un click! Obtén efectivo dejando tus artículos en garantía · Contáctanos 917 661 758 · Prestaclick"></div>
{caja("cur", "cursor", 690, 712, 18, 0, 0, 420, 420)}
<div class="full" id="flash"></div>
<audio id="mix" class="clip" data-start="0" data-duration="{TOTAL}" src="{AUDIO}" data-track-index="30"></audio>
</div>
<script>
  window.__timelines = window.__timelines || {{}};
  const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}; const $ = s => document.querySelector(s), F = n => n / 30;
  const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
  const SP = (id, ts) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 26, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .26, ease: "power3.out" }}, ts[k] - .03));      // cada palabra con su voz
  const BG = (id, t, st = .02) => ft("#" + id + " .i", {{ opacity: 0, y: 80, scale: .84, filter: "blur(9px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .4, ease: "expo.out", stagger: st }}, t - .04);
  const BGX = (id, t, d, st = .018) => ft("#" + id + " .i", {{ opacity: 0, x: 420 * d, skewX: -18 * d, filter: "blur(12px)" }}, {{ opacity: 1, x: 0, skewX: 0, filter: "blur(0px)", duration: .45, ease: "expo.out", stagger: {{ each: st, from: d > 0 ? "start" : "end" }} }}, t - .06);
  const BGR = (id, t, st = .03) => ft("#" + id + " .i", {{ opacity: 0, rotationX: -95, y: 34, transformPerspective: 700, transformOrigin: "50% 100%" }}, {{ opacity: 1, rotationX: 0, y: 0, duration: .46, ease: "back.out(1.5)", stagger: st }}, t - .05);
  const CH = (id, t, st = .022) => {{ const c = "#" + id + " .ch"; ft(c, {{ opacity: 0, scaleX: 0, scaleY: .7, rotation: -9, transformOrigin: "0% 60%" }}, {{ opacity: 1, scaleX: 1, scaleY: 1, rotation: -2.5, duration: .34, ease: "back.out(1.35)" }}, t - .05); ft("#" + id + " .i", {{ opacity: 0, y: 40, filter: "blur(6px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: .28, ease: "power3.out", stagger: st }}, t + .03); }};      // caja lima del logo
  const OUT = (ids, t) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, y: "-=34", filter: "blur(8px)", duration: .14, ease: "power2.in" }}, t));
  const LADO = (ids, t, d) => ids.split(" ").forEach(id => tl.to("#" + id, {{ opacity: 0, x: 780 * d, filter: "blur(16px)", duration: .2, ease: "power3.in" }}, t));
  const UP = (id, t, top = 126, px = 84) => {{ const e = $("#" + id), s = px / +e.dataset.px; tl.to(e, {{ scale: s, y: top - e.dataset.y, duration: .28, ease: "power3.inOut" }}, t); }};      // la palabra grande sube y deja sitio a la siguiente
  const VT = (t, o, d = .25) => tl.to("#vt", {{ opacity: o, duration: d, ease: "sine.inOut" }}, t), NO = (ids, t) => tl.set(ids, {{ opacity: 0 }}, t);
  const FL = (t, o = .5, d = .3) => ft("#flash", {{ opacity: o }}, {{ opacity: 0, duration: d, ease: "power2.out" }}, t);
  const ONDAS = (id, t, st = .07) => ["", ""].forEach((_, n) => document.querySelectorAll("#" + id + " path").forEach((p, k) => {{ ft(p, {{ opacity: 0 }}, {{ opacity: 1, duration: .1 }}, t + n * .34 + Math.floor(k / 2) * st); tl.to(p, {{ opacity: 0, duration: .2, ease: "power1.in" }}, t + n * .34 + Math.floor(k / 2) * st + .13); }}));

  // ---------- S1 · ¡oye, tú! ¿necesitas un poco de dinero extra?
  tl.set("#vt", {{ opacity: .8 }}, 0); SP("a0", [.02]); BG("a1", .42, .035); ft("#a1", {{ scale: 1.25 }}, {{ scale: 1, duration: .5, ease: "expo.out" }}, .4); OUT("a0 a1", .74); SP("a2", [.82, 1.09, 1.22, 1.49]); BG("a3", 1.62, .026); OUT("a2", 1.9); UP("a3", 1.88, 134, 104); CH("a4", 2.04); NO("#a3, #a4", F(84));

  // ---------- S2 · un gasto pendiente, una compra
  VT(F(86), 1, .01); SP("b0", [3.0, 3.03, 3.1, 3.41]); BG("b1", 3.51, .026); OUT("b0", 3.66); UP("b1", 3.64, 106, 92); BGR("b2", 3.76, .022); OUT("b1 b2", 4.12); SP("b3", [4.2, 4.85, 5.12]); BGX("b4", 5.28, 1); LADO("b3 b4", F(171), -1);

  // ---------- S3 · liquidez (la palabra pasa por detrás de su cabeza; el dinero gira a su alrededor)
  SP("c0", [6.0, 6.1, 6.73]); BG("c1", 7.36, .024); ft("#c1", {{ scale: 1.12 }}, {{ scale: 1, duration: .5, ease: "expo.out" }}, 7.32);

  // ---------- S4 · escena gráfica: se abre desde la moneda que se convierte en cronómetro
  const ci = (id, t, d, r0, r1, x, y, e) => ft(id, {{ clipPath: "circle(" + r0 + "px at " + x + "px " + y + "px)" }}, {{ clipPath: "circle(" + r1 + "px at " + x + "px " + y + "px)", duration: d, ease: e }}, t);
  tl.set("#g4", {{ opacity: 1 }}, F(236)); ci("#g4", F(236), .42, 60, 1420, 540, 1190, "power2.inOut"); OUT("c0 c1", 7.93); NO("#vt", F(250)); NO("#g4", F(438));
  ft("#aro circle", {{ scale: .6, transformOrigin: "50% 50%" }}, {{ scale: 1.06, duration: 6.2, ease: "power2.out", stagger: .08 }}, F(238)); ft("#dia", {{ opacity: 0, scale: .7, rotation: -40, transformOrigin: "540px 1190px" }}, {{ opacity: 1, scale: 1, rotation: 0, duration: .7, ease: "expo.out" }}, 8.2);
  ft("#lap", {{ strokeDasharray: "0 100" }}, {{ strokeDasharray: "26 74", duration: 1, ease: "none" }}, 8.2); ft("#lap", {{ strokeDasharray: "26 74" }}, {{ strokeDasharray: "100 0", duration: .52, ease: "power2.inOut" }}, 9.13); tl.to("#dia", {{ opacity: 0, scale: 1.3, duration: .24, ease: "power2.in" }}, 10.0);
  document.querySelectorAll(".bo").forEach((e, k) => {{ ft(e, {{ scale: 0, y: 160 }}, {{ scale: 1, y: 0, duration: .7, ease: "back.out(1.3)" }}, 8.06 + k * .035); tl.to(e, {{ y: (k % 2 ? 34 : -40), x: (k % 3 - 1) * 20, duration: 5.6, ease: "sine.inOut" }}, 8.8 + k * .035); }});
  SP("d0", [8.15, 8.38, 8.87, 9.08]); BG("d1", 9.22, .024); OUT("d0", 9.52); UP("d1", 9.5, 206, 110); CH("d2", 9.68); OUT("d1 d2", 10.0);
  ft("#so1", {{ opacity: 0, scaleX: .3 }}, {{ opacity: 1, scaleX: 1, duration: .16, ease: "power3.in" }}, F(310)); tl.to("#so1", {{ opacity: 0, scaleX: .4, duration: .2, ease: "power2.in" }}, F(374)); SP("e0", [10.1, 10.18, 10.68]); BG("e1", 10.87, .02); ONDAS("son", F(326));
  const PIL = (id, t, d) => {{ ft("#" + id, {{ opacity: 0, x: 620 * d, scaleX: .5, rotation: 7 * d }}, {{ opacity: 1, x: 0, scaleX: 1, rotation: -1.6 * d, duration: .5, ease: "back.out(1.25)" }}, t - .06); ft("#" + id + " span", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(-10% -5% -10% 0%)", duration: .36, ease: "power3.out" }}, t + .08); }};
  PIL("p0", 11.39, -1); PIL("p1", 11.79, 1); LADO("p0", 12.44, -1); LADO("p1", 12.48, 1); OUT("e0 e1", 12.42);
  SP("f0", [12.53, 12.63]); BG("f1", 12.87, .018); OUT("f0", 13.66); UP("f1", 13.64, 226, 96); BGR("f2", 13.78, .02);
  document.querySelectorAll("#f2 .i, #f1 .i").forEach((e, k) => tl.to(e, {{ x: ((k * 53) % 7 - 3) * 150 + 160, y: -260 - (k * 37) % 5 * 130, rotation: ((k * 29) % 9 - 4) * 34, opacity: 0, filter: "blur(5px)", duration: .42, ease: "power2.in" }}, 14.06 + (k % 12) * .012));      // el viento se lleva también las letras

  // ---------- S5 · cotizar el artículo desde el celular, sin compromiso
  VT(F(436), .85, .01); SP("g0", [14.76, 14.8]); BG("g1", 14.86, .024); ft("#est", {{ opacity: 0 }}, {{ opacity: 1, duration: .04 }}, F(441)); OUT("g0 g1", 15.4); SP("h0", [15.54]); BG("h1", 15.96, .022); OUT("h0", 16.36); UP("h1", 16.34, 122, 100); BGX("h2", 16.5, -1); OUT("h1 h2", 17.14); NO("#est", F(471));
  ft("#okk", {{ opacity: 0, scale: .2, rotation: -50 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: .4, ease: "back.out(1.8)" }}, 16.92); ft("#ckk", {{ strokeDashoffset: 100 }}, {{ strokeDashoffset: 0, duration: .26, ease: "power2.out" }}, 17.0); tl.to("#okk", {{ opacity: 0, scale: .4, y: 60, duration: .14, ease: "power2.in" }}, 17.28);
  SP("i0", [17.25, 17.68]); BG("i1", 17.8, .022); ONDAS("sen", F(531)); OUT("i0 i1", 18.36); SP("j0", [18.46]); CH("j1", 18.7, .018);
  tl.to("#j1 .ch", {{ keyframes: [{{ x: -16, rotation: -5.5, duration: .04 }}, {{ x: 14, rotation: .8, duration: .05 }}, {{ x: -8, rotation: -4, duration: .05 }}, {{ x: 0, rotation: -2.5, duration: .08 }}] }}, F(573)); tl.to("#j0, #j1", {{ scale: 1.7, y: -190, opacity: 0, filter: "blur(12px)", duration: .22, ease: "power2.in" }}, 19.3);

  // ---------- S6 · somos Prestaclick, escríbenos
  SP("k0", [19.66]); ft("#plo", {{ opacity: 0, scale: .3, rotation: -8, y: 120 }}, {{ opacity: 1, scale: 1, rotation: 0, y: 0, duration: .46, ease: "back.out(1.5)" }}, 19.9); ft("#pl1", {{ clipPath: "inset(0% 100% 0% 0%)", x: -30 }}, {{ clipPath: "inset(0% 45% 0% 0%)", x: 0, duration: .3, ease: "power3.out" }}, 20.0); ft("#pl2", {{ opacity: 0, scale: .4, rotation: -22, transformOrigin: "78% 50%" }}, {{ opacity: 1, scale: 1, rotation: 0, duration: .42, ease: "back.out(2)" }}, 20.2); ft("#plo b", {{ x: 0 }}, {{ x: 1240, duration: .5, ease: "power2.inOut" }}, 20.32); tl.to("#plo", {{ opacity: 0, scale: .7, y: -90, filter: "blur(8px)", duration: .16, ease: "power2.in" }}, 20.6); OUT("k0", 20.58);
  BGX("l0", 20.78, 1); ft("#num", {{ opacity: 0, scaleX: .24, scaleY: .7, x: -250 }}, {{ opacity: 1, scaleX: 1, scaleY: 1, x: 0, duration: .5, ease: "expo.out" }}, 20.84); ft("#num .i", {{ opacity: 0, y: 40, scale: .6 }}, {{ opacity: 1, y: 0, scale: 1, duration: .3, ease: "back.out(1.7)", stagger: .016 }}, 20.9); ft("#bur", {{ opacity: 0 }}, {{ opacity: 1, duration: .04 }}, F(620));
  OUT("l0", 21.3); tl.to("#num, #bur", {{ y: 420, opacity: 0, scale: .8, duration: .26, ease: "power3.in" }}, 21.73); SP("m0", [21.4, 21.47, 21.84, 22.23]); CH("m1", 22.7, .02);

  // ---------- cierre «en un click»: el cursor pulsa la palabra y la onda abre la imagen oficial
  const cx = {{CX}}, cy = {{CY}}; tl.set("#cur", {{ opacity: 1 }}, F(690)); ft("#cur", {{ x: 470, y: 760 }}, {{ x: 0, y: 0, duration: F(12), ease: "power3.out" }}, F(690)); tl.to("#m1 .ch", {{ scale: .9, duration: .07, yoyo: true, repeat: 1, ease: "power2.out" }}, F(703)); tl.set("#ri1, #ri2, #cie", {{ opacity: 1 }}, F(704));
  tl.set("#ri1, #ri2, #cie", {{ clipPath: "circle(0px at " + cx + "px " + cy + "px)" }}, F(704)); ci("#ri1", F(704), .36, 0, 1900, cx, cy, "power2.in"); ci("#ri2", F(706.5), .36, 0, 1900, cx, cy, "power2.in"); ci("#cie", F(709), .38, 0, 1900, cx, cy, "power2.in"); tl.to("#cur", {{ opacity: 0, scale: 1.5, duration: .1 }}, F(709)); NO("#ri1, #ri2", F(722));
  ft("#ci", {{ scale: 1.12 }}, {{ scale: 1, duration: 1.2, ease: "expo.out" }}, F(709)); NO("#m0, #m1", F(724));
  window.__timelines["main"] = tl;
</script></body></html>
"""
EXTRA = """  #okk { position: absolute; left: 476px; top: 1006px; width: 128px; height: 128px; border-radius: 50%; background: linear-gradient(160deg, #f1ffc2, #DEF989 50%, #b9d968); box-shadow: 0 16px 36px rgba(2,18,66,.42), inset 0 3px 0 rgba(255,255,255,.7); opacity: 0; } #okk svg { position: absolute; inset: 16px; width: 96px; height: 96px; } #okk path { fill: none; stroke: #021242; stroke-width: 13; stroke-linecap: round; stroke-linejoin: round; stroke-dasharray: 100; stroke-dashoffset: 100; }
</style>"""
TIP = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (131, 73)      # punta de la flecha dentro de su recuadro (medida en el render)
CX, CY = 640, 392
html = html.replace("</style>", EXTRA, 1).replace("{CX}", str(CX)).replace("{CY}", str(CY)).replace('id="cur" style="left:0px;top:0px;', f'id="cur" style="left:{CX - TIP[0]}px;top:{CY - TIP[1]}px;')
html = html.replace('<div class="full" id="txt">', '<div id="plo"><img id="pl1" src="assets/img/logo-prestaclick_transparente.png" alt="Prestaclick"><img id="pl2" src="assets/img/logo-prestaclick_transparente.png" alt="" style="clip-path:inset(-10% -5% -10% 55%)"><b></b></div>\n<div class="full" id="txt">', 1)
(R / "index.html").write_text(html); print("ok", TOTAL)
