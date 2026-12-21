"""Mezcla del vídeo 2 de High Academy (v012) = v011 con los memes a pantalla completa (edl_v012.json: mismos tiempos y voces).
Cambios: el pop y el obturador de llegada de la tarjeta se quitan (ya no hay tarjeta); golpe de zoom en «interesa» (meme 1)
y en «viejo» (meme 2), donde la cámara da el golpe. Antes (v011):
Mezcla del vídeo 2 de High Academy (v011). Pedido del cliente sobre v010: «agrega efectos de sonido… cambia el meme de "lo logró,
señor" por uno más acorde… efectos de cámara, animaciones avanzadas».
- Meme 2 nuevo: «El futuro es hoy, ¿oíste, viejo?» (montar_v011.py, edl_v011.json), solo con su voz (separar_voz.py … edl_v011.json).
- Música del usuario desde MUS_DESDE para que su final natural siga cayendo en el final del vídeo (ahora 0,32 s más largo).
- Efectos: banco v010 + banco v011 (sintetizar_sfx_v011.py), cada uno a la misma sonoridad percibida y en sincronía con su
  animación o movimiento de cámara: whip en los whip pan (el golpe grave cae en el corte), zoom en la transición a través de la
  tarjeta, platillo al revés que sube hasta los cortes de los memes, aire en el enfoque inicial y en el acercamiento final de T1,
  destello en cada fuga de luz, tick en las palabras clave, pop al llegar cada tarjeta; se mantienen impactos, glitch, blips,
  brillos, obturador, subida y caída de sub-grave.
- Resto como v010 (voz +3 dB, cama de música a VOZ−15 dB, sin música en los memes, limitador suave).
Uso (desde video-002_high-academy): python3 02_recursos/audio/mezcla_v012.py"""
import subprocess, json, pathlib
import numpy as np
from scipy.signal import lfilter

SR = 48000
A = pathlib.Path("02_recursos/audio")
FX = A / "sfx_v010"; FX11 = A / "sfx_v011"
MUSICA = A / "musica_usuario/prettyjohn1-promo-music_35sec-595671.mp3"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v012.wav")
EDL = json.load(open("edl_v012.json")); E9 = json.load(open("edl_v009.json"))
FIN = EDL["fin_voz"]; TOTAL = round(FIN + 6.0, 3)
SG = {s["seg"]: s for s in EDL["segmentos"]}; S9 = {s["seg"]: s for s in E9["segmentos"]}
MEMES = [s for s in EDL["segmentos"] if s["toma"].startswith("MEME")]
SFX_LUFS, VOZ_DB, SFX_BUS_DB = -16.0, 3.0, -6.0
MUS_DESDE = 3.13
MUS_BAJO_VOZ = -15.0

def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).astype(np.float64)
db = lambda x: 10 ** (x / 20)
B1, A1 = [1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585]
B2, A2 = [1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621]
def kw(x): return lfilter(B2, A2, lfilter(B1, A1, x))
def kmax(x):
    y = kw(x); w, h = int(.1 * SR), int(.025 * SR)
    return -0.691 + 10 * np.log10(max(max(np.mean(y[i:i + w] ** 2) for i in range(0, max(1, len(y) - w), h)), 1e-12))
