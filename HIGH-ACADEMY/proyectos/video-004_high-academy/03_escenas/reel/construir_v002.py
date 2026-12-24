"""High Academy · vídeo 4 «Cómo llegar a High Academy», v002.
v002 (24-12-2026): «si vas a agregar números cambia de diseño, otro animado, profesional, no robótico, elegante, llamativo, acorde»:
  la cifra del cuarto piso deja el rombo rojo y rueda dentro de la estrella del logo, cuyos brazos se abren de dos en dos con cada piso.
Pedido (23-12-2026): tomas del vídeo + tomas de apoyo de dron + vídeo de referencia; «ya sabes el estilo de la academia», música acorde,
efectos de sonido y la animación de cierre con la imagen de cierre.
- Estilo de la academia (base_ha.py = vídeo 3 aprobado): Poppins, subtítulo a la altura del vaquero, títulos y logo detrás de la cabeza.
- De la referencia (REFERENCIAS/video-004): la historia (gancho → puente → ¡sígannos! → edificio → entrada → cuarto piso → llegada),
  las etiquetas de lugar blancas con línea, y los círculos amarillo y azul como transición.
- Etiquetas pegadas a la imagen del dron: 02_recursos/seguimiento/seguimiento.json.
Datos: solo lo que dicen las voces, el letrero del edificio («Academia preuniversitaria») y la imagen de cierre.
Uso: python3 construir_v001.py (en 03_escenas/reel) → compositions/, index.html, momentos_v002.json"""
import json
from base_ha import *
import base_ha as B
VER = "v002"; P = R.parent.parent
EDL = json.loads((P / "edl.json").read_text()); PAL = json.loads((P / "01_transcripcion/palabras_montaje.json").read_text())
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}; D = {n: SEG[n][2] for n in SEG}
TR = json.loads((P / "02_recursos/seguimiento/seguimiento.json").read_text())
FIN, CIERRE = EDL["fin_voz"], 8.0; TOTAL = round(FIN + CIERRE, 3); SFX = []
nor = lambda s: s.strip("¿?¡!,.:").lower()
def w(n, tx, k=0):
    """Instante local (escena n) de la k-ésima vez que se dice la palabra en esa escena (o justo antes)."""
    a, d = SEG[n][1], SEG[n][2]
    return max(0.0, round([p["start"] for p in PAL if a - 0.35 <= p["start"] < a + d and nor(p["text"]) == tx][k] - a, 3))
BAJA = [(1.55, 1.95, -5), (15.1, 15.3, -4), (26.8, 26.9, -4)]     # v002: efectos que pisaban «más exclusiva», «¡sígannos!» y «si quieres»
def fx(n, t, e, adj=0):
    g = round((SEG[n][1] if n else 0) + t, 3); SFX.append((g, e, adj + sum(d for a, b, d in BAJA if a <= g <= b)))

B.BASE += f"""
    /* etiqueta de lugar (referencia del cliente): tarjeta blanca con línea hasta el punto real de la imagen */
    .loc {{ position: absolute; display: flex; align-items: center; gap: 24px; padding: 20px 40px 22px 26px; border-radius: 30px; background: #fff; opacity: 0; z-index: 8;
      white-space: nowrap; box-shadow: 0 24px 60px rgba(0,0,0,.34); }}
    .loc .a {{ display: block; font-weight: 600; font-size: 46px; line-height: 1.1; color: #1A1A1A; letter-spacing: -0.01em; }}
    .loc .b {{ display: block; font-weight: 900; font-size: 92px; line-height: 1; color: {AZUL}; letter-spacing: -0.04em; }}
    .loc img {{ width: 150px; height: 150px; object-fit: contain; flex: none; }}
    .cap {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; overflow: visible; z-index: 7; }}
    .circ {{ position: absolute; inset: 0; z-index: 40; pointer-events: none; }}
    .ico2 {{ position: relative; flex: none; width: 130px; height: 130px; overflow: visible; }}"""
B.JS += """
      // ---- vídeo 4 · transiciones que siguen la historia: la cámara despega (persona → dron), se lanza en picado (dron → persona) y barre
      const SALE = (tl, sel, t, v) => tl.to(sel, Object.assign({ duration: 0.2, ease: "power2.in" }, v), t);
      const LLEGA_CAM = (tl, sel, v, d = 0.5) => tl.fromTo(sel, v, { x: 0, y: 0, scale: 1, filter: "blur(0px)", duration: d, ease: "expo.out", immediateRender: false }, 0);
      const FLASH0 = (tl, sel, o = 0.55) => tl.fromTo(sel, { opacity: o }, { opacity: 0, duration: 0.25, ease: "power2.out", immediateRender: false }, 0);
      // círculos de color (referencia): tapan al final de una escena y se abren al principio de la siguiente
      const TAPA = (tl, sel, t, x, y) => tl.fromTo(sel, { clipPath: `circle(0% at ${x}% ${y}%)` }, { clipPath: `circle(150% at ${x}% ${y}%)`, duration: 0.3, ease: "power2.in", immediateRender: false }, t);
      const ABRE = (tl, sel, t, x, y) => tl.fromTo(sel, { clipPath: `circle(0% at ${x}% ${y}%)` }, { clipPath: `circle(150% at ${x}% ${y}%)`, duration: 0.55, ease: "power3.out", immediateRender: false }, t);
      const LOC = (tl, sel, t) => tl.fromTo(sel, { opacity: 0, scaleX: 0.25, y: 34, filter: "blur(10px)" }, { opacity: 1, scaleX: 1, y: 0, filter: "blur(0px)", duration: 0.55, ease: "expo.out", immediateRender: false }, t);
      // dibujo ligado al segundo exacto: cada fotograma se calcula solo con su tiempo
      const VIVO = (tl, dur, f) => { const r = { s: 0 }; tl.fromTo(r, { s: 0 }, { s: dur, duration: dur, ease: "none", onUpdate: () => f(r.s) }, 0); f(0); };
      const EN = (a, s) => { const q = Math.min(a.length - 1.001, Math.max(0, s * 30)), i = Math.floor(q), u = q - i; return [a[i][0] + (a[i + 1][0] - a[i][0]) * u, a[i][1] + (a[i + 1][1] - a[i][1]) * u]; };
      const SUAVE = (s, a, d) => { const u = Math.min(1, Math.max(0, (s - a) / d)); return 1 - Math.pow(1 - u, 3); };"""

