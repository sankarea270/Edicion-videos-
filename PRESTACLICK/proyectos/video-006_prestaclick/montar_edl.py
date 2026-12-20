"""EDL del vídeo 6 de Prestaclick: cada toma recortada por la voz (entrada ≈ 0,04–0,10 s antes del arranque de energía de la
primera palabra, salida después de la última, fin medido por energía 200–3500 Hz y 3–12 kHz). Frases completas, sin comerse finales.
T2 y T6 son voz en off (grabadas con el móvil): solo se usa su audio, con una escena gráfica encima (como en los vídeos 3–5).
T5V6 no se usa: es la misma toma que T4V6 exportada dos veces (audio idéntico, misma imagen).
Finales medidos: T1 «tranquilidad.» 3,96 s · T2 «créditos.» 5,66 s · T3 «quedan.» 2,88 s (se alarga a 3,34 para que «quedan» se lea) · T4 «artículos.» 3,50 s ·
T6 «seguro.» 5,20 s · T7 «Prestaclick» 3,16 s. Cada toma sigue 0,2–0,34 s tras la última palabra para que el último titular se lea
y la pausa entre frases sea natural (0,24–0,40 s). T3 empieza a hablar en el primer fotograma de la toma (entrada 0,00).
Correcciones evidentes de la transcripción: PrestaClick → Prestaclick; «presta clic.» → «Prestaclick.» (nombre de la marca);
y → Y, más → Más al empezar frase.
Uso (desde video-006_prestaclick): python3 montar_edl.py"""
import json
CORTES = [("T1V6", 0.48, 4.26), ("T2V6off", 0.28, 5.86), ("T3V6", 0.00, 3.34), ("T4V6", 0.26, 3.74), ("T6V6off", 0.28, 5.42), ("T7V6", 0.36, 3.50)]
CORR = {"PrestaClick": "Prestaclick"}
# palabras que la transcripción parte o escribe mal: se reparten con los tiempos de la energía (tiempos de la toma)
# clave: (toma, palabra, inicio en la transcripción), para tocar solo esa aparición
PARTIR = {("T4V6", "y", 0.28): [("Y", 0.32, 0.36)],
          ("T7V6", "más", 0.42): [("Más", 0.40, 0.51)],
          ("T7V6", "presta", 2.56): [("Prestaclick.", 2.56, 3.16)],
          ("T7V6", "clic.", 2.95): []}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b, *cg) in enumerate(CORTES, 1):
    cg = cg[0] if cg else 0.0
    d = round(b - a + cg, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4), **({"congelado": cg} if cg else {})})
    ws = []
    for w in json.load(open(f"01_transcripcion/{toma}_palabras.json")):
        ws += [{"text": x, "start": s, "end": e} for x, s, e in PARTIR.get((toma, w["text"], round(w["start"], 2)), [(CORR.get(w["text"], w["text"]), w["start"], w["end"])])]
    for w in ws:
        if a - 0.05 <= w["start"] < b:
            palabras.append({"text": w["text"], "start": round(t + max(w["start"], a) - a, 3),
                             "end": round(min(t + w["end"] - a, t + d), 3), "seg": k, "local": round(max(w["start"], a) - a, 3)})
    t += d
json.dump({"segmentos": segs, "fin_voz": round(t, 4)}, open("edl.json", "w"), indent=1)
json.dump(palabras, open("01_transcripcion/palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
print(round(t, 3))
for s in segs:
    print(s["seg"], s["toma"], s["inicio"], s["duracion"], " ".join(f"{p['text']}[{p['local']}]" for p in palabras if p["seg"] == s["seg"]))
