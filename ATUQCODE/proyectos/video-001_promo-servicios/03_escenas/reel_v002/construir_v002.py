"""AtuqCode · vídeo 1, v002 navideña (23-12-2026). Pedido: «me gusta pero podrías darle el toque navideño […] al final no incluyas el número,
solo redes y demás». Misma edición que v001 con gorro, nieve, luces y regalos (3D propio), caja de música, «¡Feliz Navidad!» y cierre sin teléfono.
Uso (desde esta carpeta): python3 construir_v002.py"""
import json, pathlib, re, unicodedata
R = pathlib.Path(__file__).parent; P = R / "../.."; J = json.load(open(P / "01_transcripcion/palabras.json"))
W = J["palabras"]; V0 = J["inicio_voz"]
def nor(s): return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if c.isalnum())
def T(p, n=0):   # segundo del vídeo en que se dice la palabra p (n-ésima vez)
    return round([w["i"] for w in W if nor(w["t"]) == nor(p)][n] + V0, 3)
def F(p, n=0): return round([w["f"] for w in W if nor(w["t"]) == nor(p)][n] + V0, 3)
c = J["cortes"]; c["mem"] = round(c["tresd"] + 42 / 30, 4); c["forma"] = T("forma"); TOTAL = round(c["fin"] + 5.0, 4); NAV = round(c["fin"] + 1.12, 4)   # cortes sobre los pulsos de la música
PX, PY, MX, MY = 534, 1670, 932, 1395   # centro de la piedra azul y del cubo azul en su último fotograma
NA = [nor(w["t"]) for w in W[:next(k for k, w in enumerate(W) if nor(w["t"]) == "abiertas") + 2]].count("a") - 1
GORRO = '<g transform="rotate(-9 600 220)"><path fill="#cf1826" d="M432 214C424 96 486 -66 612 -104C716 -134 838 -70 846 74C850 96 806 100 802 78C792 36 766 22 734 34C752 92 764 150 768 214Z"/><path fill="#a81220" d="M734 34C716 40 704 52 694 72C716 60 728 50 734 34Z"/><rect x="404" y="186" width="392" height="84" rx="42" fill="#fff"/><circle cx="826" cy="112" r="56" fill="#fff"/></g>'
SVG = (R / "assets/img/marca_clara.svg").read_text().replace("<svg ", '<svg style="overflow:visible" ', 1).replace("</svg>", GORRO + "</svg>"); IC = json.load(open(R / "assets/img/iconos.json"))
def guirnalda(i, y=0):   # luces cálidas colgadas del borde superior
    P = [(-60, 40), (250, 66), (560, 48), (850, 70), (1140, 36)]; d = f"M{P[0][0]} {P[0][1]}"; b = ""; k = 0
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        cx, cy = (x0 + x1) / 2, max(y0, y1) + 118; d += f" Q{cx} {cy} {x1} {y1}"
        for j in range(5):
            u = (j + .5) / 5; x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * cx + u * u * x1; q = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * cy + u * u * y1
            b += f'<g class="bo b{k % 3}"><circle cx="{x:.0f}" cy="{q + 20:.0f}" r="44" fill="url(#hal)"/><rect x="{x - 6:.0f}" y="{q - 4:.0f}" width="12" height="14" rx="3" fill="#2a2d33"/><ellipse cx="{x:.0f}" cy="{q + 22:.0f}" rx="12" ry="16" fill="#ffd08a"/></g>'; k += 1
    return f'<svg class="gui" id="{i}" viewBox="0 0 1080 260" style="top:{y}px" aria-hidden="true"><defs><radialGradient id="hal"><stop offset="0" stop-color="#ffb95e" stop-opacity=".62"/><stop offset=".45" stop-color="#ff9d3a" stop-opacity=".2"/><stop offset="1" stop-color="#ff9d3a" stop-opacity="0"/></radialGradient></defs><path d="{d}" fill="none" stroke="#2a2d33" stroke-width="5"/>{b}</svg>'
def ico(n): return f'<svg viewBox="0 0 256 256"><path d="{IC[n]}"/></svg>'
tr = [0]
def vid(i, src, ini, fin, cls="", st="", ms=0):
    tr[0] += 1; return f'<video id="{i}" class="clip {cls}" style="{st}" data-start="{ini}" data-duration="{round(fin - ini, 4)}" data-media-start="{ms}" src="assets/video/{src}" muted playsinline data-track-index="{tr[0]}"></video>'