V = lambda n, id_="v": vid(f"s{n}-{id_}", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])
SIL = lambda n: vid(f"s{n}-sil", f"assets/video/{SEG[n][0]}_silueta.webm", 0, D[n], "data-layout-allow-occlusion")
def escena(n, css, dentro, fuera, js, detras="", sil=False):
    """dentro = pegado a la imagen (se mueve con ella); detras = entre el fondo y las chicas; fuera = fijo en pantalla."""
    s2 = f'\n      <div class="cam" id="s{n}-cam2" style="z-index:5">{SIL(n)}</div>' if sil else ""
    comp(f"s{n}", D[n], css, f"""
    <div class="wh" id="s{n}-w">
      <div class="cam" id="s{n}-cam">{V(n)}{dentro}</div>
      {detras}{s2}
    </div>
    {fuera}
    <div class="flash" id="s{n}-fl"></div>""", js)
T = lambda x: round(x, 3)
def vol(cara, canto, n=8):
    """Título con volumen (el acabado del «35» aprobado en el vídeo 3): cara de un color de la marca y canto oscuro."""
    return f"color: {cara}; text-shadow: " + ", ".join(f"{k}px {k}px 0 {canto}" for k in range(1, n + 1)) + ", 18px 22px 34px rgba(0,0,0,.35);"
OV = "data-layout-allow-overlap data-layout-allow-occlusion data-layout-allow-safe-zone data-layout-allow-overflow"

# ================================================================ S1 · «¿Quieres ser parte de la academia más exclusiva del Cusco? Te enseñamos cómo llegar a High Academy.»
Y = {k: w(1, k) for k in ("quieres", "ser", "parte", "de", "la", "academia", "más", "exclusiva", "del", "cusco", "te", "enseñamos", "cómo", "llegar", "a", "high", "academy")}
c_html, c_js = confeti("s1-k", 540, 380, n=18, dist=(320, 600), z=3)
escena(1, f"""
    #s1-exc {{ position: absolute; left: 0; top: 280px; width: 1080px; height: 310px; display: flex; flex-direction: column; align-items: center; gap: 6px; z-index: 2; }}
    #s1-exc .t {{ font-weight: 900; font-size: 166px; line-height: 1; letter-spacing: -0.045em; white-space: nowrap; {vol("#fff", "#123f78")} }}
    #s1-exc .t .c {{ opacity: 0; }}
    #s1-logo {{ position: absolute; left: 250px; top: 96px; width: 580px; height: 575px; object-fit: contain; opacity: 0; z-index: 4; }}""", "",
    f"""{fila("s1-a", [("¿quieres", 0), ("ser", 0), ("parte", 0), ("<br>", None), ("de", 0), ("la", 0), ("academia", 1)])}
    {fila("s1-b", [("del", 0), ("Cusco?", 1)])}
    {fila("s1-c", [("te", 0), ("enseñamos", 0), ("<br>", None), ("cómo", 0), ("llegar", 1)])}
    {fila("s1-d", [("a", 0), ("High", 1), ("Academy", 1)])}""", f"""
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.12, transformOrigin: "540px 760px" }}, {{ scale: 1.0, duration: 0.7, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo(["#s1-cam", "#s1-cam2"], {{ scale: 1.0 }}, {{ scale: 1.05, duration: {T(D[1] - 0.7)}, ease: "sine.inOut", immediateRender: false }}, 0.7);
      {fila_js("#s1-a", [Y["quieres"], Y["ser"], Y["parte"], Y["de"], Y["la"], Y["academia"]], Y["más"])}
      CHIP(tl, "#s1-mas", {Y["más"]}, {T(Y["te"] - 0.05)}); GIRA(tl, "#s1-ex", {Y["exclusiva"]});
      tl.to("#s1-ex", {{ opacity: 0, y: -24, filter: "blur(10px)", duration: 0.24, ease: "power2.in" }}, {T(Y["te"] - 0.26)});
      {fila_js("#s1-b", [Y["del"], Y["cusco"]], T(Y["te"] - 0.04))}
      {fila_js("#s1-c", [Y["te"], Y["enseñamos"], Y["cómo"], Y["llegar"]], Y["a"])}
      {fila_js("#s1-d", [Y["a"], Y["high"], Y["academy"]], T(D[1] - 0.02))}
      tl.fromTo("#s1-logo", {{ opacity: 0, scale: 0.4, rotation: -70, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.65, ease: "expo.out", immediateRender: false }}, {T(Y["high"] - 0.04)});
      tl.fromTo("#s1-logo", {{ rotation: 0 }}, {{ rotation: 7, duration: {T(D[1] - Y["high"] - 0.6)}, ease: "sine.inOut", immediateRender: false }}, {T(Y["high"] + 0.6)});
      {confeti_js(c_js, Y["high"] + 0.08)}
      SALE(tl, "#s1-w", {T(D[1] - 0.16)}, {{ scale: 1.22, filter: "blur(10px)", duration: 0.16 }}); tl.to("#s1-fl", {{ opacity: 0.5, duration: 0.1, ease: "power2.in" }}, {T(D[1] - 0.1)});""",
    detras=f"""<div id="s1-exc" {OV}>{chip("s1-mas", "más")}<div class="t" id="s1-ex">{letras("EXCLUSIVA")}</div></div>
      {c_html}
      <img id="s1-logo" src="assets/img/logo-high-academy_disco-blanco.png" alt="High Academy" {OV}>""", sil=True)
fx(1, 0.0, "aire", -4); fx(1, Y["más"], "pop", -3); fx(1, Y["exclusiva"] + .05, "barrido_a", -4); fx(1, Y["cusco"], "marimba_1", -5)
fx(1, Y["high"], "arpegio", -2); fx(1, Y["high"] + .02, "whoosh", -4); fx(1, D[1], "cine", -2)

# ================================================================ S2 · «Nos encontramos en el…»
escena(2, "", "", fila("s2-a", [("nos", 0), ("encontramos", 1), ("<br>", None), ("en", 0), ("el…", 0)]), f"""
      FLASH0(tl, "#s2-fl"); LLEGA_CAM(tl, "#s2-w", {{ scale: 1.16, filter: "blur(10px)" }});
      tl.fromTo("#s2-cam", {{ scale: 1.08, transformOrigin: "480px 700px" }}, {{ scale: 1.13, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      {fila_js("#s2-a", [w(2, "nos"), w(2, "encontramos"), w(2, "en"), w(2, "el")], T(D[2] + 0.02))}
      // despegue: la cámara sube hacia el dron
      SALE(tl, "#s2-w", {T(D[2] - 0.2)}, {{ y: 420, scale: 1.55, filter: "blur(18px)" }});""")
