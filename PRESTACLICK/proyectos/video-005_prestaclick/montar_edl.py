"""EDL del vídeo 5 de Prestaclick: cada toma recortada por la voz (entrada ≈ 0,08 s antes del arranque de energía de la primera
palabra, salida después de la última, fin medido por energía 200–3500 Hz y 3–12 kHz). Frases completas, sin comerse finales.
T4 es voz en off (árboles y plaza grabados con el móvil): solo se usa su audio, con una escena gráfica encima (como en los vídeos 3 y 4).
Finales medidos: T1 «extra?» 3,08 s · T2 «compra?» 3,44 s · T3 «liquidez?» 2,30 s · T4 «innecesarias» 6,62 s · T5 «compromiso» 5,14 s ·
T6 «prestarte» 4,26 s. Cada toma sigue 0,2–0,3 s en silencio tras la última palabra (sonríe o camina) para que el último titular se lea antes de la
transición (≥ 0,5 s) y la pausa entre frases sea natural (0,26–0,40 s).
T6 termina a 4,55 s (no hay más grabación): se alarga 0,40 s congelando su último fotograma («congelado», tpad) para que «prestarte»
se lea antes del zoom del isotipo; esa cola queda casi toda bajo el isotipo que sale del deslizador y llena la pantalla.
Correcciones evidentes de la transcripción: gaso → gasto, Ylo → Y lo, PrestaClick → Prestaclick, cuanto → cuánto, o → ¿o,
liquidez. → liquidez? (pregunta). Whisper junta «tú,¿necesitas» y «pendiente,¿necesitas»: se separan en el silencio que mide la energía.
Uso (desde video-005_prestaclick): python3 montar_edl.py"""
import json
CORTES = [("T1V5", 0.54, 3.36), ("T2V5", 0.58, 3.70), ("T3V5", 0.50, 2.50), ("T4V5off", 0.24, 6.94), ("T5V5", 0.44, 5.44), ("T6V5", 0.78, 4.54, 0.40)]
CORR = {"gaso": "gasto", "PrestaClick,": "Prestaclick,", "cuanto": "cuánto", "o": "¿o", "liquidez.": "liquidez?"}
# palabras que Whisper junta o pone mal: se reparten con los tiempos de la energía (tiempos de la toma)
PARTIR = {("T1V5", "tú,¿necesitas"): [("tú,", 0.96, 1.14), ("¿necesitas", 1.36, 1.66)],
          ("T2V5", "pendiente,¿necesitas"): [("pendiente,", 1.47, 1.92), ("¿necesitas", 1.96, 2.58)],
          ("T5V5", "Ylo"): [("Y", 0.52, 0.56), ("lo", 0.56, 0.63)],
          ("T6V5", "PrestaClick,"): [("Prestaclick,", 1.08, 1.64)]}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b, *cg) in enumerate(CORTES, 1):
    cg = cg[0] if cg else 0.0
    d = round(b - a + cg, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4), **({"congelado": cg} if cg else {})})
    ws = []
    for w in json.load(open(f"01_transcripcion/{toma}_palabras.json")):
        ws += [{"text": x, "start": s, "end": e} for x, s, e in PARTIR.get((toma, w["text"]), [(CORR.get(w["text"], w["text"]), w["start"], w["end"])])]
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
