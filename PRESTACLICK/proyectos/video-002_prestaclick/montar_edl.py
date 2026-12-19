"""EDL del vídeo 2 de Prestaclick: cada toma recortada por la voz (entrada ≈ 0,15 s antes de la primera palabra, salida tras la última).
T4 es voz en off (mano y edificio): se usa solo su audio, con una escena gráfica encima.
Correcciones evidentes de la transcripción: «Cusco,¿necesitas» se separa (Cusco 0,80–1,30; ¿necesitas 1,55–1,87, medido por energía),
«2.000» → dos mil, «previsto» → imprevisto, «PrestaClick» → Prestaclick, «clic» → click.
Uso (desde video-002_prestaclick): python3 montar_edl.py"""
import json
CORTES = [("T1V2", 0.65, 4.85), ("T2V2", 0.73, 5.05), ("T3V2", 0.62, 4.80), ("T4V2off", 0.55, 6.15), ("T5V2", 0.85, 5.40)]
CORR = {"2.000": "dos mil", "previsto": "imprevisto", "PrestaClick.": "Prestaclick.", "clic.": "click.", "rápido,": "Rápido,"}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b) in enumerate(CORTES, 1):
    d = round(b - a, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4)})
    ws = json.load(open(f"01_transcripcion/{toma}_palabras.json"))
    if toma == "T1V2":
        ws = [{"text": "Cusco,", "start": 0.80, "end": 1.30}, {"text": "¿necesitas", "start": 1.55, "end": 1.87}] + ws[1:]
    for w in ws:
        if a - 0.05 <= w["start"] < b:
            palabras.append({"text": CORR.get(w["text"], w["text"]), "start": round(t + w["start"] - a, 3),
                             "end": round(min(t + w["end"] - a, t + d), 3), "seg": k, "local": round(w["start"] - a, 3)})
    t += d
json.dump({"segmentos": segs, "fin_voz": round(t, 4)}, open("edl.json", "w"), indent=1)
json.dump(palabras, open("01_transcripcion/palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
print(round(t, 3)); [print(s["seg"], s["toma"], s["inicio"], s["duracion"], " ".join(f"{p['text']}[{p['local']}]" for p in palabras if p["seg"] == s["seg"])) for s in segs]
