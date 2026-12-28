"""Mezcla de audio del vídeo 3 para la v013 del vídeo: mezcla_v014 (cierre 2 s más largo: la música sigue y se funde al final; voz, música, efectos y niveles iguales). Historial: mezcla_v013 (voz +15 %: ganancia 1,15 ≈ +1,2 dB; todo lo demás igual que v012). Historial: v012 (0:03.4: «Infographic Swooshes» cambiado por «Swoosh Transition 1» al entrar la toma del dron). Historial: v011 (0:03.8: el boom «WooshAndBoom 2», que chocaba con el whoosh del corte, pasa a un pop limpio GarnaVutka 05). Historial: v010 (efectos al 67 % de v008 = −3.5 dB, «de 60 a 40»). Historial: v008 (efectos −5 dB más; música más presente: −7 dB bajo la voz, −3 dB en el cierre; obturadores en los acercamientos con destello). Historial: v007 (efectos −4 dB y música −3 dB respecto a v006; se quitan efectos amontonados en el mismo instante). Historial: v006 (+ clics, obturadores y máquina de escribir del usuario). Historial: v005 (música y riser de inicio del usuario). Historial: v004 (efectos de la carpeta Drive «SFX 1», sin repetir). Historial: v003 (basada en v002: voz + música (Mixkit) + efectos de sonido (Mixkit).

- Cada efecto se coloca alineando su PICO con el instante exacto (palabra de la transcripción o corte de toma),
  para que suene justo cuando aparece el texto o entra la toma.
- v003: los efectos son golpes cortos con mucho pico; en la v002 el limitador final los aplastaba y quedaban solo
  1–2 dB por encima de la voz. Ahora el bus de efectos se comprime aparte (más denso, sin picos) y se suma con ganancia.
- Música «Better Times are Coming» (Mixkit, id 173) con atenuación automática bajo la voz (sidechain) y subida en el cierre.
Uso (desde la carpeta del proyecto video-003_material-v3): python3 02_recursos/audio/mezcla_v002.py
Salida: 03_escenas/reel/assets/audio/mezcla_v002.wav (48 kHz estéreo)
"""
import subprocess, pathlib, json
import numpy as np

SR = 48000
A = pathlib.Path("02_recursos/audio")
OUT = pathlib.Path("03_escenas/reel/assets/audio/mezcla_v014.wav")
TOTAL = 29.0957 + 5.5


def load(path):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, 2).copy()


def db(x):
    return 10 ** (x / 20)


# Ganancia por familia (dB, con el pico de cada muestra normalizado a 0 dBFS)
G = {"whoosh": -3, "sweep": -4, "swoosh": -3, "accent": -4, "impact": -4, "pop": 4, "bubble": 0,
     "light": -3, "coins": 3, "moneybag": 1, "coins2": 3, "msg": 4, "tech": -5, "hit": -3, "riser": -5, "riser_ini": -3, "click": 6, "shutter": 7, "type": -2}
# v004: efectos de la carpeta Drive «SFX 1» del usuario (02_recursos/audio/drive_sfx/), un archivo DISTINTO por evento
# para que no se repita ninguno. Solo las monedas siguen siendo de Mixkit: en «SFX 1» no hay sonido de dinero.
# (instante en segundos del montaje, familia, archivo) — sincronizado con 01_transcripcion/palabras_montaje.json y el EDL
EV = [
    (0.89, "riser_ini", "usuario:Riser_1"), (0.89, "impact", "subbass_2_hybrid"), (1.19, "pop", "garna_pop_02"), (1.19, "coins2", "mixkit:2003"),
    (3.40, "sweep", "swoosh_transition_1"), (3.83, "pop", "garna_pop_05"),
    (4.5712, "whoosh", "woosh_2"), (5.26, "click", "usuario:mouse_click_1"), (5.79, "click", "usuario:mouse_click_2"), (6.30, "pop", "garna_pop_08"),
    (7.69, "accent", "infographic_shine"), (7.77, "pop", "infographic_pop"), (8.13, "pop", "infographic_digital_pops"),
    (9.29, "swoosh", "infographic_swish"), (9.29, "shutter", "usuario:shutter_6"), (9.48, "impact", "tittle_2"),
    (10.8442, "whoosh", "quickwhoosh_1"), (11.40, "bubble", "bant_clicks_7"), (11.43, "tech", "infographic_hitech"),
    (12.51, "light", "flash_light_4"), (12.98, "impact", "subbass_4_dark"), (13.30, "pop", "garna_pop_10"),
    (14.1475, "whoosh", "swoosh_transition_3"), (14.66, "sweep", "infographic_slide"), (14.70, "click", "usuario:bant_clicks_4"), (14.77, "click", "usuario:mouse_click_3"),
    (17.15, "whoosh", "paula_air_cut"),
    (19.4861, "whoosh", "woosh_5"), (20.71, "sweep", "paula_air_swhish"), (21.59, "impact", "wooshboom_8"), (21.97, "swoosh", "swoosh_transition_5"), (21.97, "shutter", "usuario:shutter_12"),
    (22.62, "click", "infographic_plops"), (22.84, "coins", "mixkit:1993"), (23.43, "coins2", "mixkit:2003"),
    (24.3243, "whoosh", "negativist_camtrans_3"), (25.50, "pop", "garna_pop_06"), (26.63, "pop", "infographic_pops"),
    (27.36, "impact", "tittle_4"), (27.86, "click", "usuario:mouse_click_5"), (28.00, "msg", "idea_pop_ding_1"), (28.12, "type", "usuario:typewriter_3_corte"),
    (29.0957, "riser", "glitchy_riser_1"), (29.30, "hit", "subbass_7_space"),
]
ONSET = {"type"}  # se colocan por su inicio, no por su pico
TAIL = {"type": 0.8, "hit": 3.0, "riser_ini": 1.5}  # segundos máximos tras el pico (colas largas de booms/whooshes recortadas con fundido)