fx(2, D[2] + .02, "cohete", 0)

# ================================================================ S3 · dron: «paradero o puente de Marcavalle, carril de bajada.»
I_BAJA = f'<svg class="ico2" id="s3-ch" viewBox="0 0 130 130" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))">' + "".join(f'<polyline class="ln ch" points="25,{y} 65,{y + 30} 105,{y}" stroke="{AMARILLO if k != 1 else "#fff"}" stroke-width="13"/>' for k, y in enumerate((14, 50, 86))) + "</svg>"
escena(3, f"""
    #s3-loc {{ left: 170px; bottom: 1356px; width: 740px; }}
    #s3-loc .b {{ height: 0; }}
    #s3-loc .c {{ opacity: 0; }}""", f"""
        <svg class="cap" viewBox="0 0 1080 1920" {OV}><line id="s3-li" stroke="#fff" stroke-width="7" stroke-linecap="round"/>
          <ellipse id="s3-o1" fill="none" stroke="#fff" stroke-width="5"/><ellipse id="s3-o2" fill="none" stroke="{AMARILLO}" stroke-width="5"/><circle id="s3-pt" r="15" fill="{ROJO}" stroke="#fff" stroke-width="7"/></svg>
        <div class="loc" id="s3-loc" {OV}><svg width="92" height="110" viewBox="0 0 104 124"><path d="M52 120 C52 120 8 74 8 46 A44 44 0 0 1 96 46 C96 74 52 120 52 120 Z" fill="{ROJO}"/><circle cx="52" cy="46" r="17" fill="#fff"/></svg>
          <div><span class="a">paradero o puente</span><span class="b" id="s3-mv">{letras("Marcavalle")}</span></div></div>""",
    fila("s3-a", [("carril", 0), ("de", 0), ("bajada", 1)], I_BAJA), f"""
      const PU = {json.dumps(TR["p03_DRON1"]["puente"])};
      LLEGA_CAM(tl, "#s3-w", {{ y: -300, scale: 1.6, filter: "blur(20px)" }}, 0.55);
      tl.fromTo("#s3-cam", {{ scale: 1.0, transformOrigin: "540px 800px" }}, {{ scale: 1.07, duration: {D[3]}, ease: "none", immediateRender: false }}, 0);
      LOC(tl, "#s3-loc", 0.12);
      tl.fromTo("#s3-loc .a", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "expo.out", immediateRender: false }}, 0.24);
      tl.fromTo("#s3-loc .b", {{ height: 0 }}, {{ height: 94, duration: 0.4, ease: "power3.out", immediateRender: false }}, {T(w(3, "marcavalle") - .16)});
      tl.fromTo("#s3-mv .c", {{ opacity: 0, y: 50, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", stagger: 0.03, immediateRender: false }}, {T(w(3, "marcavalle") - .02)});
      const $ = (i) => document.getElementById(i);
      VIVO(tl, {D[3]}, (s) => {{ const [x, y] = EN(PU, s), k = SUAVE(s, 0.02, 0.35), x0 = 540, y0 = 560;
        const L = $("s3-li"); L.setAttribute("x1", x); L.setAttribute("y1", y - 14); L.setAttribute("x2", x + (x0 - x) * k); L.setAttribute("y2", y - 14 + (y0 - y + 14) * k); L.setAttribute("opacity", k > 0 ? 1 : 0);
        const c = $("s3-pt"); c.setAttribute("cx", x); c.setAttribute("cy", y); c.setAttribute("r", 15 * k);
        [["s3-o1", 0], ["s3-o2", 0.55]].forEach(([i, d]) => {{ const u = s < d ? 0 : ((s - d) % 1.1) / 1.1, e = $(i); e.setAttribute("cx", x); e.setAttribute("cy", y); e.setAttribute("rx", 20 + 90 * u); e.setAttribute("ry", 9 + 38 * u); e.setAttribute("opacity", s < d ? 0 : 0.95 * (1 - u)); }}); }});
      {fila_js("#s3-a", [w(3, "carril"), w(3, "de", 1), w(3, "bajada")], T(D[3] - 0.06))}
      tl.fromTo("#s3-ch .ch", {{ opacity: 0, y: -26 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "expo.out", stagger: 0.09, immediateRender: false }}, {w(3, "carril")});
      tl.fromTo("#s3-ch", {{ y: 0 }}, {{ y: 14, duration: 0.31, ease: "sine.inOut", yoyo: true, repeat: 2, immediateRender: false }}, {T(w(3, "carril") + .4)});
      // picado de vuelta a la calle
      SALE(tl, "#s3-w", {T(D[3] - 0.22)}, {{ scale: 2.1, y: 60, filter: "blur(18px)", duration: 0.22 }});""")
fx(3, 0.14, "pop", -1); fx(3, w(3, "marcavalle"), "flecha", -4); fx(3, w(3, "carril"), "poplig", -3); fx(3, w(3, "carril") + .1, "poplig", -4); fx(3, w(3, "carril") + .2, "poplig", -5); fx(3, D[3], "whoosh", -1)

# ================================================================ S4 · «Sí, aquí,»
escena(4, "", "", f"""{fila("s4-a", [("sí,", 0), ("aquí", 1)])}""", f"""
      FLASH0(tl, "#s4-fl", 0.4); LLEGA_CAM(tl, "#s4-w", {{ scale: 1.5, filter: "blur(16px)" }});
      tl.fromTo("#s4-cam", {{ scale: 1.08, transformOrigin: "640px 700px" }}, {{ scale: 1.1, duration: {w(4, "aquí")}, ease: "none", immediateRender: false }}, 0);
      tl.to("#s4-cam", {{ scale: 1.3, duration: 0.42, ease: "power3.out" }}, {T(w(4, "aquí") - .02)});
      {fila_js("#s4-a", [w(4, "sí"), w(4, "aquí")], T(D[4] + .02))}
      tl.set("#s4-a .txt", {{ fontSize: 112 }}, 0);
      SALE(tl, "#s4-w", {T(D[4] - 0.2)}, {{ y: 420, scale: 1.55, filter: "blur(18px)" }});""")
