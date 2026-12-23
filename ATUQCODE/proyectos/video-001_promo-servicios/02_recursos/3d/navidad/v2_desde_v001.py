A="/home/user/Edicion-videos-/ATUQCODE/proyectos/video-001_promo-servicios/03_escenas/"; t=open(A+"reel_v001/construir_v001.py").read()
def r(a,b,n=1):
    global t; assert t.count(a)==n,(t.count(a),a[:80]); t=t.replace(a,b)
t='"""AtuqCode · vídeo 1, v002 navideña (23-12-2026). Pedido: «me gusta pero podrías darle el toque navideño […] al final no incluyas el número,\nsolo redes y demás». Misma edición que v001 con gorro, nieve, luces y regalos (3D propio), caja de música, «¡Feliz Navidad!» y cierre sin teléfono.\nUso (desde esta carpeta): python3 construir_v002.py"""\n'+t.split('"""',2)[2].lstrip("\n")
r('promo v001</title>','promo v002 Navidad</title>'); r('TOTAL = round(c["fin"] + 4.0, 4)','TOTAL = round(c["fin"] + 5.0, 4); NAV = round(c["fin"] + 1.12, 4)'); r('mezcla_v001.wav','mezcla_v002.wav')
# logo con gorro
r('SVG = (R / "assets/img/marca_clara.svg").read_text();','''GORRO = '<g transform="rotate(-9 600 220)"><path fill="#cf1826" d="M432 214C424 96 486 -66 612 -104C716 -134 838 -70 846 74C850 96 806 100 802 78C792 36 766 22 734 34C752 92 764 150 768 214Z"/><path fill="#a81220" d="M734 34C716 40 704 52 694 72C716 60 728 50 734 34Z"/><rect x="404" y="186" width="392" height="84" rx="42" fill="#fff"/><circle cx="826" cy="112" r="56" fill="#fff"/></g>'
SVG = (R / "assets/img/marca_clara.svg").read_text().replace("<svg ", '<svg style="overflow:visible" ', 1).replace("</svg>", GORRO + "</svg>");''')
r('def ico(n):','''def guirnalda(i, y=0):   # luces cálidas colgadas del borde superior
    P = [(-60, 40), (250, 66), (560, 48), (850, 70), (1140, 36)]; d = f"M{P[0][0]} {P[0][1]}"; b = ""; k = 0
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        cx, cy = (x0 + x1) / 2, max(y0, y1) + 118; d += f" Q{cx} {cy} {x1} {y1}"
        for j in range(5):
            u = (j + .5) / 5; x = (1 - u) ** 2 * x0 + 2 * u * (1 - u) * cx + u * u * x1; q = (1 - u) ** 2 * y0 + 2 * u * (1 - u) * cy + u * u * y1
            b += f'<g class="bo b{k % 3}"><circle cx="{x:.0f}" cy="{q + 20:.0f}" r="44" fill="url(#hal)"/><rect x="{x - 6:.0f}" y="{q - 4:.0f}" width="12" height="14" rx="3" fill="#2a2d33"/><ellipse cx="{x:.0f}" cy="{q + 22:.0f}" rx="12" ry="16" fill="#ffd08a"/></g>'; k += 1
    return f'<svg class="gui" id="{i}" viewBox="0 0 1080 260" style="top:{y}px" aria-hidden="true"><defs><radialGradient id="hal"><stop offset="0" stop-color="#ffb95e" stop-opacity=".62"/><stop offset=".45" stop-color="#ff9d3a" stop-opacity=".2"/><stop offset="1" stop-color="#ff9d3a" stop-opacity="0"/></radialGradient></defs><path d="{d}" fill="none" stroke="#2a2d33" stroke-width="5"/>{b}</svg>'
def ico(n):''')
r('.velo {{','.gui {{ position: absolute; left: 0; width: 1080px; height: 260px; overflow: visible; }} #nieve {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; z-index: 8; pointer-events: none; }} #hilo {{ position: absolute; left: 538px; top: -40px; width: 4px; height: 640px; background: #24262b; opacity: 0; }}\n.velo {{')
# gato grande: hueco para el gorro bajo el titular
r('"left:-54px;top:470px;width:1188px;height:1430px"','"left:-13px;top:560px;width:1106px;height:1331px"',2)
# adorno: el hilo sigue hasta arriba
r('{fan("f10", "idea", -70, 860, 860)}','{fan("f10", "idea", -70, 860, 860)}<div id="hilo"></div>')
r('OUT("p4 p5", C.esc - .3, .16);','ft("#hilo", {{ opacity: 0, scaleY: 0, transformOrigin: "50% 0%" }}, {{ opacity: 1, scaleY: 1, duration: .3, ease: "power3.out" }}, C.idea + 95 / 30); OUT("p4 p5", C.esc - .3, .16);')
# contacto y cierre
r('<div class="sc azu" id="s11">','<div class="sc azu" id="s11">{guirnalda("gu1")}')
r('{t("r1", "software y diseño a medida", 0, 908, 58, "s c")}','{t("r1", "feliz navidad", 0, 902, 150, "c")}{guirnalda("gu2")}')
r('<div class="co" id="co1" style="top:1214px">{ico("whatsapp")}+51 965 334 948</div><div class="co" id="co2" style="top:1292px">{ico("instagram")}@atuqcodesite</div><div class="co" id="co3" style="top:1370px">{ico("pin")}Cusco, Perú</div>','<div class="co" id="co1" style="top:1300px">{ico("instagram")}@atuqcodesite</div><div class="co" id="co2" style="top:1380px">{ico("facebook")}Atuq Code</div><div class="co" id="co3" style="top:1460px">{ico("pin")}Cusco, Perú</div>')
r('#fw {{ position: absolute; left: {M}px; top: 1010px;','#fw {{ position: absolute; left: {M}px; top: 1100px;')
r('WD("r1", [.72, .75, .78, .81, .84].map(x => C.fin + x));','WD("r1", [NAV - .04, NAV + .3], .5);')
r('C.fin + .95); ["#co1"','C.fin + 1.9); ["#co1"'); r('C.fin + 1.12 + k * .1)','C.fin + 2.08 + k * .1)')
r('FIN = {TOTAL};','FIN = {TOTAL}, NAV = {NAV};')
r('<audio id="aud"','<canvas id="nieve" width="1080" height="1920" data-layout-ignore></canvas>\n<audio id="aud"')
r('window.__timelines["main"] = tl;','''// luces: tres grupos que parpadean al pulso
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
window.__timelines["main"] = tl;''')
r('NAV = {NAV};','NAV = {NAV}, PU = {J["pulso"]};')
open(A+"reel_v002/construir_v002.py","w").write(t)