SFX_BUS_DB = -3.5  # ganancia del bus de efectos tras la compresión
n = int(TOTAL * SR)
sfx = np.zeros((n, 2), np.float32)
cache = {}
for t, kind, fid in EV:
    g = G[kind]
    if fid not in cache:
        p = (A / "mixkit_sfx" / f"{fid[7:]}.mp3" if fid.startswith("mixkit:") else
             A / "usuario" / f"{fid[8:]}.wav" if fid.startswith("usuario:") else A / "drive_sfx" / f"{fid}.wav")
        x = load(p)
        env = np.abs(x).max(axis=1)
        pk = int(np.argmax(env))
        x = x / (env.max() + 1e-9)
        end = min(len(x), pk + int(TAIL.get(kind, 1.2) * SR))
        x = x[:end].copy()
        f = min(int(0.25 * SR), end - pk)
        x[end - f:] *= np.linspace(1, 0, f)[:, None]
        cache[fid] = (x, pk)
    x, peak = cache[fid]
    start = int(t * SR) - (0 if kind in ONSET else peak)
    a, b = max(0, start), min(n, start + len(x))
    sfx[a:b] += x[a - start:b - start] * db(g)

voz = np.zeros((n, 2), np.float32)
v = load("03_escenas/reel/assets/audio/voz.wav")
voz[:min(n, len(v))] = v[:n]

# v005: música de fondo enviada por el usuario (-6.5 LUFS); -5.8 dB para igualarla a la pista anterior (-12.3 LUFS)
mus = load(A / "usuario" / "musica_fondo_AUD-20261215-WA0031.mp3")[:n] * db(-5.8)
mus = np.pad(mus, ((0, n - len(mus)), (0, 0)))
# Envolvente de la música: fundido de entrada, cama baja bajo la voz con atenuación por sidechain, subida en el cierre, fundido de salida
tt = np.arange(n) / SR
base = np.where(tt < 29.0957, db(-7), db(-3)).astype(np.float32)
base *= np.clip(tt / 0.6, 0, 1)
base *= np.clip((TOTAL - tt) / 1.2, 0, 1)
# sidechain: −6 dB extra mientras hay voz (envolvente suavizada de 120 ms)
ve = np.abs(voz).max(axis=1)
k = int(0.12 * SR)
ve = np.convolve(ve, np.ones(k) / k, mode="same")
duck = np.where(ve > 0.02, db(-4), 1.0).astype(np.float32)
duck = np.convolve(duck, np.ones(k) / k, mode="same")
mus *= (base * duck)[:, None]

# Bus de efectos: compresión rápida y fuerte para quitarles el pico y darles cuerpo
b = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                    "-af", "acompressor=threshold=0.05:ratio=8:attack=0.5:release=60:makeup=4,alimiter=limit=0.7:attack=1:release=40:level=false",
                    "-f", "f32le", "-"], input=sfx.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
sfx = np.frombuffer(b, np.float32).reshape(-1, 2)[:n]
sfx = np.pad(sfx, ((0, n - len(sfx)), (0, 0))) * db(SFX_BUS_DB)
VOZ_GAIN = 1.15  # +15 % de volumen de voz (pedido del usuario); la atenuación de la música sigue igual
mix = voz * VOZ_GAIN + mus + sfx
mix[:int(0.03 * SR)] *= np.linspace(0, 1, int(0.03 * SR))[:, None]  # el riser de inicio empieza a mitad: fundido de 30 ms
raw = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-",
                      "-af", "volume=2dB,alimiter=limit=0.8:attack=2:release=50:level=false,volume=-1.5dB,aresample=192000,alimiter=limit=0.84:attack=0.1:release=30:level=false,aresample=48000",
                      "-ar", str(SR), "-c:a", "pcm_s16le", str(OUT)], input=mix.astype(np.float32).tobytes(), check=True)
print("ok", OUT, round(TOTAL, 3), "s,", len(EV), "efectos")
json.dump([{"t": t, "tipo": k, "archivo": f} for t, k, f in EV], open(A / "efectos_v014.json", "w"), indent=1, ensure_ascii=False)