fx(4, w(4, "aquí"), "golpe", -5); fx(4, D[4] + .02, "cohete", -1)

# ================================================================ S5 · dron: «a unos pasos del paradero.» + recorrido del paradero al edificio
ND = 30
escena(5, f"""
    #s5-cam {{ transform-origin: 620px 1920px; }}
    #s5-pa {{ position: absolute; left: 0; top: 0; padding: 10px 26px 12px; border-radius: 20px; background: #fff; font-weight: 800; font-size: 44px; line-height: 1.1; color: #1A1A1A; opacity: 0; z-index: 9;
      box-shadow: 0 14px 34px rgba(0,0,0,.32); white-space: nowrap; }}
    #s5-pin {{ position: absolute; left: 0; top: 0; width: 230px; height: 290px; opacity: 0; z-index: 10; }}
    #s5-pin svg {{ position: absolute; inset: 0; width: 230px; height: 290px; overflow: visible; filter: drop-shadow(0 16px 26px rgba(0,0,0,.4)); }}
    #s5-pin img {{ position: absolute; left: 24px; top: 22px; width: 182px; height: 180px; object-fit: contain; }}""", f"""
        <svg class="cap" viewBox="0 0 1080 1920" {OV}><g id="s5-dots">{"".join(f'<circle r="0" fill="{AMARILLO if k % 2 == 0 else "#fff"}"/>' for k in range(ND))}</g>
          <ellipse id="s5-oa" fill="none" stroke="{AMARILLO}" stroke-width="6"/><circle id="s5-a" r="0" fill="{ROJO}" stroke="#fff" stroke-width="7"/>
          <ellipse id="s5-ob" fill="none" stroke="#fff" stroke-width="6"/></svg>
        <div id="s5-pa" {OV}>paradero</div>
        <div id="s5-pin" {OV}><svg viewBox="0 0 230 290"><path d="M115 286 C115 286 10 182 10 112 A105 105 0 0 1 220 112 C220 182 115 286 115 286 Z" fill="#fff"/></svg><img src="assets/img/logo-high-academy_transparente.png" alt="High Academy"></div>""",
    fila("s5-s", [("a", 0), ("unos", 0), ("pasos", 1), ("<br>", None), ("del", 0), ("paradero", 1)], top=1400) + '\n    <div class="circ" id="s5-t1" style="background:' + AMARILLO + '" data-layout-ignore></div>', f"""
      const PA = {json.dumps(TR["p05_DRON5"]["paradero"])}, ED = {json.dumps(TR["p05_DRON5"]["edificio"])};
      LLEGA_CAM(tl, "#s5-w", {{ y: -300, scale: 1.6, filter: "blur(20px)" }}, 0.55);
      tl.set("#s5-t1", {{ clipPath: "circle(0% at 85% 80%)" }}, 0);
      tl.fromTo("#s5-cam", {{ scale: 1.2 }}, {{ scale: 1.27, duration: {D[5]}, ease: "none", immediateRender: false }}, 0);
      {fila_js("#s5-s", [0, w(5, "unos"), w(5, "pasos"), w(5, "del"), w(5, "paradero")], 2.35)}
      const $ = (i) => document.getElementById(i), DS = [...$("s5-dots").children], T0 = 0.55, TD = 1.05, TB = T0 + TD;
      tl.fromTo("#s5-pa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2, immediateRender: false }}, 0.32);
      tl.set("#s5-pin", {{ opacity: 1 }}, TB - 0.12);
      VIVO(tl, {D[5]}, (s) => {{ const a = EN(PA, s), b = EN(ED, s), cx = a[0] * 0.62 + b[0] * 0.38 - 40, cy = Math.min(a[1], b[1]) - 60, u = SUAVE(s, T0, TD);
        DS.forEach((d, i) => {{ const q = (i + 0.7) / {ND}, r = 1 - q, k = Math.min(1, Math.max(0, (u - q) * {ND} / 2.2));
          d.setAttribute("cx", r * r * a[0] + 2 * r * q * cx + q * q * b[0]); d.setAttribute("cy", r * r * a[1] + 2 * r * q * cy + q * q * b[1]); d.setAttribute("r", 9.5 * k * (1 + 0.45 * Math.max(0, Math.cos(6.283 * (q * 2.2 - s * 1.5))))); }});
        const ka = SUAVE(s, 0.12, 0.35), A = $("s5-a"); A.setAttribute("cx", a[0]); A.setAttribute("cy", a[1]); A.setAttribute("r", 17 * ka);
        const o = (id, p, t0) => {{ const e = $(id), v = s < t0 ? 0 : ((s - t0) % 1.0) / 1.0; e.setAttribute("cx", p[0]); e.setAttribute("cy", p[1]); e.setAttribute("rx", 20 + 80 * v); e.setAttribute("ry", 10 + 36 * v); e.setAttribute("opacity", s < t0 ? 0 : 0.95 * (1 - v)); }};
        o("s5-oa", a, 0.15); o("s5-ob", b, TB);
        $("s5-pa").style.transform = `translate(${{a[0] + 40}}px, ${{a[1] - 32}}px) scale(${{0.6 + 0.4 * SUAVE(s, 0.32, 0.35)}})`;
        const kp = SUAVE(s, TB - 0.12, 0.4), sq = s > TB + 0.1 ? 0.05 * Math.exp(-6 * (s - TB - 0.1)) * Math.cos(16 * (s - TB - 0.1)) : 0;
        $("s5-pin").style.transformOrigin = "115px 286px"; $("s5-pin").style.transform = `translate(${{b[0] - 115}}px, ${{b[1] - 286 - 330 * (1 - kp)}}px) scale(${{1 + sq}}, ${{1 - sq}})`; $("s5-pin").style.filter = `blur(${{8 * (1 - kp)}}px)`; }});
      // círculo amarillo de la referencia
      TAPA(tl, "#s5-t1", {T(D[5] - 0.28)}, 85, 80);""")
fx(5, 0.14, "pop", -3); fx(5, 0.55, "flecha", -2)
for k in range(5): fx(5, 0.6 + 0.19 * k, "poplig", -7 + k * .6)
fx(5, 1.6, "popduro", 0); fx(5, 1.62, "marimba_2", -4); fx(5, D[5] - .02, "cine", -1)

