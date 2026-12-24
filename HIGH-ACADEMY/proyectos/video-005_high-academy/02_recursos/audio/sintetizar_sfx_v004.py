"""Efectos nuevos del vídeo 5, v004, afinados a la música (sol mayor, 34 centésimas por debajo de 440): cambios de plano suaves, paneo, vuelo de birretes,
pincel, polvo y el sonido del cierre (aire que junta las piezas, acorde del logo, subida y cuatro notas de piano de fieltro para los textos).
Los demás siguen en sfx_v003. Uso (desde la carpeta del proyecto): python3 02_recursos/audio/sintetizar_sfx_v004.py"""
import numpy as np, subprocess, pathlib
from scipy.signal import butter, sosfilt
SR = 48000; O = pathlib.Path("02_recursos/audio/sfx_v004"); O.mkdir(exist_ok=True); rng = np.random.default_rng(11); AF = 100 / 102
t_ = lambda d: np.arange(int(d * SR)) / SR
R = lambda d: rng.standard_normal(int(d * SR))
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)
def barrido(d, f0, f1, an=1.0, forma=lambda e: e):
    """Aire filtrado cuyo color se desplaza de f0 a f1 (bancos de banda estrecha que se cruzan)."""
    t = t_(d); e = forma(t / d); c = np.geomspace(150, 9000, 22); x = np.zeros(len(t)); f = f0 * (f1 / f0) ** e
    for k in c: x += bp(R(d), k / 1.25, k * 1.25) / np.sqrt(k) * np.exp(-(np.log2(f / k) / an) ** 2)
    return x / np.max(np.abs(x))
def sala(x, d=1.4, mix=.3, lo=250, hi=5200, cae=4.2):
    n = int(d * SR); ir = bp(rng.standard_normal(n) * np.exp(-np.arange(n) / SR * cae) * np.minimum(1, np.arange(n) / (.012 * SR)), lo, hi); L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); y /= np.max(np.abs(y)) + 1e-9; z = np.zeros(L); z[:len(x)] = x / np.max(np.abs(x)); return z + mix * y
def pon(x, t0, y): i = int(t0 * SR); y = y[:len(x) - i]; x[i:i + len(y)] += y; return x
def guarda(n, x, fin=.03):
    x = x / np.max(np.abs(x)) * .9; k = int(fin * SR); x[-k:] *= np.linspace(1, 0, k) ** 1.5; x[:96] *= np.linspace(0, 1, 96)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-c:a", "pcm_s16le", str(O / f"{n}.wav")], input=x.astype(np.float32).tobytes(), check=True)
def fieltro(f, d=1.8, dur=1.0):
    """Piano de fieltro: armónicos algo inarmónicos que se apagan antes cuanto más agudos, ataque blando y un roce de martillo."""
    t = t_(d); x = sum(np.sin(2 * np.pi * f * m * np.sqrt(1 + .0004 * m * m) * t) * a * np.exp(-t * (1.7 + 1.5 * m) / dur) for m, a in ((1, 1), (2, .42), (3, .16), (4, .07), (5, .03)))
    return x * np.minimum(1, t / .007) + .05 * bp(R(d), 300, 1800) * np.exp(-t * 60)
def cristal(f, d=1.6): t = t_(d); return (np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 9)) * np.exp(-t * 3.2) * np.minimum(1, t / .003)
G2, D3, G3, B3, D4, G4, A4, B4, D5, G5, B5, D6, G6, B6 = (AF * f for f in (97.999, 146.83, 195.998, 246.94, 293.665, 391.995, 440, 493.883, 587.33, 783.99, 987.77, 1174.66, 1567.98, 1975.53))
campana = lambda d, p=2.0, c=.5: np.sin(np.pi * np.clip(t_(d) / d, 0, 1) ** (np.log(.5) / np.log(c))) ** p
guarda("paso", sala(barrido(.62, 380, 1900, .9, lambda e: np.sin(np.pi * e) ** .8) * campana(.62, 1.8, .5), .5, .16))
guarda("paneo", sala(barrido(.80, 240, 1500, 1.0, lambda e: np.sin(np.pi * e)) * campana(.80, 2.2, .5), .6, .2))
x = np.zeros(int(.75 * SR))      # birretes: aire de lanzamiento y tres aleteos de tela
pon(x, 0, barrido(.42, 500, 2600, .8, lambda e: e ** .6) * campana(.42, 1.6, .35))
for k, (t0, a) in enumerate(((.16, .5), (.27, .38), (.40, .26))): pon(x, t0, a * bp(R(.07), 500, 2600) * campana(.07, 1.2, .3))
guarda("vuelo", sala(x, .5, .18))
e = t_(.26) / .26; guarda("trazo", bp(R(.26), 1300, 5200) * np.sin(np.pi * e ** .8) ** .9 * (1 + .25 * np.sin(2 * np.pi * 47 * t_(.26))) + .5 * bp(R(.26), 350, 1100) * np.sin(np.pi * e) ** 2)
guarda("polvo", sala(barrido(.55, 3200, 900, .9) * campana(.55, 1.5, .25), .6, .22))
# cierre · las piezas del logo se juntan: aire que sube y se cierra, con un brillo de cristal que llega con cada pieza
d = .62; x = .8 * barrido(d, 320, 3600, .9, lambda e: e ** 1.4) * (t_(d) / d) ** 2.0 * np.minimum(1, (d - t_(d)) / .06); x = np.pad(x, (0, int(.7 * SR)))
for k, f in enumerate((D5, G5, B5, D6, G5, D6, G6, B6)): pon(x, .16 + .052 * k, (.10 + .022 * k) * cristal(f, .9))
guarda("junta", sala(x, 1.0, .3))
# cierre · acorde del logo: grave redondo, sol mayor de fieltro arpegiado con soltura y cristales que se quedan en el aire
x = np.zeros(int(3.6 * SR)); t = t_(1.6); pon(x, 0, .95 * np.sin(2 * np.pi * np.cumsum(49 * AF + 34 * np.exp(-t * 16)) / SR) * np.exp(-t * 2.8) * np.minimum(1, t / .008))
for k, (f, a) in enumerate(((G2, .55), (D3, .42), (G3, .60), (B3, .46), (D4, .52), (G4, .60), (B4, .46))): pon(x, .013 * k + .002 * k * k, a * fieltro(f, 3.2, 1.9))
for k, (f, a) in enumerate(((G5, .26), (B5, .22), (D6, .24), (G6, .17), (B6, .10))): pon(x, .10 + .085 * k, a * cristal(f, 2.2))
pon(x, 0, .10 * barrido(1.6, 5200, 1700, .8) * np.exp(-t_(1.6) * 2.6)); guarda("logo", sala(x, 2.4, .42, 220, 6000, 2.4), .5)
guarda("sube", sala(barrido(1.0, 420, 1700, .8, lambda e: np.sin(np.pi * e * .62)) * campana(1.0, 1.7, .45), .8, .25))
for k, f in enumerate((D5, G5, B5, D6), 1): guarda(f"tecla_{k}", sala(fieltro(f, 1.6, 1.3) + .22 * cristal(2 * f, 1.6), 1.4, .30, 250, 5000, 3.0), .2)
print("ok", sorted(p.stem for p in O.glob("*.wav")))
