"""v003 · Voz del vídeo 6 («Del Seg 0:17 al Seg 0:22 mejorar la calidad de la voz»): mismo método que el vídeo 4 v003, en las seis tomas.
Cada segmento: voz limpia (limpiar_v003.py) + algo del detalle original por encima de 450 Hz (el viento de las dos voces en off está por debajo) + timbre igualado + misma sonoridad.
Uso (desde video-006_prestaclick): python3 02_recursos/audio/voz_v003.py [salida.wav]"""
import json, re, subprocess, sys, glob, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
SR = 48000; HP = butter(4, 450, "high", fs=SR, output="sos"); E = json.load(open("edl.json"))["segmentos"]; OUT = sys.argv[1] if len(sys.argv) > 1 else "03_escenas/reel/assets/audio/voz_v003.wav"
DET = {1: .05, 2: .15, 3: .08, 4: .08, 5: .20, 6: .05}      # parte del detalle original (> 450 Hz) que se devuelve
# timbre común: menos caja (250 y 480 Hz), más claridad (3,2 kHz) y aire. Las dos voces en off (móvil pegado a la boca) llevan además menos graves, lo que les sobra frente al micro de solapa
EQ = "highpass=f=90,highpass=f=90,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=480:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=0.9:g=3,highshelf=f=6500:g=3.5"
EXTRA = {2: ",equalizer=f=215:t=q:w=0.9:g=-4.5", 5: ",equalizer=f=205:t=q:w=0.8:g=-5.5,equalizer=f=500:t=q:w=1.2:g=-3.5,equalizer=f=2200:t=q:w=1:g=1.5,highshelf=f=8000:g=2"}
COMP = ",deesser=i=0.25:m=0.4:f=0.5,acompressor=threshold=-24dB:ratio=2.2:attack=10:release=160:knee=6"
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode())[-1])
out = np.zeros(int(round(sum(s["duracion"] for s in E) * SR)), np.float32)
for s in E:
    k = s["seg"]; y = sf.read(f"02_recursos/audio/limpia/seg{k:02d}.wav", dtype="float32")[0]; x = sf.read(glob.glob(f"02_recursos/audio/seg{k:02d}_*.wav")[0], dtype="float32")[0].mean(1)
    z = y + DET[k] * sosfiltfilt(HP, x - y).astype(np.float32); z = ff(z * 10 ** ((-20 - lufs(z)) / 20), EQ + EXTRA.get(k, "") + COMP); z = ff(z * 10 ** ((-19 - lufs(z)) / 20), "alimiter=limit=0.58:attack=5:release=60:level=false")      # solo toca 3 o 4 picos sueltos
    n = min(len(z), int(s["duracion"] * SR)); z = z[:n]; f = int(.015 * SR); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f)
    a = int(round(s["inicio"] * SR)); out[a:a + n] += z[:len(out) - a]
    print(k, "pico %.2f" % np.abs(z).max())
sf.write(OUT, np.stack([out, out], 1), SR, subtype="FLOAT"); print("ok", OUT)