# ================================================================ S6 · «¡Sígannos!»
ts = w(6, "sígannos")
escena(6, f"#root {{ background: {AMARILLO}; }} #s6-tit {{ {vol(AMARILLO, '#3b0a47')} }}", "", '<div class="circ" id="s6-t1" style="background:#0000" data-layout-ignore></div>', f"""
      ABRE(tl, "#s6-w", 0.07, 50, 55); ABRE(tl, "#s6-az", 0, 50, 55);
      tl.fromTo(["#s6-cam", "#s6-cam2"], {{ scale: 1.12, transformOrigin: "560px 760px" }}, {{ scale: 1.0, duration: 0.8, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo(["#s6-cam", "#s6-cam2"], {{ scale: 1.0 }}, {{ scale: 1.14, duration: 0.5, ease: "power3.out", immediateRender: false }}, {T(ts - .02)});
      tl.fromTo(["#s6-cam", "#s6-cam2"], {{ scale: 1.14 }}, {{ scale: 1.1, duration: 0.9, ease: "sine.inOut", immediateRender: false }}, {T(ts + .5)});
      DROP(tl, "#s6-tit", {T(ts - .02)}, {T(D[6] - .02)});
      SALE(tl, "#s6-w", {T(D[6] - 0.2)}, {{ x: -420, scale: 1.5, filter: "blur(18px)" }});""",
    detras=tit("s6-tit", "¡SÍGANNOS!", 372, 148, AMARILLO, z=2), sil=True)
# el círculo azul va entre el fondo amarillo y la escena
p6 = C / "s6.html"; p6.write_text(p6.read_text().replace('<div class="wh" id="s6-w">', f'<div class="circ" id="s6-az" style="background:{AZUL};z-index:0" data-layout-ignore></div>\n    <div class="wh" id="s6-w" style="z-index:1">').replace('<div class="circ" id="s6-t1" style="background:#0000" data-layout-ignore></div>', ""))
fx(6, 0.12, "pasos", -2); fx(6, ts - .02, "barrido_b", -3); fx(6, ts + .02, "sello", -4); fx(6, D[6], "whoosh", -1)

# ================================================================ S7 · dron: el edificio y su letrero (respiro de música; «Avanzamos» entra al final)
esq = "".join(f'<polyline class="ln s7-q" pathLength="100" points="{p}" stroke="{AMARILLO}" stroke-width="10"/>' for p in ("-168,-52 -168,-96 -124,-96", "124,-96 168,-96 168,-52", "168,52 168,96 124,96", "-124,96 -168,96 -168,52"))
escena(7, """
    #s7-loc { left: 138px; top: 214px; }
    #s7-loc .b { font-size: 80px; } #s7-loc .a { font-size: 46px; margin-top: 4px; }""", f"""
        <svg class="cap" viewBox="0 0 1080 1920" {OV}><line id="s7-li" stroke="#fff" stroke-width="7" stroke-linecap="round"/><g id="s7-g" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))">{esq}</g></svg>
        <div class="loc" id="s7-loc" {OV}><img src="assets/img/logo-high-academy_transparente.png" alt=""><div><span class="b" id="s7-ha">{letras("High Academy")}</span><span class="a" id="s7-ac">academia preuniversitaria</span></div></div>""", "", f"""
      const LE = {json.dumps(TR["p07_DRON6"]["letrero"])};
      LLEGA_CAM(tl, "#s7-w", {{ x: 420, scale: 1.6, filter: "blur(20px)" }}, 0.55);
      tl.fromTo("#s7-cam", {{ scale: 1.0, transformOrigin: "700px 700px" }}, {{ scale: 1.12, duration: {T(D[7] - .22)}, ease: "sine.inOut", immediateRender: false }}, 0);
      DIBUJA(tl, "#s7-g .s7-q", 0.3, 0.45, 0.05);
      LOC(tl, "#s7-loc", 0.5);
      tl.fromTo("#s7-ha .c", {{ opacity: 0, y: 46, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "expo.out", stagger: 0.025, immediateRender: false }}, 0.62);
      tl.fromTo("#s7-ac", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out", immediateRender: false }}, 1.0);
      tl.fromTo("#s7-loc img", {{ rotation: -120, scale: 0.4 }}, {{ rotation: 0, scale: 1, duration: 0.75, ease: "expo.out", immediateRender: false }}, 0.55);
      const $ = (i) => document.getElementById(i);
      VIVO(tl, {D[7]}, (s) => {{ const [x, y] = EN(LE, s), k = SUAVE(s, 0.42, 0.3), z = 1 + 0.35 * (1 - SUAVE(s, 0.28, 0.5)), L = $("s7-li");
        $("s7-g").setAttribute("transform", `translate(${{x}} ${{y}}) scale(${{z}})`); $("s7-g").setAttribute("opacity", s < 0.3 ? 0 : 1);
        L.setAttribute("x1", x); L.setAttribute("y1", y - 100); L.setAttribute("x2", x); L.setAttribute("y2", y - 100 - (y - 100 - 392) * k); L.setAttribute("opacity", k > 0 ? 1 : 0); }});
      // picado hacia la puerta
      SALE(tl, "#s7-w", {T(D[7] - 0.22)}, {{ scale: 2.2, y: -260, filter: "blur(18px)", duration: 0.22 }});""")
fx(7, 0.3, "ui", -3); fx(7, 0.5, "pop", -1); fx(7, 0.62, "barrido_a", -6); fx(7, 1.0, "marimba_1", -5); fx(7, 1.25, "destello", -7); fx(7, D[7], "whoosh", -1)

# ================================================================ S8 · «Avanzamos hasta esta entrada y subimos hasta el…»
I_PUERTA = (f'<svg class="ico2" id="s8-pu" viewBox="0 0 130 130" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))"><path class="ln d" pathLength="100" d="M52 116 L52 14 L112 14 L112 116" stroke="#fff" stroke-width="10"/>'
            f'<path class="ln d" pathLength="100" d="M36 116 L124 116" stroke="#fff" stroke-width="10"/><g id="s8-fle"><path class="ln d" pathLength="100" d="M6 66 L78 66" stroke="{AMARILLO}" stroke-width="11"/><polyline class="ln d" pathLength="100" points="56,44 80,66 56,88" stroke="{AMARILLO}" stroke-width="11"/></g></svg>')
