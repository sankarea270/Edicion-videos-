"""High Academy · vídeo 5 «Trayectoria comprobada», v006: la v005 más seria, en blanco y negro y con «aura».
Pedido: «el enfoque está bien de elementos y efectos, solo llevarlo a que sea más serio, no aburrido, con efectos en blanco y negro… darle más aura; por ejemplo
quitar el efecto de colores del segundo 0:31»; cierre nuevo (zorro, «Ciclo exclusivo de física») y música nueva, una versión por canción.
- Mismo montaje, mismos textos y misma sincronía que la v005. Paleta: negro, blanco y el amarillo de la marca. Los colores del logo solo aparecen en el logo.
- Cuando habla: color sobrio. En los golpes de voz (mejor, ojo, método, trayectoria, especialista, High Academy, la mano): blanco y negro, la sala se apaga y de su
  contorno sale un vapor de luz (02_recursos/siluetas/aura_v006.py). En la mano ese vapor crece y se convierte en el papel blanco del cierre (sin cintas ni piezas de colores).
- Cierre: capas de la imagen nueva del cliente (02_recursos/cierre_capas_v006.py).
Datos: solo los de la voz y la imagen de cierre. Uso: python3 construir_v006.py [versión] (en 03_escenas/reel); otra versión = misma imagen con otra mezcla"""
import sys
import json
from base_ha import *
import base_ha as B
VER = sys.argv[1] if len(sys.argv) > 1 else "v006"; P = R.parent.parent      # otra música = otra versión con la misma imagen
EDL = json.loads((P / "edl_v006.json").read_text()); PAL = json.loads((P / "01_transcripcion/palabras_montaje.json").read_text())
ENL = {int(k): v / 30 for k, v in EDL["enlaces"].items()}   # segundos de enlace antes de cada plano (pre_NN.mp4)
# caras medidas a los dos lados de cada cambio (02_recursos/caras_enlace.py) y cámara del plano que entra: (dx, dy, exceso de escala, escala final, segundos en asentarse)
CARAS = json.loads((R / "caras_enlace.json").read_text()); ENT = {4: (0, 0, -.05, 1.05, 1.1), 6: (0, 0, -.04, 1.04, 1.0), 9: (-156, 120, .40, 1, 1.1, 101), 14: (-218, 26, .80, 1, 1.1), 16: (0, 0, .05, 1, 1.1), 17: (-343, -250, .64, 1, .8)}
SEG = {s["seg"]: (s["clip"], s["inicio"], s["duracion"]) for s in EDL["segmentos"]}; D = {n: SEG[n][2] for n in SEG}
FIN, CIERRE = EDL["fin_voz"], 7.8; TOTAL = round(FIN + CIERRE, 3); SFX = []; NC = len(SEG) + 1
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
        .pre {{ position: absolute; inset: 0; z-index: 40; opacity: 0; overflow: hidden; }}
    .co {{ stroke-dasharray: 100 100; stroke-dashoffset: 100; }}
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
      const SUAVE = (s, a, d) => { const u = Math.min(1, Math.max(0, (s - a) / d)); return 1 - Math.pow(1 - u, 3); };
      // cambio de plano: el siguiente ya corre y se descubre con un borde muy ancho; su cámara se asienta y sigue en la escena que viene. P = (dx, dy, exceso de escala, escala final, s)
      const LIM = (v) => Math.min(1, Math.max(0, v)), BLANDO = (v) => { v = LIM(v); return v * v * (3 - 2 * v); }, JERK = (v) => { v = LIM(v); return v * v * v * (v * (6 * v - 15) + 10); };
      const POSE = (t, P) => { const k = Math.pow(1 - LIM(t / P[4]), 3); return [P[0] * k, P[1] * k, P[3] + P[2] * k]; };
      const PASA = (tl, dur, n, t0, d, P) => { const e = document.getElementById("s" + n + "-pre"), v = document.getElementById("s" + n + "-prv"), F = 90;
        VIVO(tl, dur, (s) => { const p = LIM((s - t0) / d), a = -F + BLANDO(p) * (100 + F), m = p >= 1 ? "none" : `linear-gradient(${P[5] || 281}deg, #000 ${a.toFixed(2)}%, transparent ${(a + F).toFixed(2)}%)`, [x, y, z] = POSE(s - t0, P);
          e.style.opacity = p > 0 ? 1 : 0; e.style.webkitMaskImage = m; e.style.maskImage = m; v.style.transformOrigin = "540px 672px"; v.style.transform = `translate(${x.toFixed(3)}px, ${y.toFixed(3)}px) scale(${z.toFixed(5)})`; }); };
      const ENTRA = (tl, sel, d, P) => { const [x, y, z] = POSE(d, P); tl.fromTo(sel, { x: x, y: y, scale: z, transformOrigin: "540px 672px" }, { x: 0, y: 0, scale: P[3], transformOrigin: "540px 672px", duration: P[4] - d, ease: "power2.out", immediateRender: false }, 0); };
      // él no salta: su recorte va hasta donde estará su cara en el plano siguiente y la acompaña mientras cambia lo de detrás. I, O = cara (x, y, ancho) en el plano que entra y en el que sale;
      // M = cámara que ya lleva la escena (escala, origen x, origen y, desplazamiento x)
      const CARA = (t, P, I) => { const [x, y, z] = POSE(t, P); return [540 + (I[0] - 540) * z + x, 672 + (I[1] - 672) * z + y, I[2] * z]; };
      const SIGUE = (tl, dur, ids, t0, d, ant, P, I, O, M) => VIVO(tl, dur, (s) => { const m = JERK((s - t0 + ant) / (ant + 0.62 * d)), [x, y, w] = CARA(s - t0, P, I), cx = M[1] + (x - M[1] - M[3]) / M[0], cy = M[2] + (y - M[2]) / M[0], e = Math.max(M[4] ? 1 / M[0] : 0, Math.pow(w / M[0] / O[2], m)), X = O[0] + (cx - O[0]) * m, Y = O[1] + (cy - O[1]) * m;
        // M[4]: la toma llena el cuadro, así que nunca se deja ver su borde
        let tx = X - O[0] * e, ty = Y - O[1] * e; if (M[4]) { const tapa = (v, o, L) => Math.min(Math.max(v, (L - o) / M[0] + o - L * e), -o / M[0] + o); tx = tapa(tx, M[1], 1080); ty = tapa(ty, M[2], 1920); }
        ids.forEach((q) => { const el = document.getElementById(q); el.style.transformOrigin = "0 0"; el.style.transform = `translate(${tx.toFixed(3)}px, ${ty.toFixed(3)}px) scale(${e.toFixed(5)})`; }); });
      // título: las letras suben y se enfocan una tras otra, sin rebote
      const ASOMA = (tl, sel, t, y = 54, st = 0.028, d = 0.6) => tl.fromTo(sel + " .c", { opacity: 0, y: y, filter: "blur(14px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: d, ease: "power3.out", stagger: st, immediateRender: false }, t);
      const SEVA = (tl, sel, t, d = 0.28) => tl.to(sel, { y: -46, opacity: 0, filter: "blur(14px)", duration: d, ease: "sine.in" }, t);"""

# grados de imagen (mismas funciones en el mismo orden para poder pasar de uno a otro)
SOBRIO = "grayscale(0.62) contrast(1.13) brightness(0.91)"; BN = "grayscale(1) contrast(1.20) brightness(0.90)"
CANTO = "#141519"; PLATA = "#f4f5f7"
GRADO = {4: SOBRIO, 6: SOBRIO, 9: SOBRIO, 14: SOBRIO, 16: SOBRIO, 17: BN}      # con el que entra cada plano en su cambio
B.BASE += f"""
    .osc {{ position: absolute; inset: 0; z-index: 2; opacity: 0; background: radial-gradient(62% 44% at 50% 35%, rgba(70,73,80,.80), rgba(20,21,25,.93) 60%, rgba(6,6,8,.97)); }}
    .vi {{ position: absolute; inset: 0; z-index: 14; opacity: 0; box-shadow: inset 0 0 260px 40px rgba(0,0,0,.78); pointer-events: none; }}
    .aura video {{ mix-blend-mode: normal; }}
    .velo {{ filter: grayscale(1); }}"""
B.JS += """
      // de un grado a otro, número a número en cada fotograma (el pase automático del texto del filtro oscurecía la imagen un instante)
      const GRADO = (tl, n, t, d, a, b, dur) => { const N = (q) => q.match(/[\\d.]+/g).map(Number), A = N(a), Z = N(b), E = ["mv1", "mv2"].map((q) => document.getElementById(`s${n}-${q}`)).filter(Boolean);
        VIVO(tl, dur, (s) => { const u = LIM((s - t) / d), k = 1 - (1 - u) * (1 - u), v = A.map((x, i) => (x + (Z[i] - x) * k).toFixed(4)); E.forEach((e) => { e.style.filter = `grayscale(${v[0]}) contrast(${v[1]}) brightness(${v[2]})`; }); }); };
      const APAGA = (tl, n, t, d = 0.3) => tl.fromTo(`#s${n}-os`, { opacity: 0 }, { opacity: 1, duration: d, ease: "sine.inOut", immediateRender: false }, t);"""
OSC = lambda n: f'<div class="osc" id="s{n}-os" {OV}></div>'
def AURA(n, clip, t0, extra=""):
    """Vapor de luz pegado al contorno: misma cámara y mismo recorrido que su recorte (cam3 = cam2, mv3 = mv2)."""
    return f'<div class="cam aura" id="s{n}-cam3" style="z-index:3;{extra}" {OV}><div class="cam" id="s{n}-mv3">{vid(f"s{n}-au", f"assets/video/aura_{clip}.webm", t0, T(D[n] - t0), "data-layout-allow-occlusion")}</div></div>'
GRADO0 = {1: BN, 2: BN, 7: BN, 8: BN, 10: BN, 13: BN, 17: BN}      # escenas que empiezan ya en blanco y negro
CAMA = lambda n: f'["#s{n}-cam", "#s{n}-cam2", "#s{n}-cam3"]'

V = lambda n: vid(f"s{n}-v", f"assets/video/{SEG[n][0]}.mp4", 0, D[n])
COMPLETA = {"p06_T3": "p06n_T3", "p13_T4": "p13n_T4", "p16_T6": "p16n_T6"}      # recortes de cuerpo entero (02_recursos/siluetas/silueta_completa.py)
SIL = lambda n: vid(f"s{n}-sil", f"assets/video/{COMPLETA.get(SEG[n][0], SEG[n][0])}_silueta.webm", 0, D[n], "data-layout-allow-occlusion")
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
def escena(n, css, js, detras="", fuera="", sil=True, velo=True, dentro="", pasa=None, sigue=None):
    """detras = entre el fondo y el profesor; fuera = por delante; dentro = pegado a la imagen."""
    s2 = f'\n      <div class="cam" id="s{n}-cam2" style="z-index:5" data-layout-allow-occlusion><div class="cam" id="s{n}-mv2">{SIL(n)}</div></div>' if sil else ""
    css = f"\n    #s{n}-mv1, #s{n}-mv2 {{{{ filter: {GRADO0.get(n, SOBRIO)}; }}}}".replace("{{", "{").replace("}}", "}") + css + (f"\n    #s{n}-prv {{ filter: {GRADO[pasa]}; }}" if pasa else "")
    ve = f'<div class="velo" id="s{n}-ve" {OV}></div>' if velo else ""
    if pasa:      # el plano siguiente entra al final de este
        d = ENL[pasa]; js += f'\n      PASA(tl, {D[n]}, {n}, {T(D[n] - d)}, {T(d)}, {json.dumps(ENT[pasa])});'
        if sigue: js += f'\n      SIGUE(tl, {D[n]}, {json.dumps(sigue[2])}, {T(D[n] - d)}, {T(d)}, {sigue[0]}, {json.dumps(ENT[pasa])}, {CARAS[str(pasa)]["entra"][:3]}, {CARAS[str(pasa)]["sale"][:3]}, {json.dumps(sigue[1])});'
        fuera += f'<div class="pre" id="s{n}-pre" {OV}><div class="cam" id="s{n}-prv">{vid(f"s{n}-prx", f"assets/video/pre_{pasa:02d}.mp4", T(D[n] - d), T(d), "data-layout-allow-occlusion")}</div></div>'
    comp(f"s{n}", D[n], css, f"""
    <div class="wh" id="s{n}-w">
      <div class="cam" id="s{n}-cam"><div class="cam" id="s{n}-mv1">{V(n)}</div>{dentro}</div>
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
tiras = [("a", "p02d_C0642", -300, -1), ("b", "p02b_T1", -300, 1), ("c", "p02c_C0641", -470, -1)]
ZO = {"a": 1.08, "b": 1.22, "c": 1.08}
TA, TP = .30, 1.0; UV = TA / TP      # la cámara empieza a alejarse TA s antes del corte y tarda TP s: un solo movimiento
# posición de la toma T1 (origen 0,0): de la franja (1,22×) al plano de cuerpo entero (0,78×)
MOV = "const MOV = (u) => { const e = 1.22 - 0.44 * u; return [e, 540 * (1 - e) + 26 * (1 - u), 229.04 + 193.36 * u]; };"
comp("s2", D[2], f"""
    #root {{ background: {AMARILLO}; }}
    .tira {{ position: absolute; left: 0; width: 1080px; height: 634px; overflow: hidden; }}
    .tira video {{ position: absolute; left: 0; width: 1080px; height: 1920px; object-fit: cover; filter: grayscale(1) contrast(1.1) brightness(.9); }}
    #s2-ib {{ -webkit-box-reflect: above -2px; }}
    #s2-w {{ position: absolute; inset: 0; }} #s2-ve {{ filter: grayscale(1); }}""", f"""
    <div id="s2-w">""" + "".join(f'<div class="tira" id="s2-t{k}" style="top:{i * 643}px" {OV}><div id="s2-i{k}" style="position:absolute;left:0;top:{y}px;width:1080px;height:1920px">{vid(f"s2-v{k}", f"assets/video/{c}.mp4", 0, D[2])}</div></div>' for i, (k, c, y, s) in enumerate(tiras)) + f"""</div>
    <div class="velo" id="s2-ve" {OV}></div>
    {fila("s2-a", [("por", 0), ("mis", 0), ("aulas", 1)])}{fila("s2-b", [("que", 0), ("ahora", 0)])}""", "".join(f"""
      gsap.set("#s2-t{k}", {{ x: {s * 620} }});
      tl.fromTo("#s2-t{k}", {{ x: {s * 620}, filter: "blur(14px)" }}, {{ x: 0, filter: "blur(0px)", duration: 0.42, ease: "expo.out", immediateRender: false }}, {i * .03:.2f});
""" + ("" if k == "b" else f"""
      tl.fromTo("#s2-i{k}", {{ x: {s * -26}, scale: {ZO[k]}, transformOrigin: "50% 27%" }}, {{ x: {s * 26}, scale: {ZO[k]}, duration: {D[2]}, ease: "none", immediateRender: false }}, 0);
      tl.to("#s2-t{k}", {{ y: {-643 if k == "a" else 643}, duration: {TA}, ease: "power2.inOut" }}, {T(D[2] - TA)});""") for i, (k, c, y, s) in enumerate(tiras)) + f"""
      {fila_js("#s2-a", [w(2, "por"), w(2, "mis"), w(2, "aulas")], T(w(2, "que") - .03))}
      {fila_js("#s2-b", [w(2, "que"), w(2, "ahora")], T(D[2]))}
      // la franja del centro (él diciéndolo) se abre a pantalla completa y recupera el color; la escena siguiente sigue el mismo movimiento
      {MOV}
      const tb = document.getElementById("s2-tb"), ib = document.getElementById("s2-ib"), vb = document.getElementById("s2-vb"); ib.style.top = "0px"; ib.style.transformOrigin = "0 0";
      VIVO(tl, {D[2]}, (s) => {{ const q = LIM((s - {T(D[2] - TA)}) / {TA}), o = q < 0.5 ? 4 * q * q * q : 1 - Math.pow(2 - 2 * q, 3) / 2, y0 = 643 * (1 - o), u = BLANDO((s - {T(D[2] - TA)}) / {TP}), [e, x, y] = MOV(u), g = 1 - BLANDO((s - {T(D[2] - TA - .02)}) / {TA + .02});
        tb.style.top = y0 + "px"; tb.style.height = (634 + 1286 * o) + "px"; ib.style.transform = `translate(${{x - 52 * (1 - s / {D[2]}) * (1 - u)}}px, ${{y - y0}}px) scale(${{e}})`; vb.style.filter = `grayscale(${{0.62 + 0.38 * g}}) contrast(${{1.13 + 0.07 * g}}) brightness(${{0.91 - 0.01 * g}})`; }});""")
fx(2, .05, "pop", -8); fx(2, .1, "poplig", -8); fx(2, D[2], "paso", -2)

# ================================================================ S3 · «ya son médicos e ingenieros» (él con borde blanco; detrás, los dos ambientes reales y un paneo de uno a otro)
t1, te, t2 = w(3, "médicos"), w(3, "e"), w(3, "ingenieros"); B2, DP = T(te - .13), .62; G2 = T(D[3] - B2); VELO_FIN["s3"] = 0; PAN = 1142
# birretes: (mundo x final, y final, tamaño, giro final x/y/z, vueltas, retraso); suben de golpe, el aire los frena y bajan flotando
BIR = [[t1 - .22, 0, [(150, 104, .92, -.55, .5, -.42, 1.4, 0), (905, 92, .86, -.5, -.6, .38, -1.2, .05), (560, 58, .52, -.7, .3, .2, 1.8, .09), (345, 40, .38, -.4, .8, -.5, -2.0, .13)]],
       [t2 - .02, 1, [(140, 96, .90, -.5, -.5, -.36, -1.3, 0), (930, 104, .92, -.55, .6, .42, 1.3, .04), (690, 60, .52, -.7, -.3, -.2, -1.7, .08), (330, 66, .46, -.45, .7, .5, 1.9, .12)]]]
CAPS = """
      // birrete en tres dimensiones: tabla, copa y borla; cada cara recibe la luz según su giro
      const CARAS = (() => { const P = [], a = 100, h = 5, N = 16, q = (x, z, y) => [x, y, z];
        P.push([[q(-a, -a, -h), q(a, -a, -h), q(a, a, -h), q(-a, a, -h)], 0]); P.push([[q(-a, -a, h), q(-a, a, h), q(a, a, h), q(a, -a, h)], 1]);
        [[-a, -a, a, -a], [a, -a, a, a], [a, a, -a, a], [-a, a, -a, -a]].forEach((l) => P.push([[q(l[0], l[1], -h), q(l[0], l[1], h), q(l[2], l[3], h), q(l[2], l[3], -h)], 2]));
        for (let i = 0; i < N; i++) { const b = i / N * 2 * Math.PI, c = (i + 1) / N * 2 * Math.PI, r = 60, s = 64; P.push([[[r * Math.cos(b), h, r * Math.sin(b)], [r * Math.cos(c), h, r * Math.sin(c)], [s * Math.cos(c), 58, s * Math.sin(c)], [s * Math.cos(b), 58, s * Math.sin(b)]], 1]); }
        return P; })();
      const BIRRETE = (g, x, y, e, rx, ry, rz, bor, al) => { const [cx, sx, cy, sy, cz, sz] = [Math.cos(rx), Math.sin(rx), Math.cos(ry), Math.sin(ry), Math.cos(rz), Math.sin(rz)];
        const R = (p) => { let [a, b, c] = p; [a, c] = [a * cy + c * sy, -a * sy + c * cy]; [b, c] = [b * cx - c * sx, b * sx + c * cx]; return [a * cz - b * sz, a * sz + b * cz, c]; }, V = (p) => { const f = 900 / (900 + p[2]) * e; return [x + p[0] * f, y + p[1] * f]; };
        const L = CARAS.map(([c, t]) => { const q = c.map(R), u = q[1].map((v, i) => v - q[0][i]), w = q[2].map((v, i) => v - q[0][i]), n = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], m = Math.hypot(...n) || 1; return [q, t, Math.abs((n[0] * -0.35 + n[1] * -0.8 + n[2] * -0.5) / m), q.reduce((s, v) => s + v[2], 0) / q.length]; }).sort((a, b) => b[3] - a[3]);
        g.globalAlpha = al; g.shadowColor = "rgba(0,0,0,.35)"; g.shadowBlur = 26 * e; g.shadowOffsetY = 16 * e;
        L.forEach(([q, t, l], i) => { const c = [[60, 61, 67], [42, 43, 48], [112, 114, 123]][t], k = 0.62 + 0.75 * l; g.fillStyle = g.strokeStyle = `rgb(${c.map((v) => Math.round(Math.min(255, v * k))).join(",")})`; g.lineWidth = 1; g.beginPath(); q.forEach((p, j) => { const z = V(p); j ? g.lineTo(z[0], z[1]) : g.moveTo(z[0], z[1]); }); g.closePath(); g.fill(); g.shadowColor = "transparent"; g.stroke(); });
        // borla: del botón a la esquina y de ahí cuelga; va con retraso respecto al giro
        const o = V(R([0, -8, 0])), b = V(R([96, -7, 20])), h = 74 * e, f = [b[0] + bor * 46 * e, b[1] + h]; g.strokeStyle = "#f4c63f"; g.lineCap = "round"; g.lineWidth = 6 * e; g.beginPath(); g.moveTo(o[0], o[1]); g.lineTo(b[0], b[1]); g.quadraticCurveTo(b[0] + bor * 10 * e, b[1] + h * 0.6, f[0], f[1]); g.stroke();
        g.lineWidth = 17 * e; g.beginPath(); g.moveTo(f[0], f[1]); g.lineTo(f[0] + bor * 14 * e, f[1] + 30 * e); g.stroke(); g.fillStyle = "#f9d14e"; g.beginPath(); g.arc(o[0], o[1], 8 * e, 0, 7); g.fill(); g.globalAlpha = 1; };"""
escena(3, f"""
    #s3-cam, #s3-cam2 {{ transform-origin: 0 0; }} #s3-cam {{ -webkit-box-reflect: above -2px; }} #s3-cam2 {{ opacity: 0; filter: drop-shadow(0 26px 40px rgba(0,0,0,.42)); }}
    #s3-me, #s3-in {{ {vol("#fff", CANTO, 9)} }}
    #s3-es::after {{ content: ""; position: absolute; inset: 0; background: radial-gradient(75% 48% at 50% 36%, rgba(8,8,10,.10), rgba(8,8,10,.62) 70%, rgba(8,8,10,.84)); }}
    #s3-es {{ position: absolute; inset: 0; z-index: 2; opacity: 0; transform-origin: 540px 760px; }} #s3-mu {{ position: absolute; left: 0; top: 0; width: 2460px; height: 1920px; }}
    .amb {{ position: absolute; top: 0; height: 1920px; }} .amb video {{ position: absolute; inset: 0; width: 100%; height: 1920px; filter: grayscale(1) contrast(1.30) brightness(.80); }}
    #s3-ai {{ -webkit-mask-image: linear-gradient(90deg, transparent, #000 300px); mask-image: linear-gradient(90deg, transparent, #000 300px); }}
    .lz {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; pointer-events: none; }}
    #s3-ec {{ position: absolute; left: 0; top: 104px; width: 1080px; text-align: center; z-index: 4; }}""", f"""
      {MOV}{CAPS}
      const q3 = (i) => document.getElementById("s3-" + i), CA = q3("cam"), CB = q3("cam2"), ES = q3("es"), MU = q3("mu"), MB = q3("mb").firstElementChild, g3 = q3("cb").getContext("2d"), TM = q3("me"), TI = q3("in"), EC = q3("ec"), BI = {json.dumps(BIR)};
      VIVO(tl, {D[3]}, (s) => {{
        // él: termina de alejarse (viene de la escena anterior) y luego la cámara avanza muy despacio
        const u = BLANDO({UV:.5f} + s / {TP}), z = 0.055 * BLANDO((s - 0.2) / 2.1); let [e, x, y] = MOV(u); e += z; x -= 540 * z; y -= 1920 * z; const m = JERK((s - {T(D[3] - ENL[4] - .40)}) / {T(.40 + .62 * ENL[4])}), f = CARA(s - {T(D[3] - ENL[4])}, {json.dumps(ENT[4])}, {CARAS['4']['entra'][:3]}), O = {CARAS['4']['sale'][:3]}, en = Math.exp(Math.log(e) + (Math.log(f[2] / O[2]) - Math.log(e)) * m), fx = x + O[0] * e, fy = y + O[1] * e; x = fx + (f[0] - fx) * m - O[0] * en; y = fy + (f[1] - fy) * m - O[1] * en; e = en;
        CA.style.transform = CB.style.transform = `translate(${{x}}px, ${{y}}px) scale(${{e}})`;
        CB.style.opacity = LIM(s / 0.1); ES.style.opacity = BLANDO(s / 0.28); ES.style.transform = `scale(${{1.15 - 0.12 * u + 0.6 * z + 0.16 * m}})`;
        // paneo de un ambiente al otro, con el desenfoque propio de la velocidad
        const P = (t) => {PAN} * JERK((t - {B2}) / {DP}), p = P(s), v = P(s + 1 / 60) - P(s - 1 / 60); MU.style.transform = `translateX(${{-p}}px)`; MB.setAttribute("stdDeviation", (v * 0.2).toFixed(2) + " 0"); MU.style.filter = v > 1.5 ? "url(#s3-mb)" : "none";
        TM.style.transform = `translateX(${{-1.18 * p}}px)`; TI.style.transform = EC.style.transform = `translateX(${{1.18 * ({PAN} - p)}}px)`;
        g3.setTransform(1, 0, 0, 1, 0, 0); g3.clearRect(0, 0, 1080, 1920);
        BI.forEach(([t0, la, L]) => L.forEach(([xf, yf, e, ax, ay, az, vu, re], i) => {{ const t = s - t0 - re; if (t <= 0) return; const fr = Math.exp(-5.2 * t), gi = Math.exp(-2.6 * t), xs = 540 + (xf - 540) * 0.25, xx = xf + (xs - xf) * fr + 12 * Math.sin(2.2 * t + i * 1.7) * (1 - fr) - 1.3 * (p - la * {PAN}), yy = yf + (1060 - yf) * fr + 95 * t * t / (0.7 + t) - 60 * fr * Math.sin(Math.min(Math.PI, 5 * t));
          if (xx < -260 || xx > 1340) return; BIRRETE(g3, xx, yy, e, ax + vu * 2.6 * gi + 0.16 * Math.sin(2.6 * t + i), ay + vu * 1.5 * gi + 0.22 * Math.sin(1.9 * t + 2 * i), az + vu * 0.8 * gi + 0.10 * Math.sin(2.3 * t + i * 2), 0.8 * vu * gi + 0.35 * Math.sin(3.1 * t + i), LIM(t / 0.1)); }})); }});
      ASOMA(tl, "#s3-me", {T(t1 - .2)}, 54, 0.022, 0.5); ASOMA(tl, "#s3-in", {T(t2 - .1)}, 54, 0.02, 0.5);
      tl.fromTo("#s3-ech", {{ opacity: 0, y: 26, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.45, ease: "power3.out", immediateRender: false }}, {T(te + .02)});
      {fila_js("#s3-a", [w(3, "ya"), w(3, "son")], T(B2 + .1))}""",
    detras=f"""<svg width="0" height="0" style="position:absolute"><filter id="s3-mb" x="-5%" y="0" width="110%" height="100%"><feGaussianBlur stdDeviation="0 0"/></filter></svg>
      <div id="s3-es" {OV}><div id="s3-mu" {OV}><div class="amb" id="s3-am" style="left:-190px;width:1408px" {OV}>{vid("s3-v1", "assets/video/amb_medicos.mp4", 0, T(B2 + DP + .02), "data-layout-allow-occlusion")}</div><div class="amb" id="s3-ai" style="left:918px;width:1536px" {OV}>{vid("s3-v2", "assets/video/amb_ingenieros.mp4", B2, G2, "data-layout-allow-occlusion")}</div></div></div>
      <canvas class="lz" id="s3-cb" width="1080" height="1920" style="z-index:3" {OV}></canvas>
      {tl_("s3-me", "MÉDICOS", 182, 212, z=4)}<div id="s3-ec" {OV}><span class="chp" id="s3-ech">e</span></div>{tl_("s3-in", "INGENIEROS", 196, 168, z=4)}""",
    fuera=fila("s3-a", [("ya", 0), ("son…", 0)], top=1500), pasa=4)
fx(3, t1 - .2, "vuelo", -5); fx(3, t1, "impacto_corto", -6); fx(3, B2 + DP / 2, "paneo", -1); fx(3, t2, "vuelo", -6); fx(3, t2, "impacto_corto", -6); fx(3, D[3] - ENL[4] / 2, "paso", -4)

# ================================================================ S4 · «¿Y sabes cuál es la diferencia?»
Y = {k: w(4, k) for k in ("y", "sabes", "cuál", "es", "la", "diferencia")}
escena(4, f"""
    #s4-di {{ {vol("#fff", CANTO, 9)} }}""", f"""
      ENTRA(tl, {CAMS(4)}, {ENL[4]:.4f}, {json.dumps(ENT[4])});
      tl.fromTo({CAMS(4)}, {{ scale: 1.05, transformOrigin: "540px 672px" }}, {{ scale: 1.09, transformOrigin: "540px 672px", duration: {T(D[4] - .68)}, ease: "sine.inOut", immediateRender: false }}, 0.68);
      GIRA(tl, "#s4-di", {T(Y["diferencia"] - .06)});
      {fila_js("#s4-a", [Y[k] for k in ("y", "sabes", "cuál", "es", "la")], T(D[4] - .02))}""",
    detras=tl_("s4-di", "¿DIFERENCIA?", 236, 146),
    fuera=fila("s4-a", [("¿y", 0), ("sabes", 1), ("cuál", 0), ("es", 0), ("la…", 0)]))
fx(4, Y["sabes"], "poplig", -6); fx(4, Y["diferencia"], "aire", -5);

# ================================================================ S5 · «Que ellos vinieron a aprender del mejor» (la palabra se repite detrás)
Y = {k: w(5, k) for k in ("que", "ellos", "vinieron", "a", "aprender", "del", "mejor")}; tb = T(Y["mejor"] - .06); VELO_FIN["s5"] = tb + .1
filas = "".join(f'<div class="fmj" id="s5-f{k}" style="top:{y}px">{"MEJOR " * 6}</div>' for k, y in enumerate((-60, 400, 630, 860, 1090, 1320, 1550)))
escena(5, f"""
    #s5-bg {{ background: radial-gradient(80% 52% at 50% 38%, #43464e, #17181c 58%, #060608); z-index: 2; }}
    .fmj {{ position: absolute; left: -900px; width: 5200px; font-weight: 900; font-size: 236px; line-height: 1; letter-spacing: -0.04em; white-space: pre; color: transparent; -webkit-text-stroke: 4px rgba(255,255,255,.15); }}
    #s5-mj {{ {vol(AMARILLO, "#0c0c0e", 11)} opacity: 0; }} #s5-mj .c {{ opacity: 1; }}
    #s5-cam2, #s5-cam3 {{ opacity: 0; }}
    #s5-de {{ position: absolute; left: 0; top: 88px; width: 1080px; text-align: center; z-index: 4; }}""", f"""
      tl.fromTo({CAMS(5)}, {{ scale: 1.09, transformOrigin: "540px 672px" }}, {{ scale: 1.11, transformOrigin: "540px 672px", duration: {tb}, ease: "sine.inOut", immediateRender: false }}, 0);
      ABRE(tl, "#s5-bg", {tb}, 46, 45, 0.45); tl.set(["#s5-cam2", "#s5-cam3"], {{ opacity: 1 }}, {tb}); GRADO(tl, 5, {tb}, 0.10, "{SOBRIO}", "{BN}", {D[5]});
      tl.fromTo(["#s5-cam2", "#s5-cam3"], {{ scale: 1.11, transformOrigin: "540px 672px" }}, {{ scale: 1.14, transformOrigin: "540px 672px", duration: {T(D[5] - tb)}, ease: "sine.out", immediateRender: false }}, {tb});
      [0, 1, 2, 3, 4, 5, 6].forEach((k) => tl.fromTo("#s5-f" + k, {{ x: k % 2 ? -420 : 0 }}, {{ x: k % 2 ? 60 : -480, duration: {T(D[5] - tb)}, ease: "power1.out", immediateRender: false }}, {tb}));
      tl.fromTo("#s5-del", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.35, ease: "power3.out", immediateRender: false }}, {T(Y["del"])});
      ESTAMPA(tl, "#s5-mj", {T(Y["mejor"] - .03)}, 1.25);
      {fila_js("#s5-a", [Y[k] for k in ("que", "ellos", "vinieron", "a", "aprender")], T(Y["del"] - .03))}""",
    detras=f"""<div class="bg" id="s5-bg" {OV}>{filas}</div>{AURA(5, "p05_T2", tb)}<div id="s5-de" {OV}><span class="chp" id="s5-del">del</span></div>{tl_("s5-mj", "MEJOR", 180, 262)}""",
    fuera=fila("s5-a", [("que", 0), ("ellos", 0), ("vinieron", 0), ("<br>", None), ("a", 0), ("aprender", 1)]), pasa=6, sigue=(.22, (1.14, 540, 672, 0), ["s5-mv2", "s5-mv3"]))
fx(5, Y["aprender"], "poplig", -8); fx(5, tb, "cine", -4); fx(5, Y["mejor"], "impacto", 0); fx(5, Y["mejor"], "aura", -4); fx(5, D[5] - ENL[6] / 2, "paso", -4)

# ================================================================ S6 · «Y ojo,»
to = w(6, "ojo")
escena(6, f"""
    #s6-oj {{ {vol("#fff", CANTO, 9)} opacity: 0; }} #s6-oj .c {{ opacity: 1; }}""", f"""
      ENTRA(tl, {CAMS(6)}, {ENL[6]:.4f}, {json.dumps(ENT[6])});
      ESTAMPA(tl, "#s6-oj", {T(to - .16)}, 1.22); GRADO(tl, 6, {T(to - .16)}, 0.14, "{SOBRIO}", "{BN}", {D[6]}); APAGA(tl, 6, {T(to - .16)}, 0.22);
      {fila_js("#s6-a", [w(6, "y"), to], T(D[6] + .1))}""",
    detras=OSC(6) + tl_("s6-oj", "¡OJO!", 128, 290), fuera=fila("s6-a", [("y", 0), ("ojo,", 1)]))
fx(6, to - .1, "impacto_corto", -1); 

# ================================================================ S7 · «mi método no es moda, es» (la misma toma sigue: levanta el índice y lo dice)
Y = {k: w(7, k) for k in ("mi", "método", "no", "moda")}; tx, tz = T(Y["moda"] + .13), T(D[7] - .40)
escena(7, f"""
    #s7-os {{ opacity: 1; }} #s7-oj {{ {vol("#fff", CANTO, 9)} }} #s7-oj .c {{ opacity: 1; }}
    #s7-me {{ {vol(AMARILLO, "#0c0c0e")} }} #s7-mo {{ {vol("#8a8f9a", "#33363d")} }}
    #s7-ta {{ position: absolute; left: 130px; top: 215px; width: 820px; height: 200px; z-index: 4; overflow: visible; filter: drop-shadow(0 10px 14px rgba(0,0,0,.25)); clip-path: inset(-40px 100% -40px 0); }}""", f"""
      tl.fromTo({CAMS(7)}, {{ scale: 1.04, transformOrigin: "540px 672px" }}, {{ scale: 1.07, transformOrigin: "540px 672px", duration: {D[7]}, ease: "sine.in", immediateRender: false }}, 0);
      SEVA(tl, "#s7-oj", 0.06, 0.3);
      ASOMA(tl, "#s7-me", {T(Y["método"] - .08)}, 60, 0.03);
      SEVA(tl, "#s7-me", {T(Y["no"] + .04)}, 0.26);
      // «no es moda»: un solo trazo de pincel la tacha y la palabra se deshace como polvo, de izquierda a derecha
      ASOMA(tl, "#s7-mo", {T(Y["moda"] - .08)}, 40, 0.02, 0.4);
      tl.fromTo("#s7-ta", {{ clipPath: "inset(-40px 100% -40px 0px)" }}, {{ clipPath: "inset(-40px 0% -40px 0px)", duration: 0.24, ease: "power2.inOut", immediateRender: false }}, {tx});
      gsap.utils.toArray("#s7-mo .c").forEach((e, k) => tl.to(e, {{ x: 70 + 26 * k, y: -34 + 9 * ((k * 7) % 5), rotation: 5 - 3 * (k % 3), scale: 1.06, opacity: 0, filter: "blur(20px)", duration: 0.34, ease: "sine.in" }}, {tz} + k * 0.022));
      tl.to("#s7-ta", {{ x: 90, opacity: 0, filter: "blur(16px)", duration: 0.36, ease: "sine.in" }}, {tz});
      {fila_js("#s7-a", [Y["mi"], Y["método"]], T(Y["no"] - .03))}
      {fila_js("#s7-b", [Y["no"], w(7, "es")], T(D[7] - .1))}""",
    detras=f"""{OSC(7)}{tl_("s7-oj", "¡OJO!", 128, 290)}{tl_("s7-me", "MÉTODO", 200, 220)}{tl_("s7-mo", "MODA", 190, 250)}
      <svg id="s7-ta" viewBox="0 0 820 200" {OV}><path d="M6 128 C120 112 300 88 470 74 C610 62 720 52 806 40 C818 40 820 50 808 56 C730 74 620 90 480 106 C310 126 150 142 26 156 C4 158 -6 134 6 128 Z" fill="#fff"/></svg>""",
    fuera=fila("s7-a", [("mi", 0), ("método", 1)]) + fila("s7-b", [("no", 0), ("es…", 0)]))
fx(7, Y["método"], "impacto_corto", -5); fx(7, tx + .02, "trazo", -4); fx(7, tz + .04, "polvo", -5)

# ================================================================ S8 · «trayectoria comprobada» (gráfico en gradas que crece detrás de él)
# Pedido: «mejorar el gráfico como el de la imagen, pero animado, dinámico, creciendo en gradas, acomodado a nuestro caso con los colores y atrás de la persona».
# Ocho gradas = las ocho puntas de colores del logo; encima, la curva dorada con hitos y flecha. Sin años ni porcentajes: el cliente no ha dado datos.
tt, tc = w(8, "trayectoria"), w(8, "comprobada"); L0, L1 = .06, T(tc - .02)
GX, GA, GH, BASE8 = 24, 112, 18, 1650                                  # izquierda, ancho y hueco de las gradas; línea de suelo
GT = [925, 853, 786, 725, 668, 612, 556, 498]                       # altura de cada grada
CTRL = [(-60, 948), (GX + GA / 2, 880)] + [(GX + GA / 2 + k * (GA + GH), GT[k] - 46) for k in range(1, 7)] + [(1006, 428)]
def curva(P, m=36):
    """Curva suave que pasa por los puntos (Catmull-Rom) y su longitud acumulada."""
    P = [P[0]] + P + [(2 * P[-1][0] - P[-2][0], 2 * P[-1][1] - P[-2][1])]; o = []
    for a, b, c_, d in zip(P, P[1:], P[2:], P[3:]):
        for h in range(m): u = h / m; o.append([.5 * (2 * b[q] + (c_[q] - a[q]) * u + (2 * a[q] - 5 * b[q] + 4 * c_[q] - d[q]) * u ** 2 + (3 * b[q] - a[q] - 3 * c_[q] + d[q]) * u ** 3) for q in (0, 1)])
    return o + [list(P[-2])]
CU = curva(CTRL); _l = [0]
for a, b in zip(CU, CU[1:]): _l.append(_l[-1] + math.dist(a, b))
_q = [l / _l[-1] for l in _l]; EN_X = lambda x: _q[min(range(len(CU)), key=lambda k: abs(CU[k][0] - x))]     # fracción de la curva a la altura de x
CUANDO = lambda q: L0 + (L1 - L0) * (1 - (1 - q) ** (1 / 1.25))        # instante en que la punta de la curva pasa por esa fracción
G_T = [T(max(.02, CUANDO(EN_X(GX + GA / 2 + k * (GA + GH))) - .11)) for k in range(8)]                       # cada grada sube justo antes de que pase la curva
NODOS = [(k, T(CUANDO(EN_X(GX + GA / 2 + k * (GA + GH))))) for k in (1, 3, 5, 6)]
RAYOS = ["#5b5f69", "#6b7079", "#7d828c", "#9095a0", "#a4a9b3", "#b9bec7", "#d0d4db", "#eceef2"]              # de grafito a plata: la luz crece con la trayectoria
escena(8, f"""
    #s8-os {{ opacity: 1; }} #s8-w {{ background: #101114; }}
    #s8-tr {{ {vol("#fff", "#0c0c0e")} }}
    {" ".join(f"#s8-tr .c:nth-child({k + 1}) {{{{ color: rgb({255 + (249 - 255) * u:.0f},{255 + (196 - 255) * u:.0f},{255 + (72 - 255) * u:.0f}); }}}}".replace("{{", "{").replace("}}", "}") for k in range(11) for u in [max(0, (k - 2) / 8)])}
    .lz {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; pointer-events: none; }}
    #s8-cam2 {{ filter: drop-shadow(0 0 34px rgba(6,6,8,0)); }}
    #s8-co {{ position: absolute; left: 130px; top: 1190px; width: 820px; height: 170px; border-radius: 85px; z-index: 22; opacity: 0; display: flex; align-items: center; justify-content: center; gap: 26px;
      background: linear-gradient(170deg, #ffe486, {AMARILLO} 55%, #e2b22a); box-shadow: inset 0 4px 0 rgba(255,255,255,.4), 0 26px 60px rgba(0,0,0,.36); font-weight: 900; font-size: 94px; letter-spacing: -0.035em; color: #131316; }}
    #s8-co svg {{ width: 104px; height: 104px; overflow: visible; flex: none; }}""", f"""
      tl.fromTo({CAMA(8)}, {{ scale: 1.07, transformOrigin: "540px 672px" }}, {{ scale: 1.1, transformOrigin: "540px 672px", duration: {D[8]}, ease: "sine.out", immediateRender: false }}, 0);
      // la sala ya viene apagada desde «¡OJO!»: brilla el gráfico
      tl.fromTo("#s8-cam2", {{ filter: "drop-shadow(0px 0px 34px rgba(6,6,8,0))" }}, {{ filter: "drop-shadow(0px 0px 34px rgba(6,6,8,0.75))", duration: 0.42, ease: "sine.inOut", immediateRender: false }}, 0);
      const g = document.getElementById("s8-cb").getContext("2d"), lim = (v) => Math.min(1, Math.max(0, v)), sale = (v, n) => 1 - Math.pow(1 - lim(v), n), TAU = Math.PI * 2;
      const CU = {json.dumps([[round(x, 1), round(y, 1)] for x, y in CU])}, QS = {json.dumps([round(q, 4) for q in _q])}, GT = {GT}, G_T = {G_T}, NODOS = {json.dumps(NODOS)}, RAYOS = {json.dumps(RAYOS)}, BASE = {BASE8};
      const eje = (q) => {{ q = lim(q); let a = 0, b = QS.length - 1; while (b - a > 1) {{ const m = (a + b) >> 1; QS[m] <= q ? a = m : b = m; }} const u = (q - QS[a]) / (QS[b] - QS[a]); return [CU[a][0] + (CU[b][0] - CU[a][0]) * u, CU[a][1] + (CU[b][1] - CU[a][1]) * u]; }};
      const traza = (q0, q1, gro, dy = 0, m = 160) => {{ if (q1 - q0 < 0.004) return; const A = [], B = []; for (let i = 0; i <= m; i++) {{ const q = q0 + (q1 - q0) * i / m, p = eje(q), a = eje(q - 0.004), b = eje(q + 0.004), dx = b[0] - a[0], dy2 = b[1] - a[1], d = Math.hypot(dx, dy2) || 1, e = gro(q) / 2; A.push([p[0] - dy2 / d * e, p[1] + dx / d * e + dy]); B.push([p[0] + dy2 / d * e, p[1] - dx / d * e + dy]); }}
        g.beginPath(); A.forEach((z, i) => i ? g.lineTo(z[0], z[1]) : g.moveTo(z[0], z[1])); for (let i = m; i >= 0; i--) g.lineTo(B[i][0], B[i][1]); g.closePath(); g.fill(); }};
      const halo = (x, y, r, al, col = "255,206,96") => {{ if (al <= 0) return; const d = g.createRadialGradient(x, y, 0, x, y, r); d.addColorStop(0, `rgba(255,250,232,${{al}})`); d.addColorStop(0.2, `rgba(${{col}},${{0.7 * al}})`); d.addColorStop(1, `rgba(${{col}},0)`); g.fillStyle = d; g.fillRect(x - r, y - r, 2 * r, 2 * r); }};
      const rgba = (h, a) => `rgba(${{parseInt(h.slice(1, 3), 16)}},${{parseInt(h.slice(3, 5), 16)}},${{parseInt(h.slice(5, 7), 16)}},${{a}})`;
      // iconos de línea fina dentro del aro dorado: átomo (física) y birrete (ingreso)
      const icono = {{ 1: (x, y) => {{ for (let k = 0; k < 3; k++) {{ g.beginPath(); g.ellipse(x, y, 31, 12, k * Math.PI / 3 + 0.5, 0, TAU); g.stroke(); }} g.beginPath(); g.arc(x, y, 5, 0, TAU); g.fill(); }},
        5: (x, y) => {{ g.beginPath(); [[0, -20], [35, -4], [0, 12], [-35, -4]].forEach((p, i) => i ? g.lineTo(x + p[0], y + p[1]) : g.moveTo(x + p[0], y + p[1])); g.closePath(); g.stroke(); g.beginPath(); g.moveTo(x - 20, y + 4); g.lineTo(x - 20, y + 19); g.quadraticCurveTo(x, y + 31, x + 20, y + 19); g.lineTo(x + 20, y + 4); g.moveTo(x + 35, y - 4); g.lineTo(x + 35, y + 16); g.stroke(); }} }};
      VIVO(tl, {D[8]}, (s) => {{ const qh = 1 - Math.pow(1 - lim((s - {L0}) / {T(L1 - L0)}), 1.25), fin = lim((s - {T(tc)}) / 0.9), vivo = Math.max(0, s - {T(tc)});
        g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "source-over"; g.shadowBlur = 0; g.clearRect(0, 0, 1080, 1920); g.lineCap = "round"; g.lineJoin = "round";
        // cuadrícula muy tenue y línea de suelo
        g.lineWidth = 2; g.setLineDash([10, 14]); [500, 790, 1080, 1370].forEach((y, k) => {{ g.strokeStyle = `rgba(255,255,255,${{0.16 * lim(s / 0.3 - k * 0.12)}})`; g.beginPath(); g.moveTo(0, y); g.lineTo(1080, y); g.stroke(); }}); g.setLineDash([]);
        const cima = [];
        for (let k = 0; k < 8; k++) {{ const v = lim((s - G_T[k]) / 0.52), e = v <= 0 ? 0 : 1 + 0.07 * Math.sin(Math.PI * Math.min(1, v * 1.15)) * (1 - v) * 3 - Math.pow(1 - v, 4), x = {GX} + k * {GA + GH}, h = (BASE - GT[k]) * e * (1 + 0.012 * Math.sin(vivo * 3.2 - k * 0.55) * lim(vivo * 2)), y = BASE - h, col = RAYOS[k];
          cima.push(y); if (h < 2) continue; const luz = 0.75 * Math.exp(-Math.pow((s - G_T[k] - 0.16) / 0.12, 2)) + 0.55 * Math.exp(-Math.pow((fin * 9.5 - 1 - k) / 1.1, 2)) * (fin > 0 && fin < 1 ? 1 : 0);
          // cristal de color: más denso arriba, transparente abajo
          let d = g.createLinearGradient(0, y, 0, BASE); d.addColorStop(0, rgba(col, 0.95)); d.addColorStop(0.5, rgba(col, 0.55)); d.addColorStop(1, rgba(col, 0.20)); g.fillStyle = d; g.shadowColor = rgba(col, 0.55); g.shadowBlur = 26; g.beginPath(); g.roundRect(x, y, {GA}, h, [14, 14, 0, 0]); g.fill(); g.shadowBlur = 0;
          d = g.createLinearGradient(x, 0, x + {GA}, 0); d.addColorStop(0, `rgba(255,255,255,${{0.26 + 0.4 * luz}})`); d.addColorStop(0.35, `rgba(255,255,255,${{0.04 + 0.3 * luz}})`); d.addColorStop(1, "rgba(6,6,8,0.20)"); g.fillStyle = d; g.fill();
          g.strokeStyle = `rgba(255,255,255,${{0.75 + 0.25 * luz}})`; g.lineWidth = 4; g.beginPath(); g.moveTo(x + 13, y + 2); g.lineTo(x + {GA} - 13, y + 2); g.stroke();
          // reflejo en el suelo
          const hr = Math.min(h * 0.4, 230); d = g.createLinearGradient(0, BASE, 0, BASE + hr); d.addColorStop(0, rgba(col, 0.30)); d.addColorStop(1, rgba(col, 0)); g.fillStyle = d; g.fillRect(x, BASE + 4, {GA}, hr); }}
        const su = sale(s / 0.4, 3); let d = g.createLinearGradient(0, 0, 1080, 0); d.addColorStop(0, "rgba(255,206,96,0)"); d.addColorStop(0.5, "rgba(255,206,96,.75)"); d.addColorStop(1, "rgba(255,240,200,1)"); g.fillStyle = d; g.shadowColor = "rgba(255,190,70,1)"; g.shadowBlur = 22; g.fillRect(0, BASE, 1080 * su, 4); g.shadowBlur = 0;
        // curva dorada
        if (qh > 0.01) {{ const cuerpo = (q) => (6 + 8 * q) * (0.25 + 0.75 * lim(q / 0.1)), oro = g.createLinearGradient(0, 930, 1080, 420); oro.addColorStop(0, "#f0a024"); oro.addColorStop(0.6, "#ffcf5c"); oro.addColorStop(1, "#fff0bf");
          g.fillStyle = oro; g.shadowColor = "rgba(255,180,50,1)"; g.shadowBlur = 34; traza(0, qh, cuerpo); traza(0, qh, cuerpo); g.shadowBlur = 0; g.fillStyle = "rgba(255,253,240,.85)"; traza(0, qh, (q) => 0.36 * cuerpo(q), -1);
          if (fin > 0 && fin < 1) {{ const c1 = fin * 1.3, c0 = c1 - 0.22; g.fillStyle = "#fff"; g.shadowColor = "rgba(255,236,170,1)"; g.shadowBlur = 24; traza(Math.max(0, c0), Math.min(1, c1), (q) => 1.3 * cuerpo(q) * Math.sin(Math.PI * lim((q - c0) / (c1 - c0))), 0, 60); g.shadowBlur = 0; }}
          // punta de flecha
          const p = eje(qh), r = eje(qh - 0.03), an = Math.atan2(p[1] - r[1], p[0] - r[0]), k = (0.55 + 0.45 * qh) * (1 + 0.22 * Math.exp(-Math.pow((s - {L1} - 0.05) / 0.07, 2))); halo(p[0], p[1], 130 * k, 0.55 + 0.25 * qh); g.save(); g.translate(p[0], p[1]); g.rotate(an); g.scale(k, k); g.fillStyle = "#fff3cd"; g.shadowColor = "rgba(255,190,70,1)"; g.shadowBlur = 30; g.beginPath(); g.moveTo(46, 0); g.lineTo(-38, -40); g.quadraticCurveTo(-20, 0, -38, 40); g.closePath(); g.fill(); g.restore();
          // destello al llegar: una línea de luz horizontal, como un reflejo de lente
          const f = s < {L1} ? 0 : Math.exp(-(s - {L1}) * 3.4); if (f > 0.02) {{ halo(p[0], p[1], 320, 0.8 * f); const l = 620 * (0.5 + 0.5 * f); d = g.createLinearGradient(p[0] - l, 0, p[0] + l, 0); d.addColorStop(0, "rgba(255,226,150,0)"); d.addColorStop(0.5, `rgba(255,250,230,${{f}})`); d.addColorStop(1, "rgba(255,226,150,0)"); g.fillStyle = d; g.fillRect(p[0] - l, p[1] - 3, 2 * l, 6); }} }}
        // hitos sobre la curva; dos llevan icono en un aro fino
        NODOS.forEach(([k, t]) => {{ const v = lim((s - t) / 0.4); if (v <= 0) return; const x = {GX + GA / 2:.0f} + k * {GA + GH}, y = GT[k] - 46, o = sale(v, 3); halo(x, y, 60 + 60 * (1 - o), 0.8); g.fillStyle = "#f5a623"; g.beginPath(); g.arc(x, y, 19 * o, 0, TAU); g.fill(); g.fillStyle = "#fffaf0"; g.beginPath(); g.arc(x, y, 11 * o, 0, TAU); g.fill();
          if (icono[k]) {{ const w2 = sale((s - t - 0.08) / 0.45, 3), hi = k === 1 ? 186 : 122, yi = y - hi; if (w2 <= 0) return; g.strokeStyle = "rgba(255,244,214,.9)"; g.lineWidth = 3; g.beginPath(); g.moveTo(x, y - 22); g.lineTo(x, y - 22 - (hi - 68) * w2); g.stroke(); const w3 = sale((s - t - 0.2) / 0.45, 3); if (w3 <= 0) return; g.globalAlpha = w3; g.fillStyle = "rgba(10,10,12,.78)"; g.beginPath(); g.arc(x, yi, 46, 0, TAU); g.fill(); g.strokeStyle = "#ffc857"; g.lineWidth = 4; g.shadowColor = "rgba(255,190,70,.9)"; g.shadowBlur = 16; g.beginPath(); g.arc(x, yi, 46, -Math.PI / 2, -Math.PI / 2 + TAU * w3); g.stroke(); g.shadowBlur = 0; g.strokeStyle = g.fillStyle = "#fff"; g.lineWidth = 3.4; icono[k](x, yi); g.globalAlpha = 1; }} }}); }});
      tl.fromTo("#s8-tr .c", {{ opacity: 0, y: 46, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, filter: "blur(0px)", duration: 0.6, ease: "expo.out", stagger: 0.035, immediateRender: false }}, {T(tt)});
      tl.fromTo("#s8-co", {{ opacity: 0, y: 60, scale: 1.08, rotation: -3, filter: "blur(14px)" }}, {{ opacity: 1, y: 0, scale: 1, rotation: -3, filter: "blur(0px)", duration: 0.55, ease: "power3.out", immediateRender: false }}, {T(tc - .02)});
      DIBUJA(tl, "#s8-co path", {T(tc + .2)}, 0.35, 0);""",
    detras=f"""{OSC(8)}<canvas class="lz" id="s8-cb" width="1080" height="1920" style="z-index:3" {OV}></canvas>{AURA(8, "p08b_T3", .733, "opacity:.62")}{tl_("s8-tr", "TRAYECTORIA", 236, 142, z=4)}""",
    fuera=f"""<div id="s8-co" {OV}><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#131316"/><path pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100" d="M27 52 L44 69 L74 34" fill="none" stroke="{AMARILLO}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></svg><span>comprobada</span></div>""", velo=False, pasa=9, sigue=(.16, (1.1, 540, 672, 0, 1), ["s8-mv1", "s8-mv2", "s8-mv3"]))
fx(8, 0.02, "estela", -5); [fx(8, t, f"grada_{k + 1}", 0) for k, t in enumerate(G_T)]; fx(8, L1, "hito_3", -4); fx(8, tc - .03, "impacto_corto", -4); fx(8, tc - .06, "aura", -6); fx(8, D[8] - ENL[9] / 2 - .06, "paso", -1)

# ================================================================ S9 · «Si quieres aprender»
escena(9, "", f"""
      ENTRA(tl, "#s9-cam", {ENL[9]:.4f}, {json.dumps(ENT[9])});
      tl.fromTo("#s9-cam", {{ scale: 1.0, transformOrigin: "560px 640px" }}, {{ scale: 1.03, duration: {T(D[9] - .5)}, ease: "sine.in", immediateRender: false }}, 0.5);
      {fila_js("#s9-a", [w(9, "si"), w(9, "quieres"), w(9, "aprender")], T(D[9] + .1))}""",
    fuera=fila("s9-a", [("si", 0), ("quieres", 0), ("<br>", None), ("aprender", 1)]), sil=False)

# ================================================================ S10 · «física de verdad» (péndulo de Newton con las letras)
tf = w(10, "física"); LET = "FÍSICA"; AN = [118, 74, 128, 74, 142, 150]; G = 14; X0 = 540 - (sum(AN) + G * 5) / 2; XS = [X0 + sum(AN[:k]) + G * k + AN[k] / 2 for k in range(6)]
bolas = "".join(f'<div class="bo" id="s10-b{k}" style="left:{XS[k] - 100:.0f}px"><i></i><span>{c}</span></div>' for k, c in enumerate(LET))
escena(10, f"""
    .bo {{ position: absolute; top: -320px; width: 200px; height: 760px; transform-origin: 100px 0px; text-align: center; z-index: 3; }}
    .bo i {{ position: absolute; left: 96px; top: 0; width: 8px; height: 556px; background: #1a1a1a; border-radius: 4px; }}
    .bo span {{ position: absolute; left: 0; width: 200px; top: 500px; font-weight: 900; font-size: 214px; line-height: 1; {vol(AMARILLO, CANTO)} }}""", f"""
      tl.fromTo({CAMS(10)}, {{ scale: 1.06, transformOrigin: "420px 700px" }}, {{ scale: 1.0, duration: {D[10]}, ease: "power2.out", immediateRender: false }}, 0);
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
    #s11-pr {{ {vol("#7b7f88", "#2c2e34", 7)} }}""", f"""
      tl.fromTo({CAMS(11)}, {{ scale: 1.0, transformOrigin: "490px 640px" }}, {{ scale: 1.05, transformOrigin: "490px 640px", duration: {D[11]}, ease: "sine.in", immediateRender: false }}, 0);
      gsap.utils.toArray("#s11-pr .c").forEach((e, k) => {{ const r = [7, -9, 5, -6, 10, -4, 8, -10, 6, -7, 9, -5, 8][k], x = [-60, 40, -20, 70, -50, 30, -70, 50, -30, 60, -40, 20, -60][k];
        tl.fromTo(e, {{ opacity: 0, y: 70, rotation: r * 3, filter: "blur(8px)" }}, {{ opacity: 1, y: r * 1.6, rotation: r, filter: "blur(0px)", duration: 0.34, ease: "power3.out", immediateRender: false }}, {T(Y["principiantes"] - .04)} + k * 0.018);
        tl.to(e, {{ y: 1500 + r * 20, x: x, rotation: r * 14, duration: 0.5, ease: "power2.in" }}, {tg} + ((k * 5) % 13) * 0.012); }});
      {fila_js("#s11-a", [Y["no"], Y["vayas"], Y["con"]], T(D[11] - .06))}""",
    detras=tl_("s11-pr", "PRINCIPIANTES", 252, 128), fuera=fila("s11-a", [("no", 1), ("vayas", 0), ("con…", 0)]))
fx(11, Y["no"], "popduro", -7); fx(11, Y["principiantes"], "plop", -5); fx(11, tg + .02, "derrumbe", -4)

# ================================================================ S12 · «ven con el verdadero» (sigue la misma toma, que lo dice a cámara; la cámara se acerca hasta el golpe de «especialista»)
Y = {k: w(12, k) for k in ("ven", "con", "el", "verdadero")}
escena(12, "", f"""
      tl.fromTo("#s12-cam", {{ scale: 1.05, transformOrigin: "490px 640px" }}, {{ scale: 1.24, transformOrigin: "490px 640px", duration: {D[12]}, ease: "sine.inOut", immediateRender: false }}, 0);
      GRADO(tl, 12, {T(Y["verdadero"] - .25)}, {T(D[12] - Y["verdadero"] + .25)}, "{SOBRIO}", "{BN}", {D[12]});
      tl.fromTo("#s12-vi", {{ opacity: 0 }}, {{ opacity: 1, duration: {T(D[12] - Y["el"])}, ease: "sine.in", immediateRender: false }}, {Y["el"]});
      {fila_js("#s12-a", [Y["ven"], Y["con"], Y["el"], Y["verdadero"]], T(D[12] + .1))}""",
    fuera=f'<div class="vi" id="s12-vi" {OV}></div>' + fila("s12-a", [("ven", 0), ("con", 0), ("el", 0), ("<br>", None), ("verdadero", 1)]), sil=False)
fx(12, D[12], "cine", -3)

# ================================================================ S13 · «especialista.» (golpe grande de la música; se abre la estrella de la academia)
tq = w(13, "especialista")
escena(13, f"""
    #s13-os {{ opacity: 1; }} #s13-es {{ {vol(AMARILLO, "#0c0c0e", 9)} opacity: 0; }} #s13-es .c {{ opacity: 1; }}
    #s13-st {{ position: absolute; left: 60px; top: 190px; width: 820px; height: 820px; z-index: 2; }}
    #s13-st img {{ position: absolute; inset: 0; width: 820px; height: 820px; opacity: 0; filter: grayscale(1) brightness(1.5) contrast(.8); }} #s13-st {{ opacity: .30; }}""", f"""
      tl.fromTo({CAMA(13)}, {{ scale: 1.24, transformOrigin: "490px 640px" }}, {{ scale: 1.0, transformOrigin: "490px 640px", duration: 0.95, ease: "power3.out", immediateRender: false }}, 0);
      [1, 2, 3, 4, 5, 6, 7, 8].forEach((k) => tl.fromTo("#s13-b" + k, {{ opacity: 0, scale: 0.35, rotation: -60 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.7, ease: "power3.out", transformOrigin: "50% 50%", immediateRender: false }}, 0.02 + k * 0.03));
      tl.fromTo("#s13-st", {{ rotation: -10 }}, {{ rotation: 14, duration: {D[13]}, ease: "none", transformOrigin: "50% 50%", immediateRender: false }}, 0);
      ESTAMPA(tl, "#s13-es", {T(max(0, tq - .08))}, 1.25);""",
    detras=f"""{OSC(13)}<div id="s13-st" {OV}>{"".join(f'<img id="s13-b{k}" src="assets/img/brazos/b{k}.png" alt="" {OV}>' for k in range(1, 9))}</div>{AURA(13, "p13n_T4", 0)}{tl_("s13-es", "ESPECIALISTA", 96, 140, z=3)}""", velo=False, pasa=14)
fx(13, 0, "impacto", 2); fx(13, 0, "aura", -2); fx(13, D[13] - ENL[14] / 2, "paso", -4)

# ================================================================ S14 · «Recuerda que nuestras clases son los días domingo.» (tira de la semana)
Y = {k: w(14, k) for k in ("recuerda", "que", "nuestras", "clases", "son", "los", "días", "domingo")}; td = Y["domingo"]
dias = "".join(f'<b class="di" id="s14-d{k}" style="left:{85 + 132 * k}px">{c}</b>' for k, c in enumerate("LMMJVSD"))
escena(14, f"""
    #s14-se {{ position: absolute; left: 0; top: 206px; width: 1080px; height: 130px; z-index: 18; }}
    .di {{ position: absolute; top: 0; width: 118px; height: 118px; border-radius: 50%; background: #fff; color: #1a1a1a; font-weight: 800; font-size: 60px; line-height: 118px; text-align: center; opacity: 0; box-shadow: 0 16px 34px rgba(0,0,0,.24); }}
    #s14-an {{ position: absolute; left: 73px; top: -12px; width: 142px; height: 142px; border-radius: 50%; border: 12px solid {AMARILLO}; box-shadow: 0 0 0 4px rgba(20,21,25,.85), inset 0 0 0 4px rgba(20,21,25,.85); opacity: 0; z-index: 2; }}
    #s14-do {{ {vol(AMARILLO, CANTO, 9)} }}""", f"""
      ENTRA(tl, "#s14-cam", {ENL[14]:.4f}, {json.dumps(ENT[14])});
      tl.fromTo("#s14-cam", {{ scale: 1.0, transformOrigin: "570px 700px" }}, {{ scale: 1.07, duration: {T(D[14] - .61)}, ease: "sine.inOut", immediateRender: false }}, 0.61);
      tl.fromTo("#s14-se .di", {{ opacity: 0, y: -70, scale: 0.5, filter: "blur(8px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "power3.out", stagger: 0.05, immediateRender: false }}, {T(Y["nuestras"])});
      // el aro recorre la semana y se queda en el domingo
      tl.fromTo("#s14-an", {{ opacity: 0, scale: 1.5 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power3.out", immediateRender: false }}, {T(Y["son"] - .12)});
      tl.fromTo("#s14-an", {{ x: 0 }}, {{ x: 792, duration: {T(td - .34 - Y["son"])}, ease: "power2.inOut", immediateRender: false }}, {T(Y["son"])});
      tl.fromTo("#s14-d6", {{ backgroundColor: "#ffffff", color: "#1a1a1a" }}, {{ backgroundColor: "#141519", color: "{AMARILLO}", duration: 0.12, immediateRender: false }}, {T(td - .36)});
      tl.fromTo("#s14-d6", {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.25, duration: 0.1 }}, {{ scale: 1.1, duration: 0.14 }}], immediateRender: false }}, {T(td - .36)});
      tl.to("#s14-se", {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.16, ease: "power2.in" }}, {T(td - .12)});
      JUNTA(tl, "#s14-do", {T(td - .02)});
      {fila_js("#s14-a", [Y["recuerda"], Y["que"], Y["nuestras"], Y["clases"]], T(Y["son"] - .03))}
      {fila_js("#s14-b", [Y["son"], Y["los"], Y["días"]], T(D[14] - .02))}""",
    fuera=f"""<div id="s14-se" {OV}><div id="s14-an" {OV}></div>{dias}</div>{tl_("s14-do", "DOMINGO", 104, 196, z=18)}
    {fila("s14-a", [("recuerda", 1), ("que", 0), ("<br>", None), ("nuestras", 0), ("clases", 0)])}{fila("s14-b", [("son", 0), ("los", 0), ("días…", 0)])}""", sil=False)
fx(14, Y["nuestras"], "poplig", -6); fx(14, Y["nuestras"] + .12, "poplig", -8); fx(14, Y["nuestras"] + .24, "poplig", -9); fx(14, Y["son"] + .35, "aire", -8); fx(14, td, "impacto_corto", -4)

# ================================================================ S15 · «Empezamos este 3 de enero.» (calendario de hojas que pasan)
t3 = w(15, "3"); TB = 0.6; VELO_FIN["s15"] = TB; F1, F2 = T(t3 - .30), T(t3 - .12)
hoja = lambda k, n: f'<div class="ho" id="s15-h{k}" style="z-index:{10 - k}"><span>{n}</span><b>{["viernes", "sábado", "domingo"][k]}</b><em></em></div>'
escena(15, f"""
    #s15-bg {{ right: -620px; background: radial-gradient(58% 52% at 39% 34%, #5a5e68, #1d1e23 56%, #08080a); }}
    #s15-cam2 {{ opacity: 0; filter: drop-shadow(0 26px 40px rgba(0,0,0,.28)); }}
    #s15-ca {{ position: absolute; left: 520px; top: 170px; width: 500px; height: 610px; z-index: 4; opacity: 0; }}
    #s15-ca .cu2 {{ position: absolute; inset: 0; border-radius: 44px; background: #fff; box-shadow: 0 44px 80px rgba(0,0,0,.6); overflow: hidden; }}
    #s15-ca .cb {{ position: absolute; left: 0; top: 0; width: 500px; height: 146px; border-radius: 44px 44px 0 0; background: linear-gradient(170deg, #3a3c44, #17181c 60%, #0b0b0d); color: #fff; font-weight: 900; font-size: 92px; line-height: 146px; text-align: center; letter-spacing: -0.03em; z-index: 12; }}
    #s15-ca .an {{ position: absolute; top: -34px; width: 26px; height: 78px; border-radius: 13px; background: linear-gradient(90deg, #d8dbe1, #fff, #aeb3bd); box-shadow: 0 6px 10px rgba(0,0,0,.25); z-index: 14; }}
    .ho {{ position: absolute; left: 0; top: 146px; width: 500px; height: 372px; background: #fff; transform-origin: 50% 0; backface-visibility: hidden; border-radius: 0 0 30px 30px; }}
    .ho span {{ position: absolute; inset: 0; font-weight: 900; font-size: 400px; line-height: 372px; text-align: center; letter-spacing: -0.05em; color: #17181c; }} #s15-h2 {{ background: #fff; }}
    .ho em {{ position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,0), rgba(0,0,0,.42)); opacity: 0; border-radius: inherit; }}
    .ho {{ height: 464px; border-radius: 0 0 44px 44px; }} .ho b {{ position: absolute; left: 0; bottom: 34px; width: 500px; text-align: center; font-weight: 800; font-size: 62px; line-height: 1; color: #1a1a1a; letter-spacing: -0.02em; }}
    #s15-b {{ left: 590px; width: 450px; top: 1230px; }}
    #s15-do {{ {vol(AMARILLO, CANTO, 9)} }} #s15-do .c {{ opacity: 1; }}""", f"""
      tl.fromTo("#s15-cam", {{ scale: 1.07, transformOrigin: "570px 700px" }}, {{ scale: 1.08, duration: {TB}, ease: "sine.out", immediateRender: false }}, 0);
      tl.to("#s15-do", {{ y: -120, opacity: 0, filter: "blur(14px)", duration: 0.18, ease: "power2.in" }}, {T(TB - .16)});
      // golpe de la música: él se aparta y deja sitio al calendario
      ABRE(tl, "#s15-bg", {TB}, 42, 30, 0.45); tl.set("#s15-cam2", {{ opacity: 1 }}, {TB});
      tl.fromTo("#s15-cam2", {{ x: -6.4, y: 97.6, scale: 1.08, transformOrigin: "490px 1920px" }}, {{ x: -135, y: 0, scale: 0.93, duration: 0.7, ease: "power3.out", immediateRender: false }}, {TB});
      tl.fromTo("#s15-cam2", {{ scale: 0.93 }}, {{ scale: 0.96, duration: {T(D[15] - TB - .72)}, ease: "sine.inOut", immediateRender: false }}, {T(TB + .71)});
      tl.fromTo("#s15-ca", {{ opacity: 0, y: -260, x: 120, rotation: 16, scale: 0.7, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, x: 0, rotation: 3, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "expo.out", immediateRender: false }}, {T(TB - .02)});
      tl.fromTo("#s15-ca", {{ rotation: 3, y: 0 }}, {{ rotation: 1, y: -12, duration: {T(D[15] - ENL[16] - .27 - TB - .5)}, ease: "sine.inOut", immediateRender: false }}, {T(TB + .5)});
      tl.to("#s15-ca", {{ y: -120, x: 60, opacity: 0, filter: "blur(16px)", duration: 0.42, ease: "sine.in" }}, {T(D[15] - ENL[16] - .26)});
      // las hojas 1 y 2 pasan y queda el 3 al decirlo
      [["#s15-h0", {F1}], ["#s15-h1", {F2}]].forEach(([q, t]) => {{ tl.fromTo(q, {{ rotationX: 0, transformPerspective: 1100 }}, {{ rotationX: 100, transformPerspective: 1100, y: -10, duration: 0.24, ease: "power2.in", immediateRender: false }}, t);
        tl.fromTo(q + " em", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.24, ease: "power2.in", immediateRender: false }}, t); tl.set(q, {{ opacity: 0 }}, t + 0.24); }});
      tl.fromTo("#s15-h2 span", {{ scale: 0.9 }}, {{ keyframes: [{{ scale: 1.1, duration: 0.16, ease: "power2.out" }}, {{ scale: 1, duration: 0.45, ease: "power3.out" }}], immediateRender: false }}, {T(t3 + .08)});
      tl.fromTo("#s15-h2", {{ backgroundColor: "#ffffff" }}, {{ backgroundColor: "{AMARILLO}", duration: 0.16, ease: "power2.out", immediateRender: false }}, {T(t3 + .08)});
      GRADO(tl, 15, {TB}, 0.16, "{SOBRIO}", "{BN}", {D[15]});
      {fila_js("#s15-a", [w(15, "empezamos")], T(TB - .02))}
      {fila_js("#s15-b", [w(15, "este"), t3, w(15, "de"), w(15, "enero")], T(D[15] - ENL[16] - .12))}""",
    detras=f"""<div class="bg" id="s15-bg" {OV}></div>
      <div id="s15-ca" {OV}><div class="cu2"></div>{hoja(0, 1)}{hoja(1, 2)}{hoja(2, 3)}<div class="cb">ENERO</div><div class="an" style="left:120px"></div><div class="an" style="left:354px"></div></div>""",
    fuera=tl_("s15-do", "DOMINGO", 104, 196, z=18) + fila("s15-a", [("empezamos", 1)]) + fila("s15-b", [("este", 0), ("3", 1), ("<br>", None), ("de", 1), ("enero", 1)]), pasa=16, sigue=(.32, (.96, 490, 1920, -135), ["s15-mv2"]))
fx(15, 0.02, "poplig", -7); fx(15, TB, "cine", -4); fx(15, F1 + .1, "hoja", -2); fx(15, F2 + .1, "hoja", -2); fx(15, t3 + .08, "impacto_corto", -1); fx(15, D[15] - ENL[16] / 2, "paso", -4)

# ================================================================ S16 · «Únete a la academia más exclusiva del Cusco, High Academy.»
Y = {k: w(16, k) for k in ("únete", "a", "la", "academia", "más", "exclusiva", "del", "cusco", "high", "academy")}
PI = 1.2
escena(16, f"""
    #s16-un {{ {vol(AMARILLO, CANTO, 9)} }} #s16-ex {{ {vol("#fff", CANTO, 9)} }}
    #s16-ma {{ position: absolute; left: 0; top: 118px; width: 1080px; text-align: center; z-index: 4; }}
    #s16-lo {{ position: absolute; left: 412px; top: 60px; width: 560px; height: 555px; object-fit: contain; opacity: 0; z-index: 4; }}""", f"""
      ENTRA(tl, {CAMS(16)}, {ENL[16]:.4f}, {json.dumps(ENT[16])});
      tl.fromTo({CAMS(16)}, {{ scale: 1.0, transformOrigin: "590px 640px" }}, {{ scale: 1.03, duration: {T(PI - .65)}, ease: "sine.in", immediateRender: false }}, 0.64);
      tl.fromTo({CAMS(16)}, {{ scale: 1.03 }}, {{ scale: 1.1, duration: {T(Y["high"] - PI - .1)}, ease: "power1.out", immediateRender: false }}, {PI});
      tl.fromTo({CAMS(16)}, {{ scale: 1.1 }}, {{ scale: 1.0, duration: 0.9, ease: "power3.out", immediateRender: false }}, {T(Y["high"] - .05)});
      CAE(tl, "#s16-un", {T(max(0.02, Y["únete"] - .06))});
      tl.to("#s16-un", {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {T(Y["más"] - .16)});
      tl.fromTo("#s16-mac", {{ opacity: 0, scale: 0.4, rotation: -8 }}, {{ opacity: 1, scale: 1, rotation: -3, duration: 0.4, ease: "power3.out", immediateRender: false }}, {T(Y["más"])});
      GIRA(tl, "#s16-ex", {T(Y["exclusiva"] - .05)});
      tl.to(["#s16-ex", "#s16-ma"], {{ y: -60, opacity: 0, filter: "blur(12px)", duration: 0.2, ease: "power2.in" }}, {T(Y["high"] - .2)});
      tl.fromTo("#s16-lo", {{ opacity: 0, scale: 0.35, rotation: -80, filter: "blur(12px)" }}, {{ opacity: 1, scale: 1, rotation: 0, filter: "blur(0px)", duration: 0.65, ease: "expo.out", immediateRender: false }}, {T(Y["high"] - .04)});
      tl.fromTo("#s16-lo", {{ rotation: 0 }}, {{ rotation: 7, duration: {T(D[16] - Y["high"] - .62)}, ease: "sine.inOut", immediateRender: false }}, {T(Y["high"] + .62)});
      GRADO(tl, 16, {T(Y["high"] - .06)}, 0.16, "{SOBRIO}", "{BN}", {D[16]}); APAGA(tl, 16, {T(Y["high"] - .06)}, 0.30);
      {fila_js("#s16-a", [Y["a"], Y["la"], Y["academia"]], T(Y["más"] - .03))}
      {fila_js("#s16-b", [Y["del"], Y["cusco"]], T(Y["high"] - .03))}
      {fila_js("#s16-c", [Y["high"], Y["academy"]], T(D[16] + .1))}""",
    detras=f"""{OSC(16)}{tl_("s16-un", "¡ÚNETE!", 196, 220)}<div id="s16-ma" {OV}><span class="chp" id="s16-mac">más</span></div>{tl_("s16-ex", "EXCLUSIVA", 212, 176)}
      <img id="s16-lo" src="assets/img/logo-high-academy_disco-blanco.png" alt="High Academy" {OV}>""",
    fuera=fila("s16-a", [("a", 0), ("la", 0), ("academia", 1)]) + fila("s16-b", [("del", 0), ("Cusco,", 1)]) + fila("s16-c", [("High", 1), ("Academy", 1)]), pasa=17)
fx(16, Y["únete"], "popduro", -4); fx(16, Y["exclusiva"], "barrido_a", -8)
fx(16, Y["high"], "impacto", 0); fx(16, Y["high"], "arpegio", -7); fx(16, D[16] - ENL[17] / 2, "paso", -4)

# ================================================================ S17 · te señala: blanco y negro, la sala apagada y el aura; el vapor crece y se vuelve el papel blanco del cierre
XF, YF, F17, IM = 620, 875, D[17], .34      # punta del índice; IM = pulso de la música en que el dedo «llega»
escena(17, f"""
    #s17-un {{ {vol(AMARILLO, "#0c0c0e", 10)} opacity: 0; }} #s17-un .c {{ opacity: 1; }}
    #s17-ia {{ position: absolute; inset: -400px; opacity: 0; z-index: 40; background: radial-gradient(50% 50% at 50% 44%, #fff 40%, rgba(255,255,255,.0) 100%); }} #s17-bl {{ position: absolute; inset: 0; opacity: 0; z-index: 41; background: #fff; }}""", f"""
      ENTRA(tl, {CAMA(17)}, {ENL[17]:.4f}, {json.dumps(ENT[17])});
      const camz = {CAMA(17)};
      APAGA(tl, 17, 0, 0.24);
      tl.set(camz, {{ transformOrigin: "{XF}px {YF}px" }}, 0.4);
      tl.fromTo(camz, {{ scale: 1.0 }}, {{ scale: 1.16, duration: {T(F17 - .4)}, ease: "power2.in", immediateRender: false }}, 0.4);
      ESTAMPA(tl, "#s17-un", {T(IM - .20)}, 1.35);
      // el vapor crece desde él y llena el cuadro: es la luz la que trae el papel del cierre
      tl.fromTo("#s17-mv3", {{ scale: 1, transformOrigin: "540px 760px" }}, {{ scale: 1.5, transformOrigin: "540px 760px", duration: {T(F17 - .52)}, ease: "power2.in", immediateRender: false }}, 0.52);
      tl.fromTo("#s17-ia", {{ opacity: 0, scale: 0.35 }}, {{ opacity: 1, scale: 1.25, duration: 0.48, ease: "sine.in", immediateRender: false }}, {T(F17 - .50)});
      tl.fromTo("#s17-bl", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.32, ease: "sine.inOut", immediateRender: false }}, {T(F17 - .33)});
      tl.fromTo(camz, {{ filter: "blur(0px)" }}, {{ filter: "blur(10px)", duration: 0.38, ease: "sine.in", immediateRender: false }}, {T(F17 - .42)});""",
    detras=OSC(17) + AURA(17, "p17b_C0644", 0) + tl_("s17-un", "¡ÚNETE!", 196, 232, z=4),
    fuera=f'<div id="s17-ia" {OV}></div><div id="s17-bl" {OV}></div>', velo=False)
fx(17, IM - .02, "impacto", 2); fx(17, 0.04, "aura", 0); fx(17, F17 - .66, "aura_sube", 1)

# ================================================================ cierre: papel, logo, el zorro entra por la derecha y lo señala; después los textos del cliente, uno a uno
CC = json.loads((R / "cierre_capas_v006.json").read_text()); LOGO0, ZO0 = .20, .55      # acorde del logo; entrada del zorro
ENTR = {"placa": 1.40, "vacante": 1.72, "inicio": 1.98, "fono": 2.24}; ALT = "High Academy · Ciclo exclusivo de física · ¡Asegura tu vacante! · Inicio: 3 de enero · 963 846 115"
TOQ = [.62 + t for t in (1.02, 1.46, 4.3, 4.74)]      # instantes en que el dedo del zorro toca hacia el logo (cierre_capas_v006.py)
caja = lambda n: "left:{}px;top:{}px;width:{}px;height:{}px".format(*CC[n])
comp(f"s{NC}", CIERRE, f"""
    #root {{ background: #fff; }}
    #s{NC}-zoom {{ position: absolute; inset: 0; transform-origin: 540px 900px; }} #s{NC}-pa {{ position: absolute; inset: 0; width: 1080px; height: 1920px; opacity: 0; }}
    .cp {{ position: absolute; opacity: 0; }} #s{NC}-zo {{ position: absolute; opacity: 0; transform-origin: 100% 100%; }} #s{NC}-zo video {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    #s{NC}-logo {{ position: absolute; object-fit: contain; opacity: 0; z-index: 4; }}
    .bri {{ position: absolute; top: -400px; left: -760px; width: 460px; height: 2800px; z-index: 5; pointer-events: none; opacity: .5; background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.9), rgba(255,255,255,0)); transform: rotate(18deg); mix-blend-mode: soft-light; }}""", f"""
    <div id="s{NC}-zoom"><img id="s{NC}-pa" src="assets/img/cierre6_papel.jpg" alt="{ALT}" data-layout-allow-overflow>
      <div id="s{NC}-zo" style="{caja("zorro")}" {OV}>{vid(f"s{NC}-zv", "assets/video/zorro.webm", 0, CIERRE, "data-layout-allow-occlusion")}</div>
      {"".join(f'<img class="cp" id="s{NC}-{n}" src="assets/img/cierre6_{n}.png" alt="" style="{caja(n)}" {OV}>' for n in ENTR)}
      <img id="s{NC}-logo" src="assets/img/logo-high-academy_transparente.png" alt="" style="{caja("logo")}" {OV}>
      <div class="bri" id="s{NC}-b1" data-layout-ignore {OV}></div><div class="bri" id="s{NC}-b2" data-layout-ignore {OV}></div></div>""", f"""
      const LO = document.getElementById("s{NC}-logo"), ZR = document.getElementById("s{NC}-zo"), TOQ = {json.dumps(TOQ)};
      VIVO(tl, {CIERRE}, (s) => {{
        // el logo aparece grande en el centro, se posa en su sitio y deja paso al zorro; cada vez que él lo toca, responde un poco
        const a = BLANDO((s - 0.02) / 0.42), p = JERK((s - 0.38) / 0.95), e = (0.90 + 0.10 * (1 - Math.pow(1 - LIM(s / 0.7), 3))) * Math.pow(2.05, 1 - p) * (1 + 0.045 * TOQ.reduce((v, t) => v + (s > t ? Math.sin(Math.PI * LIM((s - t) / 0.34)) * (1 - LIM((s - t) / 0.34)) * 1.6 : 0), 0));
        LO.style.opacity = a; LO.style.filter = a < 1 ? `blur(${{(14 * (1 - a)).toFixed(2)}}px)` : "none"; LO.style.transform = `translate(0px, ${{(150 * (1 - p)).toFixed(3)}}px) scale(${{e.toFixed(5)}})`;
        const z = 1 - Math.pow(1 - LIM((s - {ZO0}) / 1.05), 4); ZR.style.opacity = s >= {ZO0} ? 1 : 0; ZR.style.transform = `translate(${{(620 * (1 - z)).toFixed(3)}}px, ${{(26 * (1 - z)).toFixed(3)}}px) rotate(${{(7 * (1 - z)).toFixed(3)}}deg)`; }});
      tl.fromTo("#s{NC}-pa", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.8, ease: "sine.inOut", immediateRender: false }}, 0.05);
      {"".join(f"""
      tl.fromTo("#s{NC}-{n}", {{ opacity: 0, y: 58, scale: 0.97, filter: "blur(12px)" }}, {{ opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.85, ease: "power3.out", immediateRender: false }}, {t});""" for n, t in ENTR.items())}
      tl.fromTo("#s{NC}-zoom", {{ scale: 1.0 }}, {{ scale: 1.04, duration: {CIERRE}, ease: "sine.inOut", immediateRender: false }}, 0);
      tl.fromTo("#s{NC}-b1", {{ x: 0 }}, {{ x: 2300, duration: 1.5, ease: "sine.inOut", immediateRender: false }}, 3.3);
      tl.fromTo("#s{NC}-b2", {{ x: 0 }}, {{ x: 2300, duration: 1.5, ease: "sine.inOut", immediateRender: false }}, 6.0);""")
fx(0, FIN + LOGO0, "logo", 6); fx(0, FIN + ZO0 + .12, "aire", 0); fx(0, FIN + TOQ[0], "poplig", -2); fx(0, FIN + TOQ[1], "poplig", -3); [fx(0, FIN + t + .10, f"tecla_{k}", 2) for k, t in enumerate(ENTR.values(), 1)]; fx(0, FIN + 3.7, "destello", -8)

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
      #lente {{ position: absolute; inset: 0; z-index: 5; pointer-events: none; background: radial-gradient(78% 60% at 50% 45%, rgba(0,0,0,0) 55%, rgba(0,0,0,.20) 82%, rgba(0,0,0,.42) 100%); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
      <!-- Generado por construir_v006.py ({VER}) (EDL: ../../edl_v006.json) -->
{esc}
      <audio id="audio" class="clip" src="assets/audio/mezcla_{VER}.wav" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-volume="1"></audio>
      <div id="lente" class="clip" data-start="0" data-duration="{FIN}" data-track-index="2" data-layout-ignore></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }}); tl.fromTo("#lente", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, ease: "sine.inOut", immediateRender: false }}, {T(FIN - .44)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")
(R / f"momentos_{VER}.json").write_text(json.dumps({"efectos": [{"t": t, "efecto": e, "ajuste_db": a} for t, e, a in sorted(SFX)], "fin_voz": FIN, "total": TOTAL}, indent=1, ensure_ascii=False))
print("ok", TOTAL, len(SFX), "efectos", sorted({e for _, e, _ in SFX}))
