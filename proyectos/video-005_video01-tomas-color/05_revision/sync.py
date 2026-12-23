"""Mide el desfase voz del montaje ↔ audio original de cada toma (ms; + = la voz va tarde)."""
import json, subprocess, sys, numpy as np
from scipy.signal import correlate
SR = 8000
def a(p, ss, t):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-af", f"atrim={ss}:{ss+t},highpass=f=120", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); return x
W = sys.argv[1] if len(sys.argv) > 1 else "03_escenas/reel/assets/audio/voz.wav"
for e in json.load(open("edl.json"))["segmentos"]:
    ext = "MP4" if "off" in e["toma"] else "mp4"; n = e["toma"].replace("V1off", "V1 off")
    r = []
    for d in (.6, e["duracion"] - 3):
        x = a(W, e["inicio"] + d, 2); y = a(f"../../brutos/video-001_tomas-colorizadas/{n}.{ext}", e["entrada"] + d, 2)
        c = correlate(x, y, "full", "fft"); r.append(round((np.argmax(np.abs(c)) - len(y) + 1) / SR * 1000))
    print(e["toma"], r)