def kmed(x):  # sonoridad media (ventanas de 400 ms con señal)
    y = kw(x); w = int(.4 * SR); p = np.array([np.mean(y[i:i + w] ** 2) for i in range(0, len(y) - w, w // 2)])
    p = p[p > np.max(p) * 1e-3]; return -0.691 + 10 * np.log10(np.mean(p))

# ---- voz: la de v009 (mismos tratamientos), recolocada en los tiempos de v010
n = int(TOTAL * SR)
voz9 = load("03_escenas/reel/assets/audio/voz_v001.wav")
D2 = json.load(open("edl_v005.json"))["desplazamientos_v005"][1]["segundos"]; D1 = json.load(open("edl_v008.json"))["desplazamientos_v008"][0]["segundos"]
P1, P2 = E9["desplazamientos_v009"][0]["segundos"], E9["desplazamientos_v009"][1]["segundos"]
i0 = int(15.61 * SR); voz9 = np.concatenate([voz9[:i0], voz9[i0 + int(round(-D2 * SR)):]])
i1 = int(7.0 * SR); voz9 = np.concatenate([voz9[:i1], np.zeros(int(round(D1 * SR))), voz9[i1:]])
voz9 = np.concatenate([voz9[:i1], voz9[i1 + int(round(-P1 * SR)):]])
i3 = int(16.0 * SR); voz9 = np.concatenate([voz9[:i3], np.zeros(int(round(P2 * SR))), voz9[i3:]])
voz = np.zeros(n)
for k in (1, 3, 5):   # cada toma del profe, tal cual estaba en v009, a su nuevo inicio
    a9, d = int(S9[k]["inicio"] * SR), int(S9[k]["duracion"] * SR); a = int(SG[k]["inicio"] * SR)
    voz[a:a + d] = voz9[a9:a9 + d]
voz *= db(VOZ_DB)

# ---- música del usuario
t = np.arange(n) / SR
mus = load(MUSICA)[int(MUS_DESDE * SR):][:n]; mus = np.pad(mus, (0, n - len(mus)))
vz = voz[int(0.3 * SR):int(FIN * SR)]
mus *= db(kmed(vz) + MUS_BAJO_VOZ - kmed(mus[:int(FIN * SR)]))
env = np.where(t < FIN, 1.0, db(6.0))
for m in MEMES:
    env = np.where((t >= m["inicio"] - 0.06) & (t < m["inicio"] + m["duracion"] + 0.04), 0.0, env)
k = int(0.12 * SR); env = np.convolve(np.pad(env, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]
env *= np.clip(t / 0.25, 0, 1) * np.clip((TOTAL - t) / 0.8, 0, 1)
mus *= env

# ---- efectos (tiempo de montaje, archivo, ajuste dB)
c = [SG[k]["inicio"] for k in (2, 3, 4, 5)] + [FIN]   # cortes
s1, s3, s5 = SG[1]["inicio"], SG[3]["inicio"], SG[5]["inicio"]
EV = [(0.00, "aire", -10),                                                     # enfoque inicial
      (s1 + 1.227, "impacto", 0), (s1 + 1.483, "glitch_corto", -3), (s1 + 2.13, "tick", -9), (s1 + 2.25, "blip", -5),
      (s1 + 3.06, "tick", -9), (s1 + 3.271, "golpe_zoom", -2), (s1 + 3.3, "destello", -9),
      (s1 + 4.02, "brillo", -7), (s1 + 4.09, "pop", -8), (s1 + 4.75, "glitch", -3), (s1 + 5.23, "blip", -6),
      (s1 + 5.2, "aire", -11),                                                  # acercamiento final de T1
      (c[0] - 0.75, "reverso", -8), (c[0] - 0.2, "whip", 0),                    # whip pan al meme 1 (golpe en el corte)
      (c[0] + 0.12, "destello", -10), (c[0] + 1.5, "golpe_zoom", -4),          # fuga de luz; golpe en «interesa»
      (c[1] - 0.45, "zoom", -1),                                                # zoom a través de la tarjeta → T2
      (s3 + 0.06, "destello", -10), (s3 + 0.1, "tick", -10), (s3 + 1.72, "impacto", -2), (s3 + 3.536, "golpe_zoom", -2),
      (s3 + 3.62, "tick", -10), (s3 + 5.858, "blip", -4), (s3 + 6.24, "glitch", -4), (s3 + 6.368, "impacto", -5),
      (c[2] - 0.75, "reverso", -9), (c[2] - 0.24, "barrido_1", 0),              # franjas al meme 2
      (c[2] + 0.14, "destello", -10), (c[2] + 2.12, "golpe_zoom", -4),         # fuga de luz; golpe en «viejo»
      (c[3] - 0.2, "whip", 0),                                                  # whip pan de vuelta a T3
      (s5 + 0.02, "destello", -9), (s5 + 0.06, "tick", -9), (s5 + 0.08, "brillo", -5),
      (s5 + 2.828, "impacto", 0), (s5 + 2.84, "glitch", -3), (s5 + 2.85, "destello", -10),
      (FIN - 0.95, "subida", -9), (FIN - 0.24, "barrido_3", -2), (FIN, "caida_sub", -2), (FIN + 0.05, "destello", -9), (FIN + 0.15, "brillo", -6)]
sfx = np.zeros(n); cache = {}; log = []
for tt, f, adj in sorted(EV):
    if f not in cache:
        x = load((FX11 if (FX11 / f"{f}.wav").exists() else FX) / f"{f}.wav"); cache[f] = x * db(SFX_LUFS - kmax(x))
    x = cache[f] * db(adj); i = int(tt * SR); x = x[:n - i]
    sfx[i:i + len(x)] += x; log.append({"t": round(tt, 3), "archivo": f"{'sfx_v011' if (FX11 / f'{f}.wav').exists() else 'sfx_v010'}/{f}.wav", "ajuste_db": adj})
sfx *= db(SFX_BUS_DB)

# ---- voces de los memes
for m in MEMES:
    mm = load(A / f"{m['clip']}_voz.wav"); mm = mm * db(kmax(vz) - kmax(mm) - 1.0)
    k2 = int(0.015 * SR); mm[:k2] *= np.linspace(0, 1, k2); mm[-k2:] *= np.linspace(1, 0, k2)
    i = int(m["inicio"] * SR); mm = mm[:n - i]; voz[i:i + len(mm)] += mm

mix = (voz + mus + sfx) * db(2.0)
lim = db(-1.5)
if np.max(np.abs(mix)) > lim:
    g = np.minimum(1, lim / np.maximum(np.abs(mix), 1e-9)); k = int(0.005 * SR); g = -np.convolve(-g, np.ones(k) / k, mode="same"); mix *= np.minimum(g, 1)
mix = np.clip(mix, -0.98, 0.98)
OUT.parent.mkdir(parents=True, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", "-c:a", "pcm_s16le", str(OUT)],
               input=mix.astype(np.float32).tobytes(), check=True)
json.dump({"efectos": log, "musica": str(MUSICA), "musica_desde_s": MUS_DESDE}, open(A / "efectos_v012.json", "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(EV), "efectos", TOTAL)
