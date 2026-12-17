"""EDL del vídeo 1 de Prestaclick (v002: T2 entra en 1.30 s; de 0.42 a 1.30 s hablaba un hombre de fondo): cada toma recortada por la voz (inicio −0.15 s, final tras la última palabra).
Uso (desde video-001_prestaclick): python3 montar_edl.py"""
import json
CORTES = [  # (toma, entrada, salida) en segundos de la copia 1080
    ("T1V1", 0.54, 4.565), ("T2V1off", 1.30, 6.85), ("T3V1", 0.45, 4.75), ("T4V1", 0.68, 3.95),
    ("T5V1", 0.32, 3.72), ("T6V1", 0.43, 3.90), ("T7V1", 0.52, 5.30)]
CORR = {"precemos": "préstamos", "PrestaClick": "Prestaclick", "clic.": "click.", "$2,000": "dos mil", "No": "¿No", "dinero,": "dinero?", "más": "más"}
segs, t, palabras = [], 0.0, []
for k, (toma, a, b) in enumerate(CORTES, 1):
    d = round(b - a, 4)
    segs.append({"seg": k, "toma": toma, "entrada": a, "salida": b, "duracion": d, "inicio": round(t, 4)})
    ws = json.load(open(f"01_transcripcion/{toma}_palabras.json"))
    if toma == "T2V1off":  # Whisper unió la voz del hombre (0.42–0.78) con «más mercadería» de ella (1.35–2.34)
        ws = [{"text": "más", "start": 1.35, "end": 1.64}, {"text": "mercadería,", "start": 1.70, "end": 2.34}] + [w for w in ws if w["start"] >= 2.3]
    for w in ws:
        if a - 0.05 <= w["start"] < b:
            tx = CORR.get(w["text"], w["text"])
            palabras.append({"text": tx, "start": round(t + w["start"] - a, 3), "end": round(min(t + w["end"] - a, t + d), 3), "seg": k})
    t += d
json.dump({"segmentos": segs, "fin_voz": round(t, 4)}, open("edl.json", "w"), indent=1)
json.dump(palabras, open("01_transcripcion/palabras_montaje.json", "w"), ensure_ascii=False, indent=1)
print(round(t, 3), " ".join(p["text"] for p in palabras))
