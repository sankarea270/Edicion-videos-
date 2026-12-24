"""High Academy · vídeo 5 «Trayectoria comprobada», v002.
Cambios sobre la v001 (no enviada): el velo del subtítulo solo está mientras hay subtítulo, las tres franjas entran sin fotograma vacío y los
barridos son más cortos (menos imagen en espejo).
Pedido (24-12-2026): «pasemos con el vídeo 5, te paso las tomas y también otro con tomas de apoyo y un vídeo de referencia; mejóralo a nuestro
caso con nuestro método; ponle música, efectos y así como siempre».
- Estilo de la academia (base_ha.py = vídeo 3 aprobado, el mismo profesor): Poppins, subtítulo sobre velo suave, títulos detrás de la cabeza.
- De la referencia (REFERENCIAS/video-005): apertura en blanco y negro con «MILES», pantalla en tres, recorte con borde blanco sobre fondo de
  color, palabra repetida detrás. Aquí cada apoyo sale de lo que se dice y de la física (parábola, péndulo de Newton, letras que caen).
- Correcciones ya dadas por el cliente: nada robótico, ningún número en rombo, un formato distinto por apoyo, música y efectos por debajo de la voz.
Datos: solo los de la voz y la imagen de cierre. Uso: python3 construir_v002.py (en 03_escenas/reel)"""
import json
from base_ha import *
import base_ha as B
VER = "v002"; P = R.parent.parent
EDL = json.loads((P / "edl.json").read_text()); PAL = json.loads((P / "01_transcripcion/palabras_montaje.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}; D = {n: SEG[n][2] for n in SEG}
FIN, CIERRE = EDL["fin_voz"], 8.0; TOTAL = round(FIN + CIERRE, 3); SFX = []; NC = len(SEG) + 1
nor = lambda s: s.strip("¿?¡!,.:").lower()
def w(n, tx, k=0):
    """Instante local (escena n) de la k-ésima vez que se dice la palabra en esa escena (o justo antes)."""
    a, d = SEG[n][1], SEG[n][2]
    return max(0.0, round([p["start"] for p in PAL if a - 0.35 <= p["start"] < a + d and nor(p["text"]) == tx][k] - a, 3))
def fx(n, t, e, adj=0): SFX.append((round((SEG[n][1] if n else 0) + t, 3), e, adj))
T = lambda x: round(x, 3)
OV = "data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone data-layout-allow-overflow"
def vol(cara, canto, n=8):
    """Título con volumen (el acabado del «35» aprobado en el vídeo 3)."""
    return f"color: {cara}; text-shadow: " + ", ".join(f"{k}px {k}px 0 {canto}" for k in range(1, n + 1)) + ", 18px 22px 34px rgba(0,0,0,.35);"

B.BASE = B.BASE.replace("top: 1290px; height: 170px;", "top: 1200px; height: 170px;").replace("top: 1055px; width: 1080px; height: 380px;", "top: 1075px; width: 1080px; height: 420px;")
B.BASE += f"""
    #s3-pu, .co, .ra {{ stroke-dasharray: 100 100; stroke-dashoffset: 100; }}
    .bg {{ position: absolute; inset: 0; z-index: 2; overflow: hidden; opacity: 0; }}
    .bg svg {{ position: absolute; inset: 0; width: 1080px; height: 1920px; overflow: visible; }}
    .cu {{ background-image: linear-gradient(rgba(255,255,255,.13) 2px, transparent 2px), linear-gradient(90deg, rgba(255,255,255,.13) 2px, transparent 2px); background-size: 90px 90px; position: absolute; inset: -90px; }}
    .tl {{ position: absolute; left: 0; width: 1080px; text-align: center; font-weight: 900; line-height: 1; letter-spacing: -0.045em; white-space: nowrap; }}
    .tl .c {{ opacity: 0; }}
    .chp {{ display: inline-block; padding: 4px 26px 10px; border-radius: 18px; background: {AMARILLO}; color: #111; font-weight: 800; font-size: 62px; line-height: 1; letter-spacing: -0.02em; opacity: 0;
      box-shadow: inset 0 3px 0 rgba(255,255,255,.55), 0 14px 32px rgba(0,0,0,.24); }}"""
B.JS += """
      const FLASH0 = (tl, sel, o = 0.55, d = 0.25) => tl.fromTo(sel, { opacity: o }, { opacity: 0, duration: d, ease: "power2.out", immediateRender: false }, 0);
      const LLEGA_CAM = (tl, sel, v, d = 0.45, f = {}) => tl.fromTo(sel, v, Object.assign({ x: 0, y: 0, scale: 1, filter: "blur(0px)", duration: d, ease: "expo.out", immediateRender: false }, f), 0);
      const SALE = (tl, sel, t, v, d = 0.16) => tl.to(sel, Object.assign({ duration: d, ease: "power2.in" }, v), t);
      const ABRE = (tl, sel, t, x, y, d = 0.5) => { tl.set(sel, { opacity: 1 }, t); tl.fromTo(sel, { clipPath: `circle(0% at ${x}% ${y}%)` }, { clipPath: `circle(140% at ${x}% ${y}%)`, duration: d, ease: "power3.out", immediateRender: false }, t); };
      const CAE = (tl, sel, t) => tl.fromTo(sel + " .c", { opacity: 0, y: -90, scaleY: 1.25, filter: "blur(12px)" }, { opacity: 1, y: 0, scaleY: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", stagger: 0.03, immediateRender: false }, t);
      const ESTAMPA = (tl, sel, t, s = 1.7) => tl.fromTo(sel, { opacity: 0, scale: s, filter: "blur(18px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }, t);
      const VIVO = (tl, dur, f) => { const r = { s: 0 }; tl.fromTo(r, { s: 0 }, { s: dur, duration: dur, ease: "none", onUpdate: () => f(r.s) }, 0); f(0); };
      const SUAVE = (s, a, d) => { const u = Math.min(1, Math.max(0, (s - a) / d)); return 1 - Math.pow(1 - u, 3); };"""

V = lambda n: vid(f"s{n}-v", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])
SIL = lambda n: vid(f"s{n}-sil", f"assets/video/{SEG[n][0]}_silueta.webm", 0, D[n], "data-layout-allow-occlusion")
# el velo aparece con el subtítulo y se va con él
VELOS, VELO_FIN = {}, {}
_fila_js, _comp = fila_js, comp
def fila_js(sel, tiempos, b):
    VELOS.setdefault(sel.split("-")[0][1:], []).append((min(tiempos), b)); return _fila_js(sel, tiempos, b)
def comp(cid, dur, css, body, js):
    if f'id="{cid}-ve"' in body:
        fin = VELO_FIN.get(cid, dur); iv = []
        for a, b in sorted(VELOS.get(cid, [])):
            a, b = max(.12 if cid == "s2" else 0.0, a - .1), min(b, fin)
            if a >= fin: continue
            if iv and a - iv[-1][1] < .3: iv[-1][1] = max(b, iv[-1][1])
            else: iv.append([a, b])
        for k, (a, b) in enumerate(iv):
            js += f'\n      tl.set("#{cid}-ve", {{ opacity: 1 }}, 0);' if a < .12 else f'\n      tl.fromTo("#{cid}-ve", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.16, ease: "power1.out", immediateRender: false }}, {a:.3f});'
            if b < dur - .03: js += f'\n      tl.to("#{cid}-ve", {{ opacity: 0, duration: 0.18, ease: "power1.in" }}, {b - .16:.3f});'
    _comp(cid, dur, css, body, js)
# barridos entre planos: el hueco que deja la imagen al entrar o salir se rellena con su espejo (parece un giro de cámara, sin franja blanca)
ESP_ENTRA = {4: "left", 9: "left", 12: "right", 14: "below", 16: "left", 17: "left"}; ESP_ENTRA[8] = "right"; COLOR_SALE = {3: "#1b56a0"}
def escena(n, css, js, detras="", fuera="", sil=True, velo=True, dentro=""):
    """detras = entre el fondo y el profesor; fuera = por delante; dentro = pegado a la imagen."""
    s2 = f'\n      <div class="cam" id="s{n}-cam2" style="z-index:5" data-layout-allow-occlusion>{SIL(n)}</div>' if sil else ""
    ve = f'<div class="velo" id="s{n}-ve" {OV}></div>' if velo else ""
    if n in ESP_ENTRA: css += f"\n    #s{n}-cam {{ -webkit-box-reflect: {ESP_ENTRA[n]} -24px; }}"
    if n in COLOR_SALE: css += f"\n    #s{n}-w {{ box-shadow: 560px 0 0 0 {COLOR_SALE[n]}; }}"
    comp(f"s{n}", D[n], css, f"""
    <div class="wh" id="s{n}-w">
      <div class="cam" id="s{n}-cam">{V(n)}{dentro}</div>
      {detras}{s2}
    </div>
    {ve}{fuera}
    <div class="flash" id="s{n}-fl"></div>""", js)
def tl_(id_, tx, top, size, extra="", z=3): return f'<div class="tl" id="{id_}" style="top:{top}px;font-size:{size}px;z-index:{z}" {OV}>{extra}{letras(tx)}</div>'
CAMS = lambda n: f'["#s{n}-cam", "#s{n}-cam2"]'
def engranaje(r, dientes, id_, x, y):
    pts = []
    for k in range(dientes):
        for da, rr in ((-.27, r * .84), (-.17, r), (.17, r), (.27, r * .84)):
            a = 2 * math.pi * (k + da) / dientes; pts.append(f"{rr * math.cos(a):.1f},{rr * math.sin(a):.1f}")
    return f'<g transform="translate({x} {y})"><g id="{id_}"><polygon points="{" ".join(pts)}" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round"/><circle r="{r * .56:.0f}" fill="none" stroke="#fff" stroke-width="7"/><circle r="{r * .17:.0f}" fill="none" stroke="#fff" stroke-width="7"/></g></g>'

# ================================================================ S1 · «He visto pasar miles de alumnos» (pizarra, recuerdo en blanco y negro)
tm = w(1, "miles")
eco = "".join(f'<div class="tl eco1" id="s1-e{k}" style="top:210px;font-size:300px;z-index:2" {OV}>MILES</div>' for k in range(4))
escena(1, f"""
    #s1-cam video, #s1-cam2 video {{ filter: grayscale(1) contrast(1.1) brightness(.86); }}
    .eco1 {{ color: transparent; -webkit-text-stroke: 4px #fff; opacity: 0; }}
    #s1-ve {{ filter: grayscale(1); }}
    #s1-mi {{ {vol(AMARILLO, "#1b1b1b", 10)} opacity: 0; }}  #s1-mi .c {{ opacity: 1; }}
    #s1-vi {{ position: absolute; inset: 0; z-index: 14; box-shadow: inset 0 0 260px 40px rgba(0,0,0,.72); }}""", f"""
      tl.fromTo({CAMS(1)}, {{ scale: 1.02, transformOrigin: "400px 760px" }}, {{ scale: 1.1, duration: {D[1]}, ease: "none", immediateRender: false }}, 0);
      ESTAMPA(tl, "#s1-mi", {T(tm - .04)}, 1.8);
      // «miles»: la palabra se multiplica
      [1, 2, 3, 4].forEach((k) => tl.fromTo("#s1-e" + (k - 1), {{ opacity: 0, y: 0 }}, {{ opacity: 0.85 - k * 0.15, y: k * 232, duration: 0.75, ease: "expo.out", immediateRender: false }}, {T(tm + .06)} + k * 0.035));
      {fila_js("#s1-a", [w(1, "he"), w(1, "visto"), w(1, "pasar")], T(w(1, "de") - .03))}
      {fila_js("#s1-b", [w(1, "de"), w(1, "alumnos")], T(D[1] + .1))}""",
    detras=eco + tl_("s1-mi", "MILES", 210, 300),
    fuera=f"""<div id="s1-vi" {OV}></div>{fila("s1-a", [("he", 0), ("visto", 0), ("pasar", 0)])}{fila("s1-b", [("de", 0), ("alumnos", 1)])}""")
fx(1, 0.0, "proyector", -4); fx(1, tm, "golpe", -5); fx(1, tm + .05, "whoosh", -9); fx(1, D[1], "barrido_a", -3)

# ================================================================ S2 · «por mis aulas, que ahora» (pantalla en tres)
tiras = [("a", "p02_C0642", -300, -1), ("b", "p02b_C0645", -330, 1), ("c", "p02c_C0641", -470, -1)]
comp("s2", D[2], f"""
    #root {{ background: {AMARILLO}; }}
    .tira {{ position: absolute; left: 0; width: 1080px; height: 634px; overflow: hidden; }}
    .tira video {{ position: absolute; left: 0; width: 1080px; height: 1920px; object-fit: cover; filter: grayscale(1) contrast(1.1) brightness(.9); }}
    #s2-w {{ position: absolute; inset: 0; }} #s2-ve {{ filter: grayscale(1); }}""", f"""
    <div id="s2-w">""" + "".join(f'<div class="tira" id="s2-t{k}" style="top:{i * 643}px" {OV}><div id="s2-i{k}" style="position:absolute;left:0;top:{y}px;width:1080px;height:1920px">{vid(f"s2-v{k}", f"assets/video/{c}.mp4", 0, D[2])}</div></div>' for i, (k, c, y, s) in enumerate(tiras)) + f"""</div>
    <div class="velo" id="s2-ve" {OV}></div>
    {fila("s2-a", [("por", 0), ("mis", 0), ("aulas", 1)])}{fila("s2-b", [("que", 0), ("ahora", 0)])}""", "".join(f"""
      gsap.set("#s2-t{k}", {{ x: {s * 620} }});
      tl.fromTo("#s2-t{k}", {{ x: {s * 620}, filter: "blur(14px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {i * .03:.2f});
      tl.fromTo("#s2-i{k}", {{ x: {s * -26}, scale: 1.08 }}, {{ x: {s * 26}, scale: 1.08, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);""" for i, (k, c, y, s) in enumerate(tiras)) + f"""
      {fila_js("#s2-a", [w(2, "por"), w(2, "mis"), w(2, "aulas")], T(w(2, "que") - .03))}
      {fila_js("#s2-b", [w(2, "que"), w(2, "ahora")], T(D[2]))}
      SALE(tl, "#s2-w", {T(D[2] - .16)}, {{ scale: 1.35, filter: "blur(16px)" }});""")
fx(2, .05, "pop", -8); fx(2, .1, "poplig", -8); fx(2, D[2], "cine", -4)

# ================================================================ S3 · «ya son médicos e ingenieros» (recorte con borde blanco)
t1, te, t2 = w(3, "médicos"), w(3, "e"), w(3, "ingenieros"); B1, B2 = T(t1 - .06), T(t2 - .14); VELO_FIN["s3"] = B1 + .16
cruz = lambda x, y, s, i: f'<g transform="translate({x} {y}) scale({s})"><path id="{i}" d="M-22 -70 H22 V-22 H70 V22 H22 V70 H-22 V22 H-70 V-22 H-22 Z" fill="#fff" opacity=".9"/></g>'
escena(3, f"""
    #s3-g {{ background: radial-gradient(90% 60% at 50% 42%, #18c574, {VERDE} 55%, #016b3c); }} #s3-z {{ background: radial-gradient(90% 60% at 50% 42%, #3f86d8, {AZUL} 55%, #123f78); }}
    #s3-me {{ {vol("#fff", "#014f2b", 9)} }} #s3-in {{ {vol("#fff", "#0d2f5c", 9)} }}
    #s3-cam2 {{ opacity: 0; filter: drop-shadow(0 26px 40px rgba(0,0,0,.35)); }}
    #s3-ec {{ position: absolute; left: 0; top: 128px; width: 1080px; text-align: center; z-index: 4; }}""", f"""
      FLASH0(tl, "#s3-fl", 0.8, 0.3);
      LLEGA_CAM(tl, "#s3-cam", {{ scale: 1.22, filter: "blur(14px)", transformOrigin: "580px 700px" }}, 0.5);
      // médicos: el fondo se vuelve verde, el pulso cruza la pantalla y él queda recortado delante
      ABRE(tl, "#s3-g", {B1}, 54, 45); tl.set("#s3-cam2", {{ opacity: 1 }}, {B1});
      tl.fromTo("#s3-cam2", {{ scale: 1.0, rotation: 0, transformOrigin: "580px 1500px" }}, {{ keyframes: [{{ scale: 1.06, rotation: -1.2, duration: 0.16, ease: "power2.out" }}, {{ scale: 1.03, rotation: -0.6, duration: 0.4, ease: "sine.inOut" }}], immediateRender: false }}, {B1});
      SUBE(tl, "#s3-me", {T(t1 - .02)});
      DIBUJA(tl, "#s3-pu", {T(t1 + .02)}, 0.6, 0);
      ["#s3-c1", "#s3-c2", "#s3-c3"].forEach((q, i) => tl.fromTo(q, {{ scale: 0, rotation: -50, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 0.9, duration: 0.5, ease: "back.out(1.6)", immediateRender: false }}, {T(t1 + .05)} + i * 0.07));
      // ingenieros: entra el plano azul con su cuadrícula y los engranajes
      tl.set("#s3-z", {{ opacity: 1 }}, {B2});
      tl.fromTo("#s3-z", {{ clipPath: "inset(0% 0% 0% 100%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.34, ease: "power3.inOut", immediateRender: false }}, {B2});
      tl.to("#s3-me", {{ x: -260, opacity: 0, filter: "blur(14px)", duration: 0.24, ease: "power2.in" }}, {B2});
      tl.fromTo("#s3-cam2", {{ scale: 1.03, rotation: -0.6 }}, {{ scale: 1.09, rotation: 0.8, duration: {T(D[3] - t2)}, ease: "power2.out", immediateRender: false }}, {t2});
      JUNTA(tl, "#s3-in", {T(t2 - .02)});
      tl.fromTo("#s3-ech", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }}, {te});
      tl.fromTo("#s3-e1", {{ rotation: 0 }}, {{ rotation: 62, duration: {T(D[3] - B2)}, ease: "none", immediateRender: false }}, {B2});
      tl.fromTo("#s3-e2", {{ rotation: 12 }}, {{ rotation: -84, duration: {T(D[3] - B2)}, ease: "none", immediateRender: false }}, {B2});
      DIBUJA(tl, "#s3-z .co", {T(t2)}, 0.6, 0.05);
      {fila_js("#s3-a", [w(3, "ya"), w(3, "son")], T(B2 + .06))}
      SALE(tl, "#s3-w", {T(D[3] - .15)}, {{ x: -420, filter: "blur(22px)" }}, 0.15);""",
    detras=f"""<div class="bg" id="s3-g" {OV}><div class="cu" style="opacity:.6"></div><svg viewBox="0 0 1080 1920"><path id="s3-pu" class="ln" pathLength="100" d="M-20 860 H150 L190 800 L230 860 H300 L340 640 L400 1060 L440 860 H690 L730 800 L770 860 H820 L860 660 L915 1040 L950 860 H1110" stroke="#fff" stroke-width="13"/>
      {cruz(150, 560, .8, "s3-c1")}{cruz(955, 1230, 1.0, "s3-c2")}{cruz(930, 500, .5, "s3-c3")}</svg></div>
      <div class="bg" id="s3-z" style="z-index:3" {OV}><div class="cu"></div><svg viewBox="0 0 1080 1920" opacity=".92">{engranaje(200, 14, "s3-e1", 130, 760)}{engranaje(128, 9, "s3-e2", 988, 640)}
      <g class="ln" stroke="#fff" stroke-width="7"><path class="co" pathLength="100" d="M760 1180 H1060 M760 1180 L835 1050 H985 L1060 1180 M835 1050 L910 1180 L985 1050"/><path class="co" pathLength="100" d="M760 1235 H1060 M760 1215 V1255 M1060 1215 V1255"/><path class="co" pathLength="100" d="M40 1300 V1040 M20 1040 H60 M20 1300 H60"/></g></svg></div>
      <div id="s3-ec" {OV}><span class="chp" id="s3-ech">e</span></div>
      {tl_("s3-me", "MÉDICOS", 196, 212, z=4)}{tl_("s3-in", "INGENIEROS", 214, 164, z=4)}""",
    fuera=fila("s3-a", [("ya", 0), ("son…", 0)]))
fx(3, 0, "punch", -5); fx(3, B1, "aire", -5); fx(3, t1, "latido", -4); fx(3, B2 + .15, "barrido_b", -5); fx(3, t2, "marimba_2", -5); fx(3, t2 + .1, "engrane", -7); fx(3, D[3], "whoosh", -4)

# ================================================================ S4 · «¿Y sabes cuál es la diferencia?»
Y = {k: w(4, k) for k in ("y", "sabes", "cuál", "es", "la", "diferencia")}
escena(4, f"""
    #s4-di {{ {vol("#fff", MORADO, 9)} }}""", f"""
      LLEGA_CAM(tl, {CAMS(4)}, {{ x: 260, filter: "blur(22px)" }}, 0.45);
      tl.fromTo({CAMS(4)}, {{ scale: 1.0, transformOrigin: "570px 620px" }}, {{ scale: 1.07, duration: {T(D[4] - .45)}, ease: "sine.inOut", immediateRender: false }}, 0.45);
      GIRA(tl, "#s4-di", {T(Y["diferencia"] - .06)});
      {fila_js("#s4-a", [Y[k] for k in ("y", "sabes", "cuál", "es", "la")], T(D[4] - .02))}""",
    detras=tl_("s4-di", "¿DIFERENCIA?", 236, 146),
    fuera=fila("s4-a", [("¿y", 0), ("sabes", 1), ("cuál", 0), ("es", 0), ("la…", 0)]))
fx(4, Y["sabes"], "poplig", -6); fx(4, Y["diferencia"], "arpegio", -5); fx(4, D[4], "punch", -6)

# ================================================================ S5 · «Que ellos vinieron a aprender del mejor» (la palabra se repite detrás)
Y = {k: w(5, k) for k in ("que", "ellos", "vinieron", "a", "aprender", "del", "mejor")}; tb = T(Y["mejor"] - .06); VELO_FIN["s5"] = tb + .1
filas = "".join(f'<div class="fmj" id="s5-f{k}" style="top:{y}px">{"MEJOR " * 6}</div>' for k, y in enumerate((-60, 400, 630, 860, 1090, 1320, 1550)))
escena(5, f"""
    #s5-bg {{ background: radial-gradient(90% 60% at 45% 40%, #8a1aa3, {MORADO} 55%, #33003f); z-index: 2; }}
    .fmj {{ position: absolute; left: -900px; width: 5200px; font-weight: 900; font-size: 236px; line-height: 1; letter-spacing: -0.04em; white-space: pre; color: transparent; -webkit-text-stroke: 4px rgba(255,255,255,.42); }}
    #s5-mj {{ {vol(AMARILLO, "#2a0033", 11)} opacity: 0; }} #s5-mj .c {{ opacity: 1; }}
    #s5-cam2 {{ opacity: 0; }}
    #s5-de {{ position: absolute; left: 0; top: 88px; width: 1080px; text-align: center; z-index: 4; }}""", f"""
      tl.fromTo({CAMS(5)}, {{ scale: 1.17, transformOrigin: "500px 640px" }}, {{ scale: 1.12, duration: {tb}, ease: "sine.out", immediateRender: false }}, 0);
      ABRE(tl, "#s5-bg", {tb}, 46, 45, 0.45); tl.set("#s5-cam2", {{ opacity: 1 }}, {tb});
      tl.fromTo("#s5-cam2", {{ scale: 1.12 }}, {{ keyframes: [{{ scale: 1.2, duration: 0.14, ease: "power2.out" }}, {{ scale: 1.13, duration: {T(D[5] - tb - .14)}, ease: "power2.out" }}], immediateRender: false }}, {tb});
      [0, 1, 2, 3, 4, 5, 6].forEach((k) => tl.fromTo("#s5-f" + k, {{ x: k % 2 ? -420 : 0 }}, {{ x: k % 2 ? 60 : -480, duration: {T(D[5] - tb)}, ease: "power1.out", immediateRender: false }}, {tb}));
      tl.fromTo("#s5-del", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "back.out(1.8)", immediateRender: false }}, {T(Y["del"])});
      ESTAMPA(tl, "#s5-mj", {T(Y["mejor"] - .03)}, 1.6);
      {fila_js("#s5-a", [Y[k] for k in ("que", "ellos", "vinieron", "a", "aprender")], T(Y["del"] - .03))}""",
    detras=f"""<div class="bg" id="s5-bg" {OV}>{filas}</div><div id="s5-de" {OV}><span class="chp" id="s5-del">del</span></div>{tl_("s5-mj", "MEJOR", 180, 262)}""",
    fuera=fila("s5-a", [("que", 0), ("ellos", 0), ("vinieron", 0), ("<br>", None), ("a", 0), ("aprender", 1)]))
fx(5, Y["aprender"], "poplig", -8); fx(5, tb, "cine", -4); fx(5, Y["mejor"], "golpe", -3); fx(5, Y["mejor"] + .02, "marimba_2", -4)

# ================================================================ S6 · «Y ojo,»
to = w(6, "ojo")
escena(6, f"""
    #s6-oj {{ {vol(ROJO, "#7d0b11", 9)} opacity: 0; }} #s6-oj .c {{ opacity: 1; }}""", f"""
      FLASH0(tl, "#s6-fl", 0.5, 0.2);
      tl.fromTo({CAMS(6)}, {{ scale: 1.18, transformOrigin: "585px 640px" }}, {{ scale: 1.0, duration: 0.45, ease: "expo.out", immediateRender: false }}, 0);
      ESTAMPA(tl, "#s6-oj", {T(to - .2)}, 1.8);
      {fila_js("#s6-a", [w(6, "y"), to], T(D[6] + .1))}""",
    detras=tl_("s6-oj", "¡OJO!", 128, 290), fuera=fila("s6-a", [("y", 0), ("ojo,", 1)]))
fx(6, to - .1, "sello", -3); fx(6, to - .1, "ui", -8)

# ================================================================ S7 · «mi método no es moda, es» (mismo gesto, ahora en la pizarra)
Y = {k: w(7, k) for k in ("mi", "método", "no", "moda")}; tx = T(Y["moda"] + .05)
rayos = "".join(f'<path class="ra" pathLength="100" d="M{560 + 300 * math.cos(a):.0f} {640 + 330 * math.sin(a):.0f} L{560 + (440 + 60 * (k % 2)) * math.cos(a):.0f} {640 + (470 + 60 * (k % 2)) * math.sin(a):.0f}"/>' for k, a in enumerate(math.radians(-160 + 140 / 8 * j) for j in range(9)))
escena(7, f"""
    #s7-ra {{ position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 2; overflow: visible; }}
    #s7-me {{ {vol(AZUL, "#0d2f5c")} }} #s7-mo {{ {vol("#868c99", "#3f444e")} opacity: 0; }}
    #s7-mo .c {{ opacity: 1; }}
    #s7-ta {{ position: absolute; left: 170px; top: 215px; width: 740px; height: 200px; z-index: 4; overflow: visible; }}""", f"""
      tl.fromTo({CAMS(7)}, {{ scale: 1.1, transformOrigin: "560px 640px" }}, {{ scale: 1.0, duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo({CAMS(7)}, {{ scale: 1.0 }}, {{ scale: 1.06, duration: {T(D[7] - .5)}, ease: "sine.inOut", immediateRender: false }}, 0.5);
      // «mi método»: la idea sale de la cabeza
      DIBUJA(tl, "#s7-ra .ra", {T(Y["mi"])}, 0.4, 0.03);
      tl.to("#s7-ra", {{ opacity: 0, duration: 0.25, ease: "power2.in" }}, {T(Y["no"] + .02)});
      CAE(tl, "#s7-me", {T(Y["método"] - .05)});
      tl.to("#s7-me", {{ y: -70, opacity: 0, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {T(Y["moda"] - .22)});
      // «no es moda»: se tacha y se cae
      ESTAMPA(tl, "#s7-mo", {T(Y["moda"] - .03)}, 1.35);
      DIBUJA(tl, "#s7-ta path", {tx}, 0.17, 0.08);
      tl.to(["#s7-mo", "#s7-ta"], {{ y: 900, rotation: 14, duration: 0.36, ease: "power2.in", transformOrigin: "50% 50%" }}, {T(D[7] - .33)});
      {fila_js("#s7-a", [Y["mi"], Y["método"]], T(Y["no"] - .03))}
      {fila_js("#s7-b", [Y["no"], w(7, "es")], T(D[7] - .1))}""",
    detras=f"""<svg id="s7-ra" viewBox="0 0 1080 1920" {OV}><g class="ln" stroke="{AMARILLO}" stroke-width="20">{rayos}</g></svg>
      {tl_("s7-me", "MÉTODO", 214, 214)}{tl_("s7-mo", "MODA", 190, 250)}
      <svg id="s7-ta" viewBox="0 0 740 200" {OV}><g class="ln" stroke="{ROJO}" stroke-width="24"><path pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100" d="M10 150 C200 120 480 80 730 46"/><path pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100" d="M722 150 C520 150 260 100 24 60"/></g></svg>""",
    fuera=fila("s7-a", [("mi", 0), ("método", 1)]) + fila("s7-b", [("no", 0), ("es…", 0)]))
fx(7, Y["mi"], "destello", -9); fx(7, Y["método"], "marimba_1", -5); fx(7, Y["moda"], "sello", -7); fx(7, tx, "rasgo", -4); fx(7, D[7] - .1, "aire", -6)

# ================================================================ S8 · «trayectoria comprobada» (parábola de un proyectil)
tt, tc = w(8, "trayectoria"), w(8, "comprobada"); N = 30
PX = lambda u: (-40 + 1160 * u, 1000 - 4 * 900 * u * (1 - u) + 40 * u)
puntos = "".join(f'<circle class="pu" cx="{PX(k / (N - 1))[0]:.1f}" cy="{PX(k / (N - 1))[1]:.1f}" r="13" fill="{LOGO8[k % 8]}" stroke="#fff" stroke-width="4"/>' for k in range(N))
escena(8, f"""
    #s8-pa {{ position: absolute; inset: 0; width: 1080px; height: 1920px; z-index: 2; overflow: visible; }} .pu {{ opacity: 0; }}
    #s8-tr {{ {vol("#fff", "#123f78")} }}
    #s8-co {{ position: absolute; left: 130px; top: 1190px; width: 820px; height: 170px; border-radius: 85px; z-index: 22; opacity: 0; display: flex; align-items: center; justify-content: center; gap: 26px;
      background: linear-gradient(170deg, #17bd70, {VERDE} 55%, #017a41); box-shadow: inset 0 4px 0 rgba(255,255,255,.4), 0 26px 60px rgba(0,0,0,.36); font-weight: 900; font-size: 94px; letter-spacing: -0.035em; color: #fff; }}
    #s8-co svg {{ width: 104px; height: 104px; overflow: visible; flex: none; }}""", f"""
      LLEGA_CAM(tl, {CAMS(8)}, {{ scale: 1.12, y: 60, filter: "blur(12px)", transformOrigin: "460px 700px" }}, 0.45);
      tl.fromTo({CAMS(8)}, {{ scale: 1.0 }}, {{ scale: 1.06, duration: {T(D[8] - .5)}, ease: "sine.inOut", immediateRender: false }}, 0.5);
      // el proyectil (la estrella) recorre la parábola y va dejando los puntos
      const N = {N}, PX = (u) => [-40 + 1160 * u, 1000 - 3600 * u * (1 - u) + 40 * u], pu = document.querySelectorAll("#s8-pa .pu"), es = document.getElementById("s8-es");
      VIVO(tl, {D[8]}, (s) => {{ const u = Math.min(1, Math.max(0, (s - 0.02) / 0.95)), p = PX(u);
        es.setAttribute("transform", `translate(${{p[0]}} ${{p[1]}}) rotate(${{s * 300}}) scale(${{1.5}})`);
        pu.forEach((c, k) => {{ const q = SUAVE(u, k / (N - 1), 0.08); c.style.opacity = q; c.setAttribute("r", 13 * q + 9 * q * (1 - q) * 4); }}); }});
      tl.fromTo("#s8-tr .c", {{ opacity: 0, y: 130, rotation: -22, filter: "blur(10px)" }}, {{ opacity: 1, y: 0, rotation: 0, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.3)", stagger: 0.04, immediateRender: false }}, {T(tt)});
      tl.fromTo("#s8-co", {{ opacity: 0, scale: 1.7, rotation: -12, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, rotation: -3, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {T(tc - .02)});
      DIBUJA(tl, "#s8-co path", {T(tc + .2)}, 0.35, 0);
      PUNCH(tl, {CAMS(8)}, "460px 700px", {T(tc + .02)}, 1.02, 1.07, 0.5);
      SALE(tl, ["#s8-w", "#s8-co"], {T(D[8] - .16)}, {{ x: -520, filter: "blur(20px)" }}, 0.16);""",
    detras=f"""<svg id="s8-pa" viewBox="0 0 1080 1920" {OV}>{puntos}<g id="s8-es"><polygon points="{estrella8(0, 0, 40, 19)}" fill="{ROJO}" stroke="#fff" stroke-width="5" stroke-linejoin="round"/></g></svg>{tl_("s8-tr", "TRAYECTORIA", 236, 142)}""",
    fuera=f"""<div id="s8-co" {OV}><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#fff"/><path pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100" d="M27 52 L44 69 L74 34" fill="none" stroke="{VERDE}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg><span>comprobada</span></div>""", velo=False)
fx(8, 0.0, "flecha", -5); fx(8, tt + .1, "subida", -9); fx(8, tc - .03, "sello", -7); fx(8, tc + .6, "marimba_2", -5); fx(8, D[8], "whoosh", -5)

# ================================================================ S9 · «Si quieres aprender»
escena(9, "", f"""
      LLEGA_CAM(tl, "#s9-cam", {{ x: 230, filter: "blur(20px)" }}, 0.4);
      tl.fromTo("#s9-cam", {{ scale: 1.0, transformOrigin: "560px 640px" }}, {{ scale: 1.1, duration: {T(D[9] - .4)}, ease: "power2.in", immediateRender: false }}, 0.4);
      {fila_js("#s9-a", [w(9, "si"), w(9, "quieres"), w(9, "aprender")], T(D[9] + .1))}""",
    fuera=fila("s9-a", [("si", 0), ("quieres", 0), ("<br>", None), ("aprender", 1)]), sil=False)

# ================================================================ S10 · «física de verdad» (péndulo de Newton con las letras)
tf = w(10, "física"); LET = "FÍSICA"; AN = [118, 74, 128, 74, 142, 150]; G = 14; X0 = 540 - (sum(AN) + G * 5) / 2; XS = [X0 + sum(AN[:k]) + G * k + AN[k] / 2 for k in range(6)]
bolas = "".join(f'<div class="bo" id="s10-b{k}" style="left:{XS[k] - 100:.0f}px"><i></i><span>{c}</span></div>' for k, c in enumerate(LET))
escena(10, f"""
    .bo {{ position: absolute; top: -320px; width: 200px; height: 760px; transform-origin: 100px 0px; text-align: center; z-index: 3; }}
    .bo i {{ position: absolute; left: 96px; top: 0; width: 8px; height: 556px; background: #1a1a1a; border-radius: 4px; }}
    .bo span {{ position: absolute; left: 0; width: 200px; top: 500px; font-weight: 900; font-size: 214px; line-height: 1; {vol(AZUL, "#0d2f5c")} }}""", f"""
      FLASH0(tl, "#s10-fl", 0.4, 0.2);
      tl.fromTo({CAMS(10)}, {{ scale: 1.1, transformOrigin: "420px 700px" }}, {{ scale: 1.02, duration: {D[10]}, ease: "power2.out", immediateRender: false }}, 0);
      // la F golpea justo al decir «física»; el impulso pasa y sale la A, vuelve, y así
      const B = [0, 1, 2, 3, 4, 5].map((k) => document.getElementById("s10-b" + k)), T0 = {tf}, H = 0.46;
      VIVO(tl, {D[10]}, (s) => {{ let f = 0, a = 0;
        if (s < T0) f = 30 * Math.cos(Math.PI / 2 * Math.pow(Math.max(0, s) / T0, 1.4));
        else {{ const q = (s - T0) / H, n = Math.floor(q), v = Math.sin(Math.PI * (q - n)) * 9.5 * Math.pow(0.86, n); if (n % 2) f = v; else a = v; }}
        B.forEach((e, k) => {{ e.style.transform = `rotate(${{k === 0 ? f : k === 5 ? -a : 0}}deg)`; }}); }});
      {fila_js("#s10-a", [w(10, "de"), w(10, "verdad")], T(D[10] - .02))}""",
    detras=bolas, fuera=fila("s10-a", [("de", 0), ("verdad,", 1)]))
fx(10, tf, "canica", -2); fx(10, tf + .46, "canica", -5); fx(10, tf + .92, "canica", -8); fx(10, D[10], "aire", -6)

# ================================================================ S11 · «no vayas con principiantes» (la palabra tiembla y se cae)
Y = {k: w(11, k) for k in ("no", "vayas", "con", "principiantes")}; tg = T(Y["principiantes"] + .46)
escena(11, f"""
    #s11-pr {{ {vol("#7f8592", "#3a3f49", 7)} }}""", f"""
      LLEGA_CAM(tl, {CAMS(11)}, {{ scale: 1.14, filter: "blur(12px)", transformOrigin: "490px 640px" }}, 0.4);
      tl.fromTo({CAMS(11)}, {{ scale: 1.0 }}, {{ scale: 1.05, duration: {T(D[11] - .45)}, ease: "sine.inOut", immediateRender: false }}, 0.45);
      gsap.utils.toArray("#s11-pr .c").forEach((e, k) => {{ const r = [7, -9, 5, -6, 10, -4, 8, -10, 6, -7, 9, -5, 8][k], x = [-60, 40, -20, 70, -50, 30, -70, 50, -30, 60, -40, 20, -60][k];
        tl.fromTo(e, {{ opacity: 0, y: 70, rotation: r * 3, filter: "blur(8px)" }}, {{ opacity: 1, y: r * 1.6, rotation: r, filter: "blur(0px)", duration: 0.34, ease: "back.out(2)", immediateRender: false }}, {T(Y["principiantes"] - .04)} + k * 0.018);
        tl.to(e, {{ y: 1500 + r * 20, x: x, rotation: r * 14, duration: 0.5, ease: "power2.in" }}, {tg} + ((k * 5) % 13) * 0.012); }});
      {fila_js("#s11-a", [Y["no"], Y["vayas"], Y["con"]], T(D[11] - .06))}""",
    detras=tl_("s11-pr", "PRINCIPIANTES", 252, 128), fuera=fila("s11-a", [("no", 1), ("vayas", 0), ("con…", 0)]))
fx(11, Y["no"], "popduro", -7); fx(11, Y["principiantes"], "plop", -5); fx(11, tg + .02, "derrumbe", -4)

# ================================================================ S12 · «ven con el verdadero» (se gira de la pizarra y te señala)
Y = {k: w(12, k) for k in ("ven", "con", "el", "verdadero")}
escena(12, "", f"""
      LLEGA_CAM(tl, "#s12-cam", {{ x: -170, filter: "blur(20px)" }}, 0.4);
      tl.fromTo("#s12-cam", {{ scale: 1.0, transformOrigin: "600px 640px" }}, {{ scale: 1.1, duration: {T(D[12] - .56)}, ease: "power1.inOut", immediateRender: false }}, 0.4);
      tl.to("#s12-cam", {{ scale: 1.7, filter: "blur(18px)", duration: 0.16, ease: "power2.in" }}, {T(D[12] - .16)});
      {fila_js("#s12-a", [Y["ven"], Y["con"], Y["el"], Y["verdadero"]], T(D[12] + .1))}""",
    fuera=fila("s12-a", [("ven", 0), ("con", 0), ("el", 0), ("<br>", None), ("verdadero", 1)]), sil=False)
fx(12, 0, "whoosh", -6); fx(12, Y["ven"] + .3, "pop", -8); fx(12, D[12], "cine", 0)

# ================================================================ S13 · «especialista.» (golpe grande de la música; se abre la estrella de la academia)
tq = w(13, "especialista")
escena(13, f"""
    #s13-es {{ {vol(ROJO, "#7d0b11", 9)} opacity: 0; }} #s13-es .c {{ opacity: 1; }}
    #s13-st {{ position: absolute; left: 60px; top: 190px; width: 820px; height: 820px; z-index: 2; }}
    #s13-st img {{ position: absolute; inset: 0; width: 820px; height: 820px; opacity: 0; }}""", f"""
      FLASH0(tl, "#s13-fl", 0.9, 0.35);
      tl.fromTo({CAMS(13)}, {{ scale: 1.2, transformOrigin: "470px 620px" }}, {{ scale: 1.0, duration: 0.7, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo({CAMS(13)}, {{ scale: 1.0 }}, {{ scale: 1.05, duration: {T(D[13] - .7)}, ease: "sine.inOut", immediateRender: false }}, 0.7);
      [1, 2, 3, 4, 5, 6, 7, 8].forEach((k) => tl.fromTo("#s13-b" + k, {{ opacity: 0, scale: 0.35, rotation: -60 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.7, ease: "back.out(1.4)", transformOrigin: "50% 50%", immediateRender: false }}, 0.02 + k * 0.03));
      tl.fromTo("#s13-st", {{ rotation: -10 }}, {{ rotation: 14, duration: {D[13]}, ease: "none", transformOrigin: "50% 50%", immediateRender: false }}, 0);
      ESTAMPA(tl, "#s13-es", {T(max(0, tq - .08))}, 1.6);""",
    detras=f"""<div id="s13-st" {OV}>{"".join(f'<img id="s13-b{k}" src="assets/img/brazos/b{k}.png" alt="" {OV}>' for k in range(1, 9))}</div>{tl_("s13-es", "ESPECIALISTA", 96, 140, z=3)}""", velo=False)
fx(13, 0, "golpe", 0); fx(13, 0.02, "arpegio", -3); fx(13, .1, "destello", -8); fx(13, D[13], "barrido_a", -4)

# ================================================================ S14 · «Recuerda que nuestras clases son los días domingo.» (tira de la semana)
Y = {k: w(14, k) for k in ("recuerda", "que", "nuestras", "clases", "son", "los", "días", "domingo")}; td = Y["domingo"]
dias = "".join(f'<b class="di" id="s14-d{k}" style="left:{85 + 132 * k}px">{c}</b>' for k, c in enumerate("LMMJVSD"))
escena(14, f"""
    #s14-se {{ position: absolute; left: 0; top: 206px; width: 1080px; height: 130px; z-index: 18; }}
    .di {{ position: absolute; top: 0; width: 118px; height: 118px; border-radius: 50%; background: #fff; color: #1a1a1a; font-weight: 800; font-size: 60px; line-height: 118px; text-align: center; opacity: 0; box-shadow: 0 16px 34px rgba(0,0,0,.24); }}
    #s14-an {{ position: absolute; left: 73px; top: -12px; width: 142px; height: 142px; border-radius: 50%; border: 12px solid {ROJO}; opacity: 0; z-index: 2; }}
    #s14-do {{ {vol(ROJO, "#7d0b11", 9)} }}""", f"""
      LLEGA_CAM(tl, "#s14-cam", {{ y: -300, filter: "blur(20px)" }}, 0.45);
      tl.fromTo("#s14-cam", {{ scale: 1.0, transformOrigin: "570px 700px" }}, {{ scale: 1.07, duration: {T(D[14] - .45)}, ease: "sine.inOut", immediateRender: false }}, 0.45);
      tl.fromTo("#s14-se .di", {{ opacity: 0, y: -70, scale: 0.5, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "back.out(1.5)", stagger: 0.05, immediateRender: false }}, {T(Y["nuestras"])});
      // el aro recorre la semana y se queda en el domingo
      tl.fromTo("#s14-an", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power3.out", immediateRender: false }}, {T(Y["son"] - .12)});
      tl.fromTo("#s14-an", {{ x: 0 }}, {{ x: 792, duration: {T(td - .34 - Y["son"])}, ease: "power2.inOut", immediateRender: false }}, {T(Y["son"])});
      tl.fromTo("#s14-d6", {{ backgroundColor: "#ffffff", color: "#1a1a1a" }}, {{ backgroundColor: "{ROJO}", color: "#ffffff", duration: 0.12, immediateRender: false }}, {T(td - .36)});
      tl.fromTo("#s14-d6", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.25, duration: 0.1 }}, {{ scale: 1.1, duration: 0.14 }}], immediateRender: false }}, {T(td - .36)});
      tl.to("#s14-se", {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.16, ease: "power2.in" }}, {T(td - .12)});
      JUNTA(tl, "#s14-do", {T(td - .02)});
      {fila_js("#s14-a", [Y["recuerda"], Y["que"], Y["nuestras"], Y["clases"]], T(Y["son"] - .03))}
      {fila_js("#s14-b", [Y["son"], Y["los"], Y["días"]], T(D[14] - .02))}""",
    fuera=f"""<div id="s14-se" {OV}><div id="s14-an" {OV}></div>{dias}</div>{tl_("s14-do", "DOMINGO", 104, 196, z=18)}
    {fila("s14-a", [("recuerda", 1), ("que", 0), ("<br>", None), ("nuestras", 0), ("clases", 0)])}{fila("s14-b", [("son", 0), ("los", 0), ("días…", 0)])}""", sil=False)
fx(14, Y["nuestras"], "poplig", -6); fx(14, Y["nuestras"] + .12, "poplig", -8); fx(14, Y["nuestras"] + .24, "poplig", -9); fx(14, Y["son"] + .35, "aire", -8); fx(14, td, "marimba_2", -3); fx(14, td, "sello", -7)

# ================================================================ S15 · «Empezamos este 3 de enero.» (calendario de hojas que pasan)
t3 = w(15, "3"); TB = 0.6; VELO_FIN["s15"] = TB; F1, F2 = T(t3 - .30), T(t3 - .12)
hoja = lambda k, n: f'<div class="ho" id="s15-h{k}" style="z-index:{10 - k}"><span>{n}</span><b>{["viernes", "sábado", "domingo"][k]}</b><em></em></div>'
escena(15, f"""
    #s15-bg {{ right: -620px; background: radial-gradient(58% 60% at 39% 32%, #ff5a61, {ROJO} 52%, #a30d15); }}
    #s15-cam2 {{ opacity: 0; filter: drop-shadow(0 26px 40px rgba(0,0,0,.28)); }}
    #s15-ca {{ position: absolute; left: 520px; top: 170px; width: 500px; height: 610px; z-index: 4; opacity: 0; }}
    #s15-ca .cu2 {{ position: absolute; inset: 0; border-radius: 44px; background: #fff; box-shadow: 0 44px 80px rgba(70,0,5,.42); overflow: hidden; }}
    #s15-ca .cb {{ position: absolute; left: 0; top: 0; width: 500px; height: 146px; border-radius: 44px 44px 0 0; background: linear-gradient(170deg, #3f86d8, {AZUL} 60%, #123f78); color: #fff; font-weight: 900; font-size: 92px; line-height: 146px; text-align: center; letter-spacing: -0.03em; z-index: 12; }}
    #s15-ca .an {{ position: absolute; top: -34px; width: 26px; height: 78px; border-radius: 13px; background: linear-gradient(90deg, #d8dbe1, #fff, #aeb3bd); box-shadow: 0 6px 10px rgba(0,0,0,.25); z-index: 14; }}
    .ho {{ position: absolute; left: 0; top: 146px; width: 500px; height: 372px; background: #fff; transform-origin: 50% 0; backface-visibility: hidden; border-radius: 0 0 30px 30px; }}
    .ho span {{ position: absolute; inset: 0; font-weight: 900; font-size: 400px; line-height: 372px; text-align: center; letter-spacing: -0.05em; color: {AZUL}; }}
    .ho em {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.42)); opacity: 0; border-radius: inherit; }}
    .ho {{ height: 464px; border-radius: 0 0 44px 44px; }} .ho b {{ position: absolute; left: 0; bottom: 34px; width: 500px; text-align: center; font-weight: 800; font-size: 62px; line-height: 1; color: #1a1a1a; letter-spacing: -0.02em; }}
    #s15-b {{ left: 590px; width: 450px; top: 1230px; }}
    #s15-do {{ {vol(ROJO, "#7d0b11", 9)} }} #s15-do .c {{ opacity: 1; }}""", f"""
      tl.fromTo("#s15-cam", {{ scale: 1.14, transformOrigin: "490px 640px" }}, {{ scale: 1.08, duration: {TB}, ease: "sine.out", immediateRender: false }}, 0);
      tl.to("#s15-do", {{ y: -120, opacity: 0, filter: "blur(14px)", duration: 0.18, ease: "power2.in" }}, {T(TB - .16)});
      // golpe de la música: él se aparta y deja sitio al calendario
      ABRE(tl, "#s15-bg", {TB}, 42, 30, 0.45); tl.set("#s15-cam2", {{ opacity: 1 }}, {TB});
      tl.fromTo("#s15-cam2", {{ x: 0, y: 102, scale: 1.08, transformOrigin: "490px 1920px" }}, {{ x: -135, y: 0, scale: 0.93, duration: 0.55, ease: "expo.out", immediateRender: false }}, {TB});
      tl.fromTo("#s15-cam2", {{ scale: 0.93 }}, {{ scale: 0.96, duration: {T(D[15] - TB - .6)}, ease: "sine.inOut", immediateRender: false }}, {T(TB + .56)});
      tl.fromTo("#s15-ca", {{ opacity: 0, y: -260, x: 120, rotation: 16, scale: 0.7, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, x: 0, rotation: 3, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, {T(TB - .02)});
      tl.fromTo("#s15-ca", {{ rotation: 3, y: 0 }}, {{ rotation: 1, y: -12, duration: {T(D[15] - TB - .52)}, ease: "sine.inOut", immediateRender: false }}, {T(TB + .5)});
      // las hojas 1 y 2 pasan y queda el 3 al decirlo
      [["#s15-h0", {F1}], ["#s15-h1", {F2}]].forEach(([q, t]) => {{ tl.fromTo(q, {{ rotationX: 0, transformPerspective: 1100 }}, {{ rotationX: 100, transformPerspective: 1100, y: -10, duration: 0.24, ease: "power2.in", immediateRender: false }}, t);
        tl.fromTo(q + " em", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.24, ease: "power2.in", immediateRender: false }}, t); tl.set(q, {{ opacity: 0 }}, t + 0.24); }});
      tl.fromTo("#s15-h2 span", {{ scale: 0.9, color: "{AZUL}" }}, {{ keyframes: [{{ scale: 1.1, color: "{ROJO}", duration: 0.16, ease: "power2.out" }}, {{ scale: 1, duration: 0.45, ease: "elastic.out(1, 0.6)" }}], immediateRender: false }}, {T(t3 + .08)});
      {fila_js("#s15-a", [w(15, "empezamos")], T(TB - .02))}
      {fila_js("#s15-b", [w(15, "este"), t3, w(15, "de"), w(15, "enero")], T(D[15] - .02))}
      SALE(tl, "#s15-w", {T(D[15] - .15)}, {{ x: -420, filter: "blur(22px)" }}, 0.15);""",
    detras=f"""<div class="bg" id="s15-bg" {OV}></div>
      <div id="s15-ca" {OV}><div class="cu2"></div>{hoja(0, 1)}{hoja(1, 2)}{hoja(2, 3)}<div class="cb">ENERO</div><div class="an" style="left:120px"></div><div class="an" style="left:354px"></div></div>""",
    fuera=tl_("s15-do", "DOMINGO", 104, 196, z=18) + fila("s15-a", [("empezamos", 1)]) + fila("s15-b", [("este", 0), ("3", 1), ("<br>", None), ("de", 1), ("enero", 1)]))
fx(15, 0.02, "poplig", -7); fx(15, TB, "cine", -4); fx(15, F1 + .1, "hoja", -2); fx(15, F2 + .1, "hoja", -2); fx(15, t3 + .08, "arpegio", -3); fx(15, t3 + .08, "punch", -7); fx(15, D[15], "whoosh", -4)

# ================================================================ S16 · «Únete a la academia más exclusiva del Cusco, High Academy.»
Y = {k: w(16, k) for k in ("únete", "a", "la", "academia", "más", "exclusiva", "del", "cusco", "high", "academy")}
c_html, c_js = confeti("s16-k", 690, 400, n=20, dist=(340, 640), z=3); PI = 1.2
escena(16, f"""
    #s16-un {{ {vol(VERDE, "#014f2b", 9)} }} #s16-ex {{ {vol(AZUL, "#0d2f5c", 9)} }}
    #s16-ma {{ position: absolute; left: 0; top: 118px; width: 1080px; text-align: center; z-index: 4; }}
    #s16-lo {{ position: absolute; left: 412px; top: 60px; width: 560px; height: 555px; object-fit: contain; opacity: 0; z-index: 4; }}""", f"""
      LLEGA_CAM(tl, {CAMS(16)}, {{ x: 230, filter: "blur(22px)" }}, 0.4);
      tl.fromTo({CAMS(16)}, {{ scale: 1.0, transformOrigin: "590px 640px" }}, {{ scale: 1.03, duration: {T(PI - .42)}, ease: "sine.out", immediateRender: false }}, 0.41);
      tl.fromTo({CAMS(16)}, {{ scale: 1.03 }}, {{ scale: 1.12, duration: 0.35, ease: "expo.out", immediateRender: false }}, {PI});
      tl.fromTo({CAMS(16)}, {{ scale: 1.12 }}, {{ scale: 1.0, duration: 0.6, ease: "expo.out", immediateRender: false }}, {T(Y["high"] - .03)});
      CAE(tl, "#s16-un", {T(max(0.02, Y["únete"] - .06))});
      tl.to("#s16-un", {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {T(Y["más"] - .16)});
      tl.fromTo("#s16-mac", {{ opacity: 0, scale: 0.4, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.4, ease: "back.out(1.7)", immediateRender: false }}, {T(Y["más"])});
      GIRA(tl, "#s16-ex", {T(Y["exclusiva"] - .05)});
      tl.to(["#s16-ex", "#s16-ma"], {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {T(Y["high"] - .2)});
      tl.fromTo("#s16-lo", {{ opacity: 0, scale: 0.35, rotation: -80, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.65, ease: "expo.out", immediateRender: false }}, {T(Y["high"] - .04)});
      tl.fromTo("#s16-lo", {{ rotation: 0 }}, {{ rotation: 7, duration: {T(D[16] - Y["high"] - .62)}, ease: "sine.inOut", immediateRender: false }}, {T(Y["high"] + .62)});
      {confeti_js(c_js, Y["high"])}
      {fila_js("#s16-a", [Y["a"], Y["la"], Y["academia"]], T(Y["más"] - .03))}
      {fila_js("#s16-b", [Y["del"], Y["cusco"]], T(Y["high"] - .03))}
      {fila_js("#s16-c", [Y["high"], Y["academy"]], T(D[16] + .1))}""",
    detras=f"""{c_html}{tl_("s16-un", "¡ÚNETE!", 196, 220)}<div id="s16-ma" {OV}><span class="chp" id="s16-mac">más</span></div>{tl_("s16-ex", "EXCLUSIVA", 212, 176)}
      <img id="s16-lo" src="assets/img/logo-high-academy_disco-blanco.png" alt="High Academy" {OV}>""",
    fuera=fila("s16-a", [("a", 0), ("la", 0), ("academia", 1)]) + fila("s16-b", [("del", 0), ("Cusco,", 1)]) + fila("s16-c", [("High", 1), ("Academy", 1)]))
fx(16, Y["únete"], "popduro", -4); fx(16, Y["academia"], "marimba_1", -7); fx(16, Y["exclusiva"], "barrido_a", -8); fx(16, Y["cusco"], "marimba_1", -6)
fx(16, Y["high"], "arpegio", -2); fx(16, Y["high"], "golpe", -4); fx(16, Y["high"] + .05, "magia", -8); fx(16, D[16], "whoosh", -4)

# ================================================================ S17 · te señala y de su dedo sale la estrella que abre el cierre
XF, YF, F17 = 655, 880, D[17]
escena(17, f"""
    #s17-un {{ {vol(AMARILLO, "#3b0a47", 10)} opacity: 0; }} #s17-un .c {{ opacity: 1; }}
    .on {{ position: absolute; left: {XF - 150}px; top: {YF - 150}px; width: 300px; height: 300px; border-radius: 50%; border: 12px solid {AMARILLO}; opacity: 0; z-index: 21; }}""", f"""
      LLEGA_CAM(tl, {CAMS(17)}, {{ x: 170, filter: "blur(20px)" }}, 0.4);
      tl.fromTo({CAMS(17)}, {{ scale: 1.0, transformOrigin: "{XF}px {YF}px" }}, {{ scale: 1.12, duration: {T(F17 - .4)}, ease: "power1.in", immediateRender: false }}, 0.4);
      ESTAMPA(tl, "#s17-un", 0.12, 1.6);
      [0, 1].forEach((k) => tl.fromTo("#s17-o" + k, {{ opacity: 0.95, scale: 0.4 }}, {{ opacity: 0, scale: 2.1, duration: 0.7, ease: "power2.out", immediateRender: false }}, 0.3 + k * 0.17));
      tl.set(["#s17-ia", "#s17-ib"], {{ scale: 0, svgOrigin: "{XF} {YF}" }}, 0);
      tl.fromTo("#s17-ia", {{ scale: 0, rotation: 0, svgOrigin: "{XF} {YF}" }}, {{ scale: 16, rotation: 60, svgOrigin: "{XF} {YF}", duration: 0.36, ease: "power2.in", immediateRender: false }}, {T(F17 - .38)});
      tl.fromTo("#s17-ib", {{ scale: 0, rotation: 0, svgOrigin: "{XF} {YF}" }}, {{ scale: 16, rotation: 75, svgOrigin: "{XF} {YF}", duration: 0.29, ease: "power2.in", immediateRender: false }}, {T(F17 - .3)});""",
    detras=tl_("s17-un", "¡ÚNETE!", 196, 232),
    fuera=f"""<div class="on" id="s17-o0" {OV}></div><div class="on" id="s17-o1" {OV}></div>
    <svg class="iris" id="s17-iris" viewBox="0 0 1080 1920" {OV}><g id="s17-ia"><polygon points="{estrella8(XF, YF, 150, 92)}" fill="{AMARILLO}"/></g><g id="s17-ib"><polygon points="{estrella8(XF, YF, 150, 92)}" fill="#fff"/></g></svg>""", velo=False)
fx(17, .14, "sello", -4); fx(17, .3, "pop", -7); fx(17, F17 - .02, "cine", 0)

# ================================================================ cierre del cliente (8 s, el aprobado en los vídeos 2 y 3, sin cambios)
V3 = (R.parents[2] / "video-003_high-academy/03_escenas/reel/compositions/s7.html").read_text()
(C / f"s{NC}.html").write_text(V3.replace("s7-", f"s{NC}-").replace('"s7"', f'"s{NC}"'))
fx(0, FIN, "caida", -2); fx(0, FIN + .05, "arpegio", -4); fx(0, FIN + .9, "aire", -5); fx(0, FIN + 1.45, "punch", -3); fx(0, FIN + 1.6, "destello", -8); fx(0, FIN + 4.8, "destello", -9)

# ================================================================ index
fila_i = lambda i, a, d: f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{a}" data-duration="{d}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>'
esc = "\n".join([fila_i(i, SEG[i][1], SEG[i][2]) for i in SEG] + [fila_i(NC, FIN, CIERRE)])
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Trayectoria comprobada (vídeo 5, {VER})</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #f4f4f4; }}
      #root {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_{VER}.py (EDL: ../../edl.json) -->
{esc}
      <audio id="audio" class="clip" src="assets/audio/mezcla_{VER}.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
(R / f"momentos_{VER}.json").write_text(json.dumps({"efectos": [{"t": t, "efecto": e, "ajuste_db": a} for t, e, a in sorted(SFX)], "fin_voz": FIN, "total": TOTAL}, indent=1, ensure_ascii=False))
print("ok", TOTAL, len(SFX), "efectos", sorted({e for _, e, _ in SFX}))
