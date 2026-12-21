"""Mezcla del vídeo 2 de High Academy (v014) = v013 (aprobada) con el cierre de 8 s (antes 6) y su animación del logo.
- Música: igual que v013 hasta el cierre; para que el final del tema siga cayendo en el cierre ahora más largo, en el pulso de
  la música más cercano tras el corte (tema 28,75 s) salta 4 pulsos atrás (2,609 s, a 26,14 s) con un fundido cruzado de 30 ms:
  el último golpe del tema (31,4 s) cae a ≈28,1 s y su cola se apaga con el fundido final.
- Efectos del cierre al ritmo de la animación: barrido y pop cuando el logo entra girando, aire cuando vuela a su sitio, golpe
  cuando aterriza, destellos con los dos brillos, caída de sub-grave en el corte.
Antes (v013):
Mezcla del vídeo 2 de High Academy (v013). Pedido del cliente: «la música, que comience con el vídeo; súbele un poco».
- Misma voz y memes que v011 (edl_v011.json: Derbez «¡Ah, caray! Eso sí me interesa.» y «El futuro es hoy, ¿oíste, viejo?»,
  solo con sus voces y sin música debajo).
- Música del usuario desde el segundo 5,88 del tema: ahí entra la batería completa (los primeros ~6 s del tema son una
  introducción casi muda: por eso en v011 parecía empezar tarde). Fundido de entrada de solo 0,05 s: la música golpea con el
  primer fotograma. Su último golpe (31,4 s del tema) cae en el cierre (≈25,5 s) y la cola se apaga sola al final. Cama 3 dB más alta: VOZ−12 dB (antes −15) mientras se habla; +6 dB en el cierre.
- Efectos al estilo del vídeo 1 (construir_v013.py): sin los de glitch, franjas, fugas de luz ni del logo junto a la palabra,
  que ya no están; golpe en cada meme (entra con golpe de zoom y temblor) y barrido en cada destello de salida; se mantienen
  impactos de los titulares, golpes de zoom, blips de los iconos, ticks de palabras clave, subida y caída hacia el cierre.
Uso (desde video-002_high-academy): python3 02_recursos/audio/mezcla_v014.py"""
import subprocess, json, pathlib
import numpy as np
from scipy.signal import lfilter

SR = 48000
A = pathlib.Path("02_recursos/audio")
FX = A / "sfx_v010"; FX11 = A / "sfx_v011"
MUSICA = A / "musica_usuario/prettyjohn1-promo-music_35sec-595671.mp3"
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v014.wav")
EDL = json.load(open("edl_v011.json")); E9 = json.load(open("edl_v009.json"))
FIN = EDL["fin_voz"]; TOTAL = round(FIN + 8.0, 3)   # cierre de 8 s (v014)
SG = {s["seg"]: s for s in EDL["segmentos"]}; S9 = {s["seg"]: s for s in E9["segmentos"]}
MEMES = [s for s in EDL["segmentos"] if s["toma"].startswith("MEME")]
SFX_LUFS, VOZ_DB, SFX_BUS_DB = -16.0, 3.0, -6.0
MUS_DESDE = 5.88
MUS_BAJO_VOZ = -12.0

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
tema = load(MUSICA)
SALTO_DE, SALTO_A = 28.75, 26.141            # v014: 4 pulsos atrás (0,6522 s cada uno) en el pulso tras el corte al cierre
k1 = int(SALTO_DE * SR); k0 = int(SALTO_A * SR); xf = int(0.03 * SR)
tramo = tema[int(MUS_DESDE * SR):k1].copy(); resto = tema[k0:].copy()
tramo[-xf:] = tramo[-xf:] * np.linspace(1, 0, xf) + resto[:xf] * np.linspace(0, 1, xf)
mus = np.concatenate([tramo, resto[xf:]])[:n]; mus = np.pad(mus, (0, n - len(mus)))
vz = voz[int(0.3 * SR):int(FIN * SR)]
mus *= db(kmed(vz) + MUS_BAJO_VOZ - kmed(mus[:int(FIN * SR)]))
env = np.where(t < FIN, 1.0, db(6.0))
for m in MEMES:
    env = np.where((t >= m["inicio"] - 0.06) & (t < m["inicio"] + m["duracion"] + 0.04), 0.0, env)
k = int(0.12 * SR); env = np.convolve(np.pad(env, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]
env *= np.clip(t / 0.05, 0, 1) * np.clip((TOTAL - t) / 0.8, 0, 1)
mus *= env

# ---- efectos (tiempo de montaje, archivo, ajuste dB)
c = [SG[k]["inicio"] for k in (2, 3, 4, 5)] + [FIN]   # cortes
s1, s3, s5 = SG[1]["inicio"], SG[3]["inicio"], SG[5]["inicio"]
EV = [(s1 + 1.227, "impacto", 0), (s1 + 1.483, "glitch_corto", -6),             # CAPO cae; DE CAPOS
      (s1 + 2.13, "tick", -9), (s1 + 2.25, "blip", -5),                          # «historia», libro
      (s1 + 3.06, "tick", -9), (s1 + 3.271, "golpe_zoom", -2),                   # «únete», golpe de zoom
      (s1 + 4.75, "tick", -8), (s1 + 5.23, "brillo", -7),                        # «exclusiva», estrella
      (c[0] - 0.24, "barrido_2", -1), (c[0] + 0.0, "golpe_zoom", -3),            # destello de salida; meme 1 entra de golpe
      (c[1] - 0.24, "barrido_3", -1),                                            # vuelve T2 (zoom que se asienta)
      (s3 + 0.1, "tick", -10), (s3 + 1.72, "impacto", -2), (s3 + 3.536, "golpe_zoom", -2),
      (s3 + 3.62, "tick", -10), (s3 + 5.858, "blip", -4), (s3 + 6.368, "impacto", -5),
      (c[2] - 0.24, "barrido_1", -1), (c[2] + 0.0, "golpe_zoom", -3),            # meme 2 entra de golpe
      (c[3] - 0.24, "barrido_2", -1),                                            # vuelve T3
      (s5 + 0.08, "brillo", -5), (s5 + 0.06, "tick", -9),                        # logo gira detrás de la cabeza
      (s5 + 2.828, "impacto", 0),                                                # EXCLUSIVOS con golpe de zoom
      (FIN - 0.95, "subida", -9), (FIN - 0.24, "barrido_3", -2), (FIN, "caida_sub", -2),
      (FIN + 0.05, "barrido_1", -4), (FIN + 0.1, "pop", -6), (FIN + 0.2, "brillo", -7),   # el logo entra girando
      (FIN + 0.9, "aire", -8), (FIN + 1.45, "golpe_zoom", -3),                            # vuela a su sitio y aterriza
      (FIN + 1.6, "destello", -9), (FIN + 4.6, "destello", -10)]                          # brillos en la tarjeta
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
json.dump({"efectos": log, "musica": str(MUSICA), "musica_desde_s": MUS_DESDE}, open(A / "efectos_v014.json", "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(EV), "efectos", TOTAL)
