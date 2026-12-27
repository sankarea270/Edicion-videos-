"""v003 · Voz del vídeo 4 («Del seg 0:08 al 0:14 el audio está medio distorsionado, mejorar la calidad; y mejora la voz»).
Cada segmento: voz limpia (limpiar_v003.py) + un poco de la toma original para que siga natural (nada en la voz en off, que es donde está el viento) + timbre igualado + misma sonoridad.
Uso (desde video-004_prestaclick): python3 02_recursos/audio/voz_v003.py [salida.wav]"""
import json, re, subprocess, sys, glob, numpy as np, soundfile as sf
SR = 48000; E = json.load(open("edl.json"))["segmentos"]; OUT = sys.argv[1] if len(sys.argv) > 1 else "03_escenas/reel/assets/audio/voz_v003.wav"
ORIG = {1: .06, 2: .16, 3: .14, 4: 0.0, 5: .03, 6: .05}      # parte de la toma original que se conserva (ambiente muy bajo)
# timbre común: menos caja (250 y 480 Hz), más claridad (3,2 kHz) y aire; la voz en off lleva además lo que le falta al móvil frente al micro de solapa (+4,5 dB a 4,8 kHz)
EQ = "highpass=f=90,highpass=f=90,equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=480:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=0.9:g=3,highshelf=f=6500:g=3.5"
EQ4 = ",equalizer=f=4800:t=q:w=0.9:g=4.5"
COMP = ",deesser=i=0.25:m=0.4:f=0.5,acompressor=threshold=-24dB:ratio=2.2:attack=10:release=160:knee=6"
def ff(x, af): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", af, "-ar", str(SR), "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout, np.float32).copy()
def lufs(x): return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", subprocess.run(["ffmpeg", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode())[-1])
out = np.zeros(int(round(sum(s["duracion"] for s in E) * SR)), np.float32)
for s in E:
    k = s["seg"]; y = sf.read(f"02_recursos/audio/limpia/seg{k:02d}.wav", dtype="float32")[0]; x = sf.read(glob.glob(f"02_recursos/audio/seg{k:02d}_*.wav")[0], dtype="float32")[0].mean(1)
    z = y * (1 - ORIG[k]) + x * ORIG[k]; z = ff(z * 10 ** ((-20 - lufs(z)) / 20), EQ + (EQ4 if k == 4 else "") + COMP); z = ff(z * 10 ** ((-19 - lufs(z)) / 20), "alimiter=limit=0.58:attack=5:release=60:level=false")      # solo toca 3 o 4 picos sueltos
    n = min(len(z), int(s["duracion"] * SR)); z = z[:n]; f = int(.015 * SR); z[:f] *= np.linspace(0, 1, f); z[-f:] *= np.linspace(1, 0, f)
    a = int(round(s["inicio"] * SR)); out[a:a + n] += z[:len(out) - a]
    print(k, "pico %.2f" % np.abs(z).max())
sf.write(OUT, np.stack([out, out], 1), SR, subtype="FLOAT"); print("ok", OUT)