I_ESC = (f'<svg class="ico2" id="s8-es" viewBox="0 0 130 130" style="filter:drop-shadow(0 4px 10px rgba(0,0,0,.45))"><polyline class="ln d" pathLength="100" points="8,118 8,94 36,94 36,70 64,70 64,46 92,46 92,22 122,22" stroke="#fff" stroke-width="10"/>'
         f'<g id="s8-fl2"><path class="ln d" pathLength="100" d="M12 58 L52 18" stroke="{AMARILLO}" stroke-width="10"/><polyline class="ln d" pathLength="100" points="26,16 54,16 54,44" stroke="{AMARILLO}" stroke-width="10"/></g></svg>')
escena(8, "", "", f"""{fila("s8-a", [("avanzamos", 0), ("hasta", 0), ("<br>", None), ("esta", 0), ("entrada", 1)], I_PUERTA)}
    {fila("s8-b", [("y", 0), ("subimos", 1), ("<br>", None), ("hasta", 0), ("el…", 0)], I_ESC)}""", f"""
      FLASH0(tl, "#s8-fl", 0.4); LLEGA_CAM(tl, "#s8-w", {{ scale: 1.45, filter: "blur(16px)" }});
      tl.fromTo("#s8-cam", {{ scale: 1.0, transformOrigin: "560px 800px" }}, {{ scale: 1.06, duration: {D[8]}, ease: "none", immediateRender: false }}, 0);
      {fila_js("#s8-a", [0, w(8, "hasta"), w(8, "esta"), w(8, "entrada")], T(w(8, "y") - .02))}
      DIBUJA(tl, "#s8-pu .d", {T(w(8, "esta") - .1)}, 0.4, 0.06);
      tl.fromTo("#s8-fle", {{ x: 0 }}, {{ x: 12, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }}, {T(w(8, "entrada") + .2)});
      {fila_js("#s8-b", [w(8, "y"), w(8, "subimos"), w(8, "hasta", 1), T(D[8] - .14)], T(D[8] + .02))}
      DIBUJA(tl, "#s8-es .d", {T(w(8, "subimos") - .1)}, 0.45, 0.07);
      tl.fromTo("#s8-fl2", {{ x: 0, y: 0 }}, {{ x: 9, y: -9, duration: 0.2, ease: "sine.inOut", yoyo: true, repeat: 1, immediateRender: false }}, {T(w(8, "subimos") + .4)});
      // subimos: la cámara sube con ellas
      SALE(tl, "#s8-w", {T(D[8] - 0.2)}, {{ y: 420, scale: 1.55, filter: "blur(18px)" }});""")
fx(8, w(8, "entrada"), "popmsg", -4); fx(8, w(8, "subimos"), "subida", -7); fx(8, D[8], "cine", -2)

# ================================================================ S9 · dron: «…cuarto piso.» La cámara sube por la fachada y la cifra sube 1 → 4
B.TONOS[AZUL] = ("#5b93dc", "#123f78"); tc = w(9, "cuarto"); ATERRIZA = 0.6
escena(9, """
    #s9-n { position: absolute; left: 220px; top: 60px; width: 640px; height: 640px; z-index: 18; }
    #s9-disco { position: absolute; inset: 0; border-radius: 50%; background: #fff; box-shadow: 0 30px 80px rgba(0,0,0,.42); }
    #s9-est { position: absolute; left: 8px; top: 8px; width: 624px; height: 624px; }
    #s9-est img { position: absolute; inset: 0; width: 624px; height: 624px; opacity: 0; }
    #s9-tam { position: absolute; left: 160px; top: 160px; width: 320px; height: 320px; border-radius: 50%; overflow: hidden;
      -webkit-mask-image: linear-gradient(180deg, transparent 3%, #000 16%, #000 84%, transparent 97%); mask-image: linear-gradient(180deg, transparent 3%, #000 16%, #000 84%, transparent 97%); }
    #s9-tam span { position: absolute; left: 0; top: 0; width: 320px; height: 320px; display: flex; align-items: center; justify-content: center; font-weight: 900; font-size: 292px; line-height: 1;
      letter-spacing: -0.05em; opacity: 0; }
    #s9-onda { position: absolute; inset: 0; border-radius: 50%; border: 10px solid #F9D150; opacity: 0; }""", "",
    f"""<div id="s9-n" {OV}><div id="s9-onda" {OV}></div><div id="s9-disco"></div>
      <div id="s9-est">{"".join(f'<img id="s9-b{k}" src="assets/img/brazos/b{k}.png" alt="" {OV}>' for k in range(1, 9))}</div>
      <div id="s9-tam" {OV}>{"".join(f'<span id="s9-d{k}" style="color:{c}" {OV}>{k + 1}</span>' for k, c in enumerate((AZUL, VERDE, MORADO, ROJO)))}</div></div>
    {fila("s9-a", [("cuarto", 1), ("piso", 1)])}
    <div class="circ" id="s9-t1" style="background:{AZUL}" data-layout-ignore></div>""", f"""
      tl.set("#s9-t1", {{ clipPath: "circle(0% at 20% 85%)" }}, 0);
      tl.fromTo("#s9-w", {{ filter: "blur(18px)" }}, {{ filter: "blur(0px)", duration: 0.4, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s9-cam", {{ scale: 1.55, y: -500, transformOrigin: "540px 960px" }}, {{ scale: 1.04, y: 0, duration: 1.3, ease: "power2.out", immediateRender: false }}, 0);
      tl.fromTo("#s9-cam", {{ scale: 1.04 }}, {{ scale: 1.08, duration: {T(D[9] - 1.3)}, ease: "none", immediateRender: false }}, 1.3);
// la cifra rueda como un tambor (1 → 4) dentro de la estrella del logo: gira rápido, frena y se asienta con un rebote mínimo
      tl.fromTo("#s9-n", {{ scale: 0.4, y: 60, filter: "blur(10px)" }}, {{ scale: 1, y: 0, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s9-n", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.07, ease: "none", immediateRender: false }}, 0);
      [1, 2, 3, 4, 5, 6, 7, 8].forEach((k) => tl.fromTo("#s9-b" + k, {{ opacity: 0, scale: 0.42, rotation: -55 }},
        {{ opacity: 1, scale: 1, rotation: 0, duration: 0.55, ease: "back.out(1.5)", transformOrigin: "50% 50%", immediateRender: false }}, 0.03 + 0.135 * Math.floor((k - 1) / 2) + (k % 2 ? 0 : 0.045)));
      VIVO(tl, {D[9]}, (s) => {{
        const F = (x) => {{ const u = Math.min(1, Math.max(0, (x - 0.04) / {ATERRIZA - .04:.3f})), e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, v = Math.max(0, x - {ATERRIZA});
          return 3 * e + (x > {ATERRIZA} ? 0.075 * Math.sin(v * 17) * Math.exp(-v * 9) : 0); }};
        const p = F(s), vel = Math.abs(F(s + 0.016) - F(s - 0.016)) / 0.032;
        for (let k = 0; k < 4; k++) {{ const a = (k - p) * 62, el = document.getElementById("s9-d" + k), c = Math.cos(a * Math.PI / 180);
          el.style.opacity = Math.abs(a) > 88 ? 0 : Math.max(0, c); el.style.transform = `perspective(900px) translateY(${{Math.sin(a * Math.PI / 180) * 250}}px) rotateX(${{-a}}deg) scale(${{0.8 + 0.2 * Math.max(0, c)}})`;
          el.style.filter = `blur(${{Math.min(7, vel * 0.9)}}px)`; }}
        document.getElementById("s9-est").style.transform = `rotate(${{-14 * (1 - SUAVE(s, 0, 0.9)) + 7 * Math.max(0, s - 0.6)}}deg)`; }});
      // al llegar al 4: la cifra respira, una onda amarilla sale de la estrella y todo queda flotando despacio
      tl.fromTo("#s9-tam", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.16, duration: 0.12, ease: "power2.out" }}, {{ scale: 1, duration: 0.5, ease: "elastic.out(1, 0.55)" }}], immediateRender: false }}, {ATERRIZA});
      tl.fromTo("#s9-onda", {{ opacity: 0.95, scale: 0.96 }}, {{ opacity: 0, scale: 1.38, duration: 0.7, ease: "power2.out", immediateRender: false }}, {ATERRIZA});
      {fila_js("#s9-a", [tc, w(9, "piso")], T(D[9] + .05))}
      tl.set("#s9-a .txt", {{ fontSize: 104 }}, 0);
      TAPA(tl, "#s9-t1", {T(D[9] - 0.28)}, 20, 85);""")