def pal(s): return " ".join(f'<span class="w"><span class="i">{x}</span></span>' for x in s.split())
def let(s): return "".join(f'<span class="w l"><span class="i">{"&nbsp;" if k == " " else k}</span></span>' for k in s)
def t(i, s, x, y, size, cls="", l=False): return f'<div class="t {cls}" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px" data-layout-allow-overlap data-layout-allow-occlusion>{let(s) if l else pal(s)}</div>'
def fan(i, s, x, y, size, cls=""): return f'<div class="fan {cls}" id="{i}" style="left:{x}px;top:{y}px;font-size:{size}px" aria-hidden="true" data-layout-ignore data-layout-allow-overflow data-layout-allow-overlap data-layout-allow-occlusion>{s}</div>'
M = 84  # margen izquierdo común
html = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920"><title>AtuqCode · promo v002 Navidad</title>
<script src="assets/vendor/gsap.min.js"></script>
<style>
@font-face {{ font-family: "Hanken Grotesk"; src: url("assets/fonts/HankenGrotesk.woff2") format("woff2"); font-weight: 100 900; font-display: block; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #020307; }}
#root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; background: #020307; font-family: "Hanken Grotesk", sans-serif; color: #0b0c0f; }}
.sc {{ position: absolute; inset: 0; opacity: 0; overflow: hidden; }} .cam {{ position: absolute; inset: 0; will-change: transform; }}
.luz {{ background: radial-gradient(ellipse 95% 80% at 50% 46%, #f3f4f6 0%, #e6e8ec 55%, #cdd1d8 100%); }} .neg {{ background: #020307; color: #eef3ff; }} .azu {{ background: #3d6cf0; color: #fff; }}
video {{ position: absolute; display: block; }}
.t {{ position: absolute; white-space: nowrap; font-weight: 850; letter-spacing: -.058em; line-height: 1; }} .t.s {{ font-weight: 520; letter-spacing: -.04em; }} .t.c {{ left: 0 !important; width: 1080px; text-align: center; }}
.w {{ display: inline-block; }} .i {{ display: inline-block; opacity: 0; will-change: transform, opacity, filter; }} .a {{ color: #3d6cf0; }} .g {{ color: #7d838d; }}
.fan {{ position: absolute; white-space: nowrap; font-weight: 900; letter-spacing: -.07em; line-height: 1; filter: blur(16px); color: #0b0c0f; opacity: .1; }} .neg .fan, .fan.n {{ color: #5b8cff; opacity: .16; }}
.disc {{ position: absolute; border-radius: 50%; background: #3d6cf0; }}
#lupa {{ position: absolute; width: 640px; left: 0; top: 0; opacity: 0; }}
#aus {{ position: absolute; left: 165px; top: 640px; width: 750px; height: 800px; opacity: 0; }} #aus path {{ fill: none; stroke: #9ba0a9; stroke-width: 5; stroke-dasharray: 5 17; stroke-linecap: round; }}
.marca {{ opacity: 0; }} .wm {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; letter-spacing: .17em; padding-left: .17em; line-height: 1; color: #eef3ff; font-weight: 300; }} .wm b {{ font-weight: 800; }}
.gui {{ position: absolute; left: 0; width: 1080px; height: 260px; overflow: visible; }} #nieve {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 8; pointer-events: none; }} #hilo {{ position: absolute; left: 538px; top: -40px; width: 4px; height: 640px; background: #24262b; opacity: 0; }}
.velo {{ position: absolute; inset: 0; }}
#raya {{ position: absolute; left: -20px; width: 1120px; height: 6px; background: #5b8cff; top: 0; opacity: 0; }}
#barra {{ position: absolute; left: {M}px; top: 1010px; width: {1080 - 2 * M}px; height: 190px; background: #fff; border-radius: 6px; color: #0b0c0f; overflow: hidden; opacity: 0; }} #barra svg {{ position: absolute; left: 44px; top: 59px; width: 72px; height: 72px; fill: #3d6cf0; }}
#url {{ position: absolute; left: 146px; top: 46px; font-size: 92px; font-weight: 750; letter-spacing: -.05em; line-height: 1; white-space: nowrap; }} #url span {{ opacity: 0; }} #cur {{ position: absolute; left: 150px; top: 48px; width: 6px; height: 94px; background: #3d6cf0; }}
.co {{ position: absolute; left: 0; width: 1080px; display: flex; justify-content: center; align-items: center; gap: 22px; font-size: 52px; font-weight: 560; letter-spacing: -.03em; color: #eef3ff; line-height: 1; opacity: 0; }} .co svg {{ width: 56px; height: 56px; fill: #5b8cff; flex: none; }}
#pie {{ position: absolute; left: 50%; transform: translateX(-50%); }}
#fw {{ position: absolute; left: {M}px; top: 1100px; width: {1080 - 2 * M}px; height: 148px; background: #3d6cf0; border-radius: 6px; color: #fff; font-size: 88px; font-weight: 800; letter-spacing: -.05em; line-height: 134px; text-align: center; opacity: 0; }}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<!-- 1 · tu negocio es invisible -->
<div class="sc luz" id="s1"><div class="cam" id="k1">{fan("f1", "increíble", -90, 930, 560)}<div class="disc" id="d1" style="left:170px;top:690px;width:740px;height:740px"></div>
<svg id="aus" viewBox="0 0 750 800"><path d="M70 330 L680 330 L680 760 L70 760 Z M70 330 L30 430 L720 430 L680 330 M150 500 L400 500 L400 690 L150 690 Z M480 500 L620 500 L620 760 M130 220 L560 220 L560 325 M130 220 L130 325"/></svg>
{vid("v1", "tienda.webm", 0, 3.0667, "", "left:0;top:560px;width:1080px;height:1300px")}<img id="lupa" src="assets/img/lupa.webp" alt=""></div>
{t("a1", "tu negocio puede ser", M, 272, 74, "s")}{t("a2", "increíble", M - 8, 346, 232)}{t("a3", "pero si nadie", M, 272, 74, "s")}{t("a4", "lo encuentra", M - 6, 346, 172)}</div>
<div class="sc neg" id="s1b">{t("b1", "es", 0, 780, 96, "s c")}{t("b2", "invisible", 0, 870, 250, "c", True)}</div>
<!-- 2 · somos atuqcode, desde cusco -->
<div class="sc neg" id="s2" style="background:#000"><div class="cam" id="k2">{vid("v2", "hoyo_a.mp4", c["somos"], round(c["cusco"] + .4, 4), "", "left:0;top:0;width:1080px;height:1920px")}<div id="n2" style="position:absolute;left:380px;top:684px;width:320px;height:320px;border-radius:50%;opacity:0;background:radial-gradient(closest-side, rgba(0,1,5,.96) 0 66%, rgba(0,1,5,0) 100%)"></div><div class="marca" id="m2" style="position:absolute;left:475px;top:738px;width:130px">{SVG}</div>
{t("c1", "somos", 0, 292, 74, "s c")}<div class="wm" id="w2" style="top:386px;font-size:120px" data-layout-allow-overlap><b>{let("ATUQ")}</b>{let("CODE")}</div>{t("c2", "estudio de", 0, 1230, 74, "s c")}{t("c3", "software y diseño", 0, 1312, 124, "c")}</div></div>
<div class="sc" id="s2b" style="color:#eef3ff"><div class="cam" id="k2b">{vid("v2b", "muro.webm", c["cusco"], round(c["web"] + .1, 4), "", "left:0;top:420px;width:1080px;height:1500px")}</div>{t("c4", "desde", M, 272, 74, "s")}{t("c5", "cusco", M - 12, 334, 300, "", True)}</div>
<!-- 3 · servicios -->
<div class="sc azu" id="s3"><div class="cam" id="k3">{fan("f3", "web", -70, 300, 900, "n")}{vid("v3", "laptop.webm", c["web"], round(c["tienda"] + .34, 4), "", "left:-130px;top:520px;width:1340px;height:1489px")}</div>{t("e1", "páginas", M, 272, 74, "s")}{t("e2", "web", M - 12, 326, 330, "", True)}{t("e3", "rápidas y claras", M - 3, 656, 96)}</div>
<div class="sc luz" id="s4"><div class="cam" id="k4">{fan("f4", "abierto", -60, 1010, 620)}{vid("v4", "linea.webm", c["tienda"], round(c["app"] + .34, 4), "", "left:0;top:500px;width:1080px;height:1400px")}</div>{t("g1", "tiendas", M, 272, 74, "s")}{t("g2", "en línea", M - 8, 338, 224)}{t("g3", "abiertas a toda hora", M, 572, 62, "s")}</div>
<div class="sc neg" id="s5"><div class="cam" id="k5">{fan("f5", "app", -80, 560, 900)}{vid("v5", "movil.webm", c["app"], round(c["tresd"] + .25, 4), "", "left:0;top:440px;width:1080px;height:1500px")}</div>{t("h1", "aplicaciones", M - 8, 268, 172)}{t("h2", "en la mano de tus clientes", M, 446, 66, "s")}</div>
<div class="sc neg" id="s6"><div class="cam" id="k6">{fan("f6", "3D", 20, 500, 980)}{vid("v6", "gato_mal.webm", c["tresd"], round(c["mem"] + .6, 4), "", "left:-13px;top:560px;width:1106px;height:1331px")}</div>{t("j1", "experiencias en", M, 272, 74, "s")}{t("j2", "3D", M - 10, 334, 300, "", True)}</div>
<div class="sc luz" id="s7"><div class="cam" id="k7">{fan("f7", "marca", -80, 760, 700)}{vid("v7", "gato_sol.webm", c["mem"], round(c["maq"] + .36, 4), "", "left:-13px;top:560px;width:1106px;height:1331px")}</div>{t("l1", "que hacen", M, 272, 74, "s")}{t("l2", "memorable", M - 8, 338, 196)}{t("l3", "a tu marca", M, 536, 74, "s")}</div><div id="raya"></div>
<div class="sc luz" id="s8"><div class="cam" id="k8">{fan("f8", "auto", -40, 940, 760)}{vid("v8", "maquina.webm", c["maq"], round(c["poster"] + .1, 4), "", "left:-160px;top:520px;width:1400px;height:1556px")}</div>{t("n1", "automatizaciones", M - 6, 272, 126)}{t("n2", "que trabajan", M, 416, 74, "s")}{t("n3", "por ti", M - 8, 480, 190, "a")}</div>
<!-- 4 · póster -->
<div class="sc azu" id="s9"><div class="cam" id="k9">{vid("v9", "poster.mp4", c["poster"], round(c["idea"] + .4, 4), "", "left:0;top:0;width:1080px;height:1920px")}</div></div>
<!-- 5 · la idea sin forma -->
<div class="sc luz" id="s10"><div class="cam" id="k10">{fan("f10", "idea", -70, 860, 860)}<div id="hilo"></div>{vid("v10", "idea.webm", c["idea"], round(c["esc"] + .2, 4), "", "left:-60px;top:560px;width:1200px;height:1333px")}</div>{t("p1", "¿tienes una", M, 272, 74, "s")}{t("p2", "idea?", M - 12, 330, 310, "", True)}{t("p3", "cuéntanosla", M - 8, 280, 184)}{t("p4", "aunque todavía no tenga", M, 272, 74, "s")}{t("p5", "forma", M - 12, 330, 310, "", True)}</div>
<!-- 6 · contacto -->
<div class="sc azu" id="s11">{guirnalda("gu1")}{t("q1", "escríbenos", M - 8, 770, 206)}<div id="barra">{ico("globo")}<div id="url">{"".join(f"<span>{k}</span>" for k in "atuqcode.com")}</div><i id="cur"></i></div></div>
<div class="sc neg" id="s12" style="background:#000"><div class="cam" id="k12">{vid("v12", "hoyo_b.mp4", c["fin"], TOTAL, "", "left:0;top:0;width:1080px;height:1920px")}<div id="n12" style="position:absolute;left:380px;top:312px;width:320px;height:320px;border-radius:50%;opacity:0;background:radial-gradient(closest-side, rgba(0,1,5,.96) 0 66%, rgba(0,1,5,0) 100%)"></div><div class="marca" id="m12" style="position:absolute;left:475px;top:369px;width:130px">{SVG}</div></div>
<div class="wm" id="w12" style="top:770px;font-size:106px" data-layout-allow-overlap><b>{let("ATUQ")}</b>{let("CODE")}</div>{t("r1", "feliz navidad", 0, 902, 150, "c")}{guirnalda("gu2")}
<div id="fw">atuqcode.com</div><div class="co" id="co1" style="top:1300px">{ico("instagram")}@atuqcodesite</div><div class="co" id="co2" style="top:1380px">{ico("facebook")}Atuq Code</div><div class="co" id="co3" style="top:1460px">{ico("pin")}Cusco, Perú</div></div>
<canvas id="nieve" width="1080" height="1920" data-layout-ignore></canvas>
<audio id="aud" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="60" data-volume="1" src="assets/audio/mezcla_v002.wav"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}}; const tl = gsap.timeline({{ paused: true }}); const I = {{ immediateRender: false }}, C = {json.dumps(c)}, FIN = {TOTAL}, NAV = {NAV}, PU = {J["pulso"]};
const ft = (s, a, b, t) => tl.fromTo(s, a, Object.assign({{}}, b, I), t);
const WD = (id, ts, d = .42) => document.querySelectorAll("#" + id + " .i").forEach((e, k) => ft(e, {{ opacity: 0, y: 22, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: d, ease: "power3.out" }}, ts[k]));
const BG = (id, t, st = .022) => ft("#" + id + " .i", {{ opacity: 0, y: 90, scale: .82, filter: "blur(18px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: .5, ease: "expo.out", stagger: st }}, t);
const OUT = (ids, t, d = .2) => ids.split(" ").forEach(i => tl.to("#" + i, {{ opacity: 0, y: -30, filter: "blur(12px)", duration: d, ease: "power2.in" }}, t));
const ON = (i, a, b) => {{ tl.set("#" + i, {{ opacity: 1 }}, a); if (b) tl.set("#" + i, {{ opacity: 0 }}, b); }};
const FAN = (i, a, b, x) => ft("#" + i, {{ x: 0 }}, {{ x: x, duration: b - a, ease: "none" }}, a);
const T = {json.dumps({k: [round(w["i"] + V0, 3) for w in W if nor(w["t"]) == k] for k in dict.fromkeys(nor(w["t"]) for w in W)})}; const q = (p, n = 0) => T[p][n];
// 1 · la tienda gira en su sitio; la lupa pasa y ya no hay nada
ON("s1", 0, C.inv); FAN("f1", 0, C.inv, -260); ft("#d1", {{ scale: 0 }}, {{ scale: 1, duration: .7, ease: "expo.out" }}, .02); ft("#v1", {{ y: 160, scale: .9 }}, {{ y: 0, scale: 1, duration: .8, ease: "expo.out" }}, 0);
WD("a1", [q("tu"), q("negocio"), q("puede"), q("ser")]); WD("a2", [q("increible")]); OUT("a1 a2", q("pero") - .14); WD("a3", [q("pero"), q("si"), q("nadie")]); WD("a4", [q("lo"), q("encuentra")]);
const N = q("nadie"); ON("lupa", N - .5); ft("#lupa", {{ x: 1120, y: 1240, rotation: 16 }}, {{ x: 330, y: 760, rotation: 0, duration: .62, ease: "power3.out" }}, N - .5); tl.to("#lupa", {{ x: 90, y: 900, rotation: -10, duration: .5, ease: "sine.inOut" }}, N + .16); tl.to("#lupa", {{ x: 420, y: 1010, rotation: 8, duration: .5, ease: "sine.inOut" }}, N + .68); tl.to("#lupa", {{ x: 250, y: 860, rotation: 0, duration: .5, ease: "sine.inOut" }}, N + 1.2);
tl.to("#v1", {{ opacity: 0, filter: "blur(26px)", duration: .5, ease: "power2.in" }}, N + .1); tl.to("#d1", {{ scale: 0, duration: .5, ease: "power3.in" }}, N + .12); ft("#aus", {{ opacity: 0 }}, {{ opacity: 1, duration: .4 }}, N + .5);
ft("#k1", {{ scale: 1 }}, {{ scale: 1.05, duration: C.inv, ease: "none" }}, 0);
ON("s1b", C.inv, C.somos + .2); WD("b1", [C.inv + .02], .3); BG("b2", q("invisible") - .06, .025);
document.querySelectorAll("#b2 .i").forEach((e, k) => tl.to(e, {{ opacity: 0, filter: "blur(22px)", scale: 1.25, duration: .4, ease: "power2.in" }}, q("invisible") + .56 + [4, 1, 7, 2, 8, 0, 5, 3, 6][k] * .045)); tl.to("#b1", {{ opacity: 0, duration: .3 }}, q("invisible") + .6);
// 2 · el agujero negro de la web con la marca dentro
ON("s2", C.somos, C.cusco + .4); ft("#v2", {{ opacity: 0, scale: .55 }}, {{ opacity: 1, scale: 1, duration: .8, ease: "expo.out" }}, C.somos); WD("c1", [q("somos")]); ft("#n2", {{ opacity: 0, scale: .5 }}, {{ opacity: 1, scale: .74, duration: .45, ease: "power2.out" }}, q("atuq") - .12); ft("#n2", {{ scale: .74 }}, {{ scale: 1, duration: 1.6, ease: "none", immediateRender: false }}, q("atuq") + .34); ft("#m2", {{ opacity: 0, scale: .3, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, filter: "blur(0px)", duration: .55, ease: "expo.out" }}, q("atuq") - .08); BG("w2", q("atuq") - .04, .035);
WD("c2", [q("estudio"), q("de")]); WD("c3", [q("software"), q("y"), q("diseno")]); tl.to("#k2", {{ y: -1500, filter: "blur(10px)", duration: .42, ease: "power3.inOut" }}, C.cusco - .06);
ON("s2b", C.cusco - .06, C.web + .1); ft("#k2b", {{ y: 1560, filter: "blur(10px)" }}, {{ y: 0, filter: "blur(0px)", duration: .5, ease: "power3.out" }}, C.cusco - .04); WD("c4", [q("desde")]); BG("c5", q("cusco") - .05, .04);
// la piedra azul del muro se acerca hasta ser el fondo siguiente
OUT("c4 c5", C.web - .46, .15); ft("#k2b", {{ scale: 1, y: 0, transformOrigin: "{PX}px {PY}px" }}, {{ scale: 15, y: 960 - {PY}, duration: .4, ease: "power3.in" }}, C.web - .34);
// 3 · servicios
ON("s3", C.web, C.tienda + .34); FAN("f3", C.web, C.tienda + .3, -160); ft("#v3", {{ y: 900, scale: .86 }}, {{ y: 0, scale: 1, duration: .75, ease: "expo.out" }}, C.web); WD("e1", [q("paginas")]); BG("e2", q("web") - .05, .04); WD("e3", [q("rapidas"), q("y", 1), q("claras")]);
const VAN = (a, b, t) => {{ const M = {{ duration: .44, ease: "power3.inOut" }}; ft("#s" + a, {{ x: 0 }}, {{ x: -1080, ...M }}, t - .1); ft("#s" + b, {{ x: 1078 }}, {{ x: 0, ...M }}, t - .1); ft("#k" + a, {{ filter: "blur(0px)" }}, {{ filter: "blur(9px)", duration: .3 }}, t - .06); ft("#k" + b, {{ filter: "blur(9px)" }}, {{ filter: "blur(0px)", duration: .32 }}, t + .06); }};
VAN(3, 4, C.tienda); ON("s4", C.tienda - .1, C.app + .42); FAN("f4", C.tienda, C.app + .3, -300); WD("g1", [q("tiendas")]); WD("g2", [q("en"), q("linea")]); WD("g3", [q("abiertas"), q("a", {NA}), q("toda"), q("hora")]);
ON("s5", C.app, C.tresd + .22); ft("#s5", {{ clipPath: "circle(0px at 540px 1130px)" }}, {{ clipPath: "circle(1500px at 540px 1130px)", duration: .5, ease: "power2.inOut" }}, C.app); FAN("f5", C.app, C.tresd + .2, -140); ft("#v5", {{ y: 700, rotation: 9, transformOrigin: "20% 100%" }}, {{ y: 0, rotation: 0, duration: .75, ease: "expo.out" }}, C.app);
WD("h1", [q("aplicaciones")]); WD("h2", [q("en", 1), q("la"), q("mano"), q("de", 1), q("tus"), q("clientes")]);
OUT("h1 h2", C.tresd - .12, .16); tl.to("#v5", {{ y: 1500, rotation: 12, duration: .34, ease: "power3.in" }}, C.tresd - .14);
ON("s6", C.tresd + .1, C.mem + .55); ft("#v6", {{ opacity: 0, scale: .8 }}, {{ opacity: 1, scale: 1, duration: .6, ease: "expo.out" }}, C.tresd + .1); WD("j1", [q("experiencias"), q("en", 2)]); BG("j2", q("3d") - .05, .06); FAN("f6", C.tresd, C.mem + .5, -60);
ON("s7", C.mem - .02, C.maq + .34); ft("#s7", {{ clipPath: "inset(1920px 0px 0px 0px)" }}, {{ clipPath: "inset(0px 0px 0px 0px)", duration: .55, ease: "power2.inOut" }}, C.mem - .02); tl.set("#raya", {{ opacity: 1 }}, C.mem - .02); ft("#raya", {{ y: 1917 }}, {{ y: -6, duration: .55, ease: "power2.inOut" }}, C.mem - .02); tl.set("#raya", {{ opacity: 0 }}, C.mem + .53);
WD("l1", [C.mem + .16, C.mem + .2], .3); WD("l2", [q("memorable") - .04], .4); WD("l3", [q("a", {NA} + 1), q("tu", 1) + .02, q("marca")]); FAN("f7", C.mem, C.maq + .3, -200);
VAN(7, 8, C.maq); ON("s8", C.maq - .1, C.poster); FAN("f8", C.maq, C.poster, -160); WD("n1", [q("automatizaciones")]); WD("n2", [q("que", 1), q("trabajan")]); WD("n3", [q("por"), q("ti")]);
ft("#k8", {{ scale: 1, x: 0, y: 0, filter: "blur(0px)", transformOrigin: "{MX}px {MY}px" }}, {{ scale: 17, x: 540 - {MX}, y: 960 - {MY}, filter: "blur(3px)", duration: .36, ease: "power3.in" }}, C.poster - .36); OUT("n1 n2 n3", C.poster - .34, .16);
// 4 · póster
ON("s9", C.poster, C.idea + .4); ft("#k9", {{ scale: 1.16 }}, {{ scale: 1, duration: .8, ease: "expo.out" }}, C.poster);
// 5 · de la idea sin forma a la esfera
ON("s10", C.idea, C.esc + .1); ft("#s10", {{ clipPath: "inset(1920px 0px 0px 0px)" }}, {{ clipPath: "inset(0px 0px 0px 0px)", duration: .46, ease: "power3.inOut" }}, C.idea - .02); ft("#v10", {{ y: 520, scale: .8 }}, {{ y: 0, scale: 1, duration: .95, ease: "expo.out" }}, C.idea); FAN("f10", C.idea, C.esc, -220);
WD("p1", [q("tienes"), q("una")]); BG("p2", q("idea") - .04, .03); OUT("p1 p2", q("cuentanosla") - .14, .16); WD("p3", [q("cuentanosla")]); OUT("p3", q("aunque") - .12, .14); WD("p4", [q("aunque"), q("todavia"), q("no"), q("tenga")]); BG("p5", q("forma") - .05, .04);
ft("#hilo", {{ opacity: 0, scaleY: 0, transformOrigin: "50% 0%" }}, {{ opacity: 1, scaleY: 1, duration: .3, ease: "power3.out" }}, C.idea + 95 / 30); OUT("p4 p5", C.esc - .3, .16); ft("#k10", {{ scale: 1, transformOrigin: "540px 1205px" }}, {{ scale: 5.4, duration: .4, ease: "power3.in" }}, C.esc - .36);
// 6 · contacto
ON("s11", C.esc, C.fin + .5); WD("q1", [q("escribenos")]); ft("#barra", {{ y: 120, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .45, ease: "expo.out" }}, q("escribenos") + .3);
const U = document.querySelectorAll("#url span"), u0 = q("atuq", 1) - .06, u1 = q("com") + .12; let ancho = 0; U.forEach((e, k) => {{ const x = u0 + (u1 - u0) * k / (U.length - 1); tl.set(e, {{ opacity: 1 }}, x); tl.set("#cur", {{ x: () => e.offsetLeft + e.offsetWidth }}, x); }});
tl.to("#s11", {{ clipPath: "circle(0px at 540px 470px)", duration: .5, ease: "power3.inOut" }}, C.fin); tl.set("#s11", {{ clipPath: "circle(1500px at 540px 470px)", zIndex: 5 }}, C.fin - .02);
ON("s12", C.fin); tl.set("#v12", {{ opacity: 0 }}, C.fin - .02); ft("#v12", {{ scale: .7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: .9, ease: "expo.out" }}, C.fin + .02); ft("#n12", {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .5, ease: "power2.out" }}, C.fin + .3); ft("#m12", {{ opacity: 0, scale: .2 }}, {{ opacity: 1, scale: 1, duration: .6, ease: "expo.out" }}, C.fin + .42); BG("w12", C.fin + .5, .03); WD("r1", [NAV - .04, NAV + .3], .5);
ft("#fw", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: .5, ease: "expo.out" }}, C.fin + 1.9); ["#co1", "#co2", "#co3"].forEach((s, k) => ft(s, {{ opacity: 0, y: 36 }}, {{ opacity: 1, y: 0, duration: .45, ease: "expo.out" }}, C.fin + 2.08 + k * .1));
ft("#k12", {{ scale: 1 }}, {{ scale: 1.03, duration: FIN - C.fin, ease: "none" }}, C.fin);
// luces: tres grupos que parpadean al pulso
document.querySelectorAll(".gui").forEach((g, n) => {{ const a = n ? C.fin : C.esc, b = n ? FIN : C.fin + .5; [0, 1, 2].forEach(k => {{ for (let i = 0; a + i * PU + k * PU / 3 < b; i += 1) {{ const s = a + i * PU + k * PU / 3; ft(g.querySelectorAll(".b" + k), {{ opacity: 1 }}, {{ opacity: .5, duration: PU * .5, ease: "sine.in" }}, s); ft(g.querySelectorAll(".b" + k), {{ opacity: .5 }}, {{ opacity: 1, duration: PU * .5 - .002, ease: "sine.out" }}, s + PU * .5); }} }}); }});
ft("#gu1", {{ y: -260 }}, {{ y: 0, duration: .7, ease: "back.out(1.4)" }}, C.esc + .05); ft("#gu2", {{ y: -280 }}, {{ y: 0, duration: .9, ease: "back.out(1.3)" }}, C.fin + .5);
// nieve: cada copo depende solo del segundo, así el render es exacto
const cv = document.getElementById("nieve"), cx = cv.getContext("2d"); let sem = 7; const az = () => (sem = (sem * 16807) % 2147483647) / 2147483647;
const CO = Array.from({{ length: 120 }}, (_, i) => {{ const z = az(), g = i < 9; return {{ x: az() * 1180 - 50, y: az() * 2040, r: g ? 12 + az() * 10 : 3 + z * 6, v: g ? 330 + az() * 90 : 95 + z * 150, a: 14 + az() * 34, f: .5 + az() * 1.1, p: az() * 6.28, o: g ? .34 : .55 + z * .4, g }}; }});
const CL = [[0, C.inv], [C.tienda, C.app + .2], [C.mem + .25, C.poster - .1], [C.idea + .2, C.esc - .1]];
const BA = [[0, C.inv, 250, 600], [C.inv, C.somos + .1, 760, 1120], [C.somos + .1, C.cusco, 270, 540], [C.somos + .1, C.cusco, 1210, 1460], [C.cusco, C.web, 250, 640], [C.web, C.tienda, 250, 770], [C.tienda, C.app, 250, 650], [C.app, C.tresd, 250, 530], [C.tresd, C.mem + .3, 250, 640], [C.mem + .3, C.poster, 250, 670], [C.poster, C.idea, 130, 1130], [C.idea, C.esc, 250, 650], [C.esc, C.fin + .2, 740, 1220], [C.fin + .2, FIN + 1, 740, 1540]];   // franjas con texto: ahí la nieve casi no se ve
const sua = (y, a, b) => Math.max(0, Math.min(1, (y - a + 60) / 60)) * Math.max(0, Math.min(1, (b + 60 - y) / 60));
const nevar = s => {{ cx.clearRect(0, 0, 1080, 1920); const cl = CL.some(([a, b]) => s >= a && s < b);
  for (const k of CO) {{ const y = (k.y + k.v * s) % 2040 - 60, x = k.x + Math.sin(s * k.f + k.p) * k.a; let o = k.o; for (const [a, b, y0, y1] of BA) if (s >= a && s < b) o *= 1 - .9 * sua(y, y0, y1); if (o < .02) continue; cx.globalAlpha = o; const q = cx.createRadialGradient(x, y, 0, x, y, k.r);
    if (cl) {{ cx.globalAlpha = o * .5; const h = cx.createRadialGradient(x + 1.5, y + 2.5, 0, x + 1.5, y + 2.5, k.r * 1.7); h.addColorStop(0, "rgba(70,88,125,.75)"); h.addColorStop(1, "rgba(70,88,125,0)"); cx.fillStyle = h; cx.beginPath(); cx.arc(x + 1.5, y + 2.5, k.r * 1.7, 0, 6.29); cx.fill(); cx.globalAlpha = Math.min(1, o * 1.15); }}
    q.addColorStop(0, "#fff"); q.addColorStop(k.g ? .3 : .6, "rgba(255,255,255,.92)"); q.addColorStop(1, "rgba(255,255,255,0)"); cx.fillStyle = q; cx.beginPath(); cx.arc(x, y, k.r, 0, 6.29); cx.fill(); }} }};
const re = {{ s: 0 }}; tl.fromTo(re, {{ s: 0 }}, {{ s: FIN, duration: FIN, ease: "none", onUpdate: () => nevar(re.s) }}, 0); nevar(0);
window.__timelines["main"] = tl;
</script></body></html>
"""
if __name__ == "__main__":
    (R / "index.html").write_text(html); print("TOTAL", TOTAL); print(json.dumps(c))
