"""AtuqCode vídeo 2 · montaje de la voz sobre la rejilla de la música (Mixkit 470 «Golden Storm», 127 ppm).
Voz sintética propia (la misma del vídeo 1, Qwen3-TTS con nuestra propia toma como referencia; no imita a nadie).
Cada tramo se coloca con su palabra clave en el pulso. Salidas: voz.wav (48 kHz, desde 0) y palabras.json. Uso (desde la carpeta del proyecto): python 01_transcripcion/monta_voz.py"""
import json, subprocess, numpy as np
B = 240 / 127; b = B / 4; SR = 48000; TOTAL = 44.5
def n(k): return round(k * b, 4)
# (toma, desde, hasta, tiempo en el vídeo de «desde»)  — los cortes caen en silencios
SEG = [("a1", .33, 4.25, 1.23), ("a1", 4.62, 10.25, n(12) - .09), ("b1", .38, 1.62, n(24) - .08), ("b1", 2.05, 3.30, n(28) + .02), ("c4", .72, 2.20, 15.14), ("c4", 2.33, 5.60, n(42) + .0),
       ("d3", .62, 1.66, n(52) - .50), ("d3", 1.84, 4.60, n(55) - .45), ("e7", .52, 1.55, 28.39), ("e7", 1.76, 3.95, n(64) + .0), ("g3", .42, 1.60, 35.0), ("g3", 1.90, 3.60, n(78) - .07), ("h4", .48, 3.95, 38.84)]
out = np.zeros(int(TOTAL * SR), np.float32); W = []
for t, a, z, v in SEG:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f"01_transcripcion/{t}.wav", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32)
    s = x[int(a * SR):int(z * SR)].copy(); q = int(.02 * SR); s[:q] *= np.linspace(0, 1, q); s[-q:] *= np.linspace(1, 0, q)
    e = (s[:len(s) // 1440 * 1440].reshape(-1, 1440) ** 2).mean(1); niv = 10 * np.log10(e[e > e.max() * .02].mean()); s *= 10 ** (np.clip(-20 - niv, -4, 4) / 20)   # todas las frases al mismo nivel
    i = int(v * SR); out[i:i + len(s)] += s
    for w in json.load(open(f"01_transcripcion/{t}_alineado.json")):
        if a <= w["start"] < z: W.append({"t": w["text"], "i": round(w["start"] - a + v, 3), "f": round(w["end"] - a + v, 3)})
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "01_transcripcion/voz.wav"], input=out.tobytes(), check=True)
json.dump({"ppm": 127, "pulso": b, "compas": B, "total": TOTAL, "palabras": W}, open("01_transcripcion/palabras.json", "w"), ensure_ascii=False, indent=0)
print(len(W), " ".join(f"{w['t']}[{w['i']:.2f}]" for w in W))