fx(9, 0.05, "pisos", -1); fx(9, ATERRIZA, "golpe", -6); fx(9, ATERRIZA + .02, "destello", -8); fx(9, D[9] - .02, "cine", -1)

# ================================================================ S10 · «Y llegamos a High Academy.»
tl_, th = w(10, "llegamos"), w(10, "high")
c_html, c_js = confeti("s10-k", 560, 560, n=20, dist=(320, 640), z=9)
escena(10, f"#root {{ background: {AZUL}; }} #s10-tit {{ {vol(ROJO, '#7d0b11', 7)} }}", c_html, f"""{tit("s10-tit", "¡LLEGAMOS!", 190, 146, ROJO, z=18)}
    {fila("s10-a", [("a", 0), ("High", 1), ("Academy", 1)])}
    {rayas("s10-ry", False)}""", f"""
      ABRE(tl, "#s10-am", 0, 50, 42); ABRE(tl, "#s10-w", 0.07, 50, 42);
      tl.fromTo("#s10-cam", {{ scale: 1.14, transformOrigin: "560px 700px" }}, {{ scale: 1.02, duration: 0.8, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo("#s10-cam", {{ scale: 1.02 }}, {{ scale: 1.08, duration: {T(D[10] - .8)}, ease: "sine.inOut", immediateRender: false }}, 0.8);
      SLAM(tl, "#s10-tit", {T(tl_ - .02)}, {T(D[10] - .1)});
      {fila_js("#s10-a", [w(10, "a"), th, w(10, "academy")], T(D[10] - .1))}
      {confeti_js(c_js, th)}
      // franjas de los 8 colores del logo
      tl.to("#s10-ry b", {{ scaleX: 1.02, duration: 0.22, ease: "power2.in", stagger: 0.012 }}, {T(D[10] - .31)});""")
p10 = C / "s10.html"; p10.write_text(p10.read_text().replace('<div class="wh" id="s10-w">', f'<div class="circ" id="s10-am" style="background:{AMARILLO};z-index:0" data-layout-ignore></div>\n    <div class="wh" id="s10-w" style="z-index:1">'))
fx(10, tl_, "punch", -2); fx(10, tl_ + .02, "sello", -3); fx(10, th, "arpegio", -2); fx(10, th + .05, "magia", -8); fx(10, D[10] - .02, "barrido_b", 0)

# ================================================================ S11 · «Si quieres ingresar a la universidad, somos tu mejor opción. Matrículate ahora.»
Y = {k: w(11, k) for k in ("si", "quieres", "ingresar", "a", "la", "universidad", "somos", "tu", "mejor", "opción", "matrículate", "ahora")}
F11 = D[11]
escena(11, f"""
    #s11-mo {{ position: absolute; left: 0; top: 128px; width: 1080px; text-align: center; z-index: 2; }}
    #s11-mo .t {{ display: block; font-weight: 900; font-size: 184px; line-height: .92; letter-spacing: -0.05em; white-space: nowrap; {vol(AMARILLO, "#3b0a47")} }}
    #s11-mo .c {{ opacity: 0; }}
    #s11-bt {{ position: absolute; left: 110px; top: 1268px; width: 860px; height: 214px; border-radius: 40px; background: {AMARILLO}; z-index: 22; opacity: 0; display: flex; flex-direction: column; align-items: center; justify-content: center;
      box-shadow: inset 0 4px 0 rgba(255,255,255,.55), inset 0 -8px 14px rgba(0,0,0,.1), 0 26px 60px rgba(0,0,0,.4); font-weight: 900; color: #111; letter-spacing: -0.035em; line-height: 1; }}
    #s11-bt .m {{ font-size: 112px; }} #s11-bt .n {{ font-size: 72px; font-weight: 800; color: {ROJO}; opacity: 0; height: 0; }}
    #s11-cu {{ position: absolute; left: 806px; top: 1398px; width: 120px; height: 140px; z-index: 24; opacity: 0; filter: drop-shadow(0 10px 14px rgba(0,0,0,.4)); overflow: visible; }}""", "",
    f"""{fila("s11-a", [("si", 0), ("quieres", 0), ("ingresar", 0), ("<br>", None), ("a", 0), ("la", 0), ("universidad", 1)])}
    {fila("s11-b", [("somos", 0), ("tu", 0)])}
    <div id="s11-bt" {OV}><span class="m">{letras("matricúlate")}</span><span class="n" id="s11-ah">ahora</span></div>
    <svg id="s11-cu" viewBox="0 0 120 140" {OV}><path d="M20 10 L20 106 L46 82 L64 124 L84 115 L66 74 L102 74 Z" fill="#fff" stroke="#111" stroke-width="8" stroke-linejoin="round"/></svg>
    {rayas("s11-ry", True)}
    <svg class="iris" id="s11-iris" viewBox="0 0 1080 1920" {OV}><g id="s11-ia"><polygon points="{estrella8(540, 960, 150, 92)}" fill="{AMARILLO}"/></g><g id="s11-ib"><polygon points="{estrella8(540, 960, 150, 92)}" fill="#fff"/></g></svg>""", f"""
      tl.fromTo("#s11-ry b", {{ scaleX: 1.02, transformOrigin: "100% 50%" }}, {{ scaleX: 0, transformOrigin: "100% 50%", duration: 0.34, ease: "power3.out", stagger: 0.014, immediateRender: false }}, 0);
      tl.fromTo(["#s11-cam", "#s11-cam2"], {{ scale: 1.1, transformOrigin: "520px 760px" }}, {{ scale: 1.0, duration: 0.7, ease: "expo.out", immediateRender: false }}, 0);
      tl.fromTo(["#s11-cam", "#s11-cam2"], {{ scale: 1.0 }}, {{ scale: 1.05, duration: {T(F11 - .7)}, ease: "sine.inOut", immediateRender: false }}, 0.7);
      {fila_js("#s11-a", [Y["si"], Y["quieres"], Y["ingresar"], Y["a"], Y["la"], Y["universidad"]], T(Y["somos"] - .04))}
      {fila_js("#s11-b", [Y["somos"], Y["tu"]], T(Y["matrículate"] - .02))}
      tl.set("#s11-b .txt", {{ fontSize: 96 }}, 0);
      // MEJOR OPCIÓN detrás de las cabezas
      SUBE(tl, "#s11-m1", {T(Y["mejor"] - .02)}); SUBE(tl, "#s11-m2", {T(Y["opción"] - .02)});
      // botón: se estampa al decir «matricúlate»; «ahora» entra y el cursor lo pulsa
      tl.fromTo("#s11-bt", {{ opacity: 0, scale: 1.5, rotation: -7, filter: "blur(14px)" }}, {{ opacity: 1, scale: 1, rotation: -2.5, filter: "blur(0px)", duration: 0.45, ease: "expo.out", immediateRender: false }}, {T(Y["matrículate"] - .02)});
      tl.fromTo("#s11-ah", {{ opacity: 0, scale: 1.5, height: 0 }}, {{ opacity: 1, scale: 1, height: 74, duration: 0.3, ease: "expo.out", immediateRender: false }}, {T(Y["ahora"] - .02)});
      tl.fromTo("#s11-cu", {{ opacity: 0, x: 160, y: 200 }}, {{ opacity: 1, x: 0, y: 0, duration: 0.5, ease: "power3.out", immediateRender: false }}, {T(Y["ahora"] - .45)});
      tl.to("#s11-cu", {{ scale: 0.82, duration: 0.07, ease: "power2.in", yoyo: true, repeat: 1, transformOrigin: "20px 10px" }}, {T(Y["ahora"] + .06)});
      tl.to("#s11-bt", {{ scale: 0.95, duration: 0.07, ease: "power2.in", yoyo: true, repeat: 1 }}, {T(Y["ahora"] + .1)});
      // estrella de 8 puntas hacia el cierre
      tl.set(["#s11-ia", "#s11-ib"], {{ scale: 0, svgOrigin: "540 960" }}, 0);
      tl.fromTo("#s11-ia", {{ scale: 0, rotation: 0, svgOrigin: "540 960" }}, {{ scale: 14, rotation: 60, svgOrigin: "540 960", duration: 0.3, ease: "power2.in", immediateRender: false }}, {T(F11 - .32)});
      tl.fromTo("#s11-ib", {{ scale: 0, rotation: 0, svgOrigin: "540 960" }}, {{ scale: 14, rotation: 75, svgOrigin: "540 960", duration: 0.25, ease: "power2.in", immediateRender: false }}, {T(F11 - .25)});""",
    detras=f"""<div id="s11-mo" {OV}><span class="t" id="s11-m1">{letras("MEJOR")}</span><span class="t" id="s11-m2">{letras("OPCIÓN")}</span></div>""", sil=True)
fx(11, 0.0, "whoosh", -4); fx(11, Y["universidad"], "marimba_1", -5); fx(11, Y["mejor"], "barrido_a", -4); fx(11, Y["opción"], "marimba_2", -4)
fx(11, Y["matrículate"], "sello", -4); fx(11, Y["matrículate"], "punch", -5); fx(11, Y["ahora"] + .1, "clic", 1); fx(11, F11 - .02, "cine", 0)

# ================================================================ S12 · cierre del cliente (8 s, el aprobado en los vídeos 2 y 3, sin cambios)
V3 = (R.parents[2] / "video-003_high-academy/03_escenas/reel/compositions/s7.html").read_text()
(C / "s12.html").write_text(V3.replace("s7-", "s12-").replace('"s7"', '"s12"'))
fx(0, FIN, "caida", -2); fx(0, FIN + .05, "arpegio", -4); fx(0, FIN + .9, "aire", -5); fx(0, FIN + 1.45, "punch", -3); fx(0, FIN + 1.6, "destello", -8); fx(0, FIN + 4.6, "destello", -9)

# ================================================================ index
esc = "\n".join(f'      <div id="s{i}" data-composition-id="s{i}" data-composition-src="compositions/s{i}.html" data-start="{SEG[i][1]}" data-duration="{SEG[i][2]}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>' for i in SEG)
(R / "index.html").write_text(f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>High Academy — Cómo llegar (vídeo 4, {VER})</title>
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
      <div id="s12" data-composition-id="s12" data-composition-src="compositions/s12.html" data-start="{FIN}" data-duration="{CIERRE}" data-track-index="1" data-width="1080" data-height="1920" style="z-index:1"></div>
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
print("ok", TOTAL, len(SFX), "efectos")
