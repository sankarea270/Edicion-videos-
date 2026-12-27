"""Aura en blanco y negro (v008): la toma sigue en color y solo el aura va en blanco y negro. Es una llama calculada con un fluido (velocidad sin divergencia, empuje del calor, remolinos y expansión),
que nace del contorno del profesor y sube: blanca junto al cuerpo, gris al enfriarse y negra en las lenguas de fuera (la pizarra es blanca: solo blanca no se vería).
Se enciende durante el cambio de plano (12 fotogramas de pre_17) y sigue sin corte en la escena 17 (30 fotogramas). En IMP (cuando el dedo llega) da un golpe.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/aura_v008.py [vista previa.jpg]
  → assets/video/pre_17_aura.mp4 (cambio de plano ya compuesto) · aura8_p17b.webm (detrás de él, con transparencia) · luz8_p17b.webm (luz en su borde, delante)"""
import subprocess, sys, pathlib
import numpy as np, cv2
from scipy import fft as F
V = pathlib.Path("03_escenas/reel/assets/video"); PRE, NF, SUB, IMP = 12, 30, 8, 10; GW, GH, W, H = 324, 576, 864, 1536; Z = W / GW
def lee(f, vf, pix, ch, w, h, dec=()): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *dec, "-i", str(V / f), "-vf", f"{vf}scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", pix, "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, h, w, ch)
al = lee("p17b_C0644_silueta.webm", "alphaextract,", "gray", 1, W, H, ("-c:v", "libvpx-vp9"))[:NF, :, :, 0].astype(np.float32) / 255
gp, ga = lee("pre_17.mp4", "", "gray", 1, W, H)[..., 0], lee("p17b_C0644.mp4", "", "gray", 1, W, H)[0, :, :, 0]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); Y, X = np.mgrid[0:GH, 0:GW].astype(np.float32); gr = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
# silueta de los fotogramas del cambio de plano: la del primero de la escena, llevada con el movimiento real de la imagen
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); ap = []
for g in gp: fl = dis.calc(g, ga, None); ap.append(cv2.remap(al[0], xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_LINEAR))
M = np.concatenate([np.array(ap), al]); N = len(M)
rng = np.random.default_rng(11); ENFRIA, HUMO = .87, .875      # calor que conserva cada fotograma
def campo(w, h, s): a = gr(np.pad(rng.standard_normal((h, w)).astype(np.float32), 80, mode="wrap"), s)[80:-80, 80:-80]; return a / a.std()
R = [campo(GW, GH, s) for s in (34, 15, 7)]; R2 = [campo(GW, GH, s) for s in (34, 15, 7)]; RF = [campo(W, H, s) for s in (30, 12, 5)]; rueda = lambda a, dx, dy: np.roll(a, (int(round(dy)), int(round(dx))), (0, 1))
adv = lambda a, mx, my, k=cv2.INTER_LINEAR: cv2.remap(a, mx, my, k, borderMode=cv2.BORDER_REPLICATE)      # lo que hay en el borde sigue llegando desde fuera del cuadro
kx, ky = np.pi * np.arange(GW) / GW, np.pi * np.arange(GH) / GH; LAP = (2 * np.cos(kx) - 2)[None] + (2 * np.cos(ky) - 2)[:, None]; LAP[0, 0] = 1
def proyecta(u, v, obj):      # quita la divergencia salvo la pedida (la expansión del calor)
    d = np.zeros_like(u); d[:, 1:-1] += (u[:, 2:] - u[:, :-2]) / 2; d[1:-1] += (v[2:] - v[:-2]) / 2
    q = F.dctn(d - obj, type=2, workers=3) / LAP; q[0, 0] = 0; p = F.idctn(q, type=2, workers=3).astype(np.float32)
    u[:, 1:-1] -= (p[:, 2:] - p[:, :-2]) / 2; v[1:-1] -= (p[2:] - p[:-2]) / 2; return u, v
def base(mg):      # aire que ya sube alrededor de él y se abre hacia los lados: sin él, el calor hace hongos en vez de lenguas
    a, b = gr(mg, 26), gr(mg, 9); gx = cv2.Sobel(a, cv2.CV_32F, 1, 0, ksize=3) * 26 + cv2.Sobel(b, cv2.CV_32F, 1, 0, ksize=3) * 9; f = mg > .5; ct = float(np.argmax(f.any(1))); cx = float(X[int(ct) + 6:int(ct) + 26][f[int(ct) + 6:int(ct) + 26]].mean())      # coronilla y eje de la cabeza
    cen = np.exp(-((X - cx) / 62) ** 2); arriba = np.clip((ct + 34 - Y) / 46, 0, 1); ux = -gx * 4.6 * ABRE * (1 - .8 * arriba * cen) - np.clip(X - cx, -60, 60) * .085 * arriba      # por encima de él la llama se cierra en punta
    return ux, -(SUBE + 2.2 * np.clip(a * 1.6, 0, 1) + 3.4 * cen * np.clip((ct + 70 - Y) / 60, 0, 1))
SUBE, ABRE = 9.8, .40; h = 1 / SUB; CAPAS = []; T = np.zeros((H, W), np.float32); HU = T.copy(); u, v = (a.astype(np.float32) for a in base(cv2.resize(M[0], (GW, GH), interpolation=cv2.INTER_AREA)))
alto = np.clip(1.22 - yy / H * .55, .62, 1.12)
for k in range(N):
    m = M[k]; mg = cv2.resize(m, (GW, GH), interpolation=cv2.INTER_AREA); bu, bv = base(mg)
    ent = np.clip((k - 1) / 9, 0, 1) ** 1.2; q0 = k - PRE - IMP; golpe = float(np.exp(-q0 / 5)) * min(1, (q0 + 2) / 3) if q0 > -2 else 0; fza = ent * (1 + .30 * golpe)
    anillo = gr(np.clip(cv2.dilate(m, np.ones((27, 27))) - cv2.erode(m, np.ones((31, 31))), 0, 1), 7)
    ancho = gr(cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (57, 57))), 13)      # el humo sale de todo él, no solo del borde: así es continuo por encima de la cabeza
    for s in range(SUB):
        q = k + s * h; mx, my = X - u * h, Y - v * h; u, v = adv(u, mx, my), adv(v, mx, my); Tg = cv2.resize(T, (GW, GH), interpolation=cv2.INTER_AREA)
        rel = 1 - .72 ** h; u += (bu * (1 + .5 * golpe) - u) * rel; v += (bv * (1 + .35 * golpe) - v) * rel - .85 * Tg * h
        # aire revuelto en tres tamaños que viaja hacia arriba con la llama (rotacional de un ruido que cambia con el tiempo)
        psi = 24 * (rueda(R[0], q * .4, -q * 6.0) * np.cos(q * .10) + rueda(R2[0], -q * .5, -q * 6.6) * np.sin(q * .10)) + 9.5 * (rueda(R[1], q * .7, -q * 7.6) * np.cos(q * .16) + rueda(R2[1], -q * .7, -q * 8.2) * np.sin(q * .16)) + 1.6 * rueda(R[2], q * .5, -q * 8.6)
        u += np.gradient(psi, axis=0) * 1.25 * h; v -= np.gradient(psi, axis=1) * 1.25 * h
        du, dv = proyecta((u - bu).astype(np.float32), (v - bv).astype(np.float32), .05 * cv2.resize(anillo, (GW, GH), interpolation=cv2.INTER_AREA) * fza); u, v = (bu + du).astype(np.float32), (bv + dv).astype(np.float32)      # solo se corrige lo revuelto: el aire que sube sale libre por arriba
        U, Vv = cv2.resize(u, (W, H), interpolation=cv2.INTER_CUBIC) * Z, cv2.resize(v, (W, H), interpolation=cv2.INTER_CUBIC) * Z
        ax, ay = xx - U * h, yy - Vv * h; T = gr(np.clip(adv(T, ax, ay, cv2.INTER_CUBIC), 0, 2), .45); T = np.maximum(T * ENFRIA ** h - .012 * h, 0); HU = gr(np.clip(adv(HU, ax, ay), 0, 2), .5); HU = np.maximum(HU * HUMO ** h - .010 * h, 0)
        n0, n1 = rueda(RF[0], q * 1.6, -q * 1.2), rueda(RF[1], -q * 1.3, q * .8)      # nacen casi quietos en el contorno: la corriente los estira en hilos largos
        lengua = np.clip(.40 + .52 * n0 + .56 * n1, 0, 1.5); m0, m1 = rueda(RF[0], q * 1.2, -q * 9), rueda(RF[1], -q * 1.5, -q * 13); T += (np.maximum(T, anillo * lengua * alto * fza) - T) * (1 - .55 ** (4 * h))
        HU += (np.maximum(HU, ancho * np.clip(.84 + .34 * m0 + .22 * m1, .25, 1.35) * alto * fza) - HU) * (1 - .55 ** (4 * h))
    CAPAS.append((T.copy(), HU.copy()))
S1 = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def pinta(c, m, k):      # → (gris 0..1, opacidad) detrás de él, y luz de borde delante: humo negro continuo y, dentro, hilos de fuego blanco que siguen la corriente
    T, HU = c; ent = np.clip((k - 1) / 8, 0, 1); hu = gr(HU, 1.2); a = S1(hu, .05, .40) * .97; t = gr(T, .8)
    hilo = S1(t - gr(t, 9), .035, .30) * S1(t, .10, .40); hilo = np.clip(hilo + .7 * gr(hilo, 5) + .45 * gr(hilo, 16), 0, 1); vol = .07 * S1(hu, .35, 1.0) + .30 * S1(gr(t, 5), .22, .95)      # hilos con su resplandor; vol = el humo no es negro plano
    cerca = np.clip(gr(m, 5) * 1.5 - .1, 0, 1) * ent * .85; gris = 1 - (1 - .015 - vol) * (1 - hilo * .97) * (1 - cerca); a = np.maximum(a, hilo * S1(t, .10, .3)) * np.clip((yy + 60) / 130, 0, 1)
    d = np.clip(m - gr(m, 9), 0, 1) * m; return gris, a, np.clip(d * 1.25 * ent, 0, .62)
def sale(f, w, h, pix, extra): return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{w}x{h}", "-r", "30", "-i", "-", *extra, str(V / f)], stdin=subprocess.PIPE)
VP9 = ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "12", "-row-mt", "1", "-cpu-used", "3", "-auto-alt-ref", "0", "-g", "15"]
FW, FH = 1296, 2304; fp = lee("pre_17.mp4", "", "bgr24", 3, FW, FH); gde = lambda a: cv2.resize(a, (FW, FH), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]
o1, o2 = sale("aura8_p17b.webm", W, H, "bgra", VP9), sale("luz8_p17b.webm", W, H, "bgra", VP9)
o3 = sale("pre_17_aura.mp4", FW, FH, "bgr24", ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "slow", "-crf", "10", "-g", "6", "-bf", "0", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"])
u8 = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
for k in range(N):
    g, a, lz = pinta(CAPAS[k], M[k], k)
    if k < PRE: f = fp[k].astype(np.float32) / 255; A, G, L, mm = gde(a), gde(g), gde(lz), gde(M[k]); c = f * (1 - A) + G * A; c = c * (1 - mm) + f * mm; c = c * (1 - L) + L; o3.stdin.write(u8(c).tobytes())
    else: o1.stdin.write(np.dstack([u8(g)] * 3 + [u8(a)]).tobytes()); o2.stdin.write(np.dstack([np.full((H, W), 255, np.uint8)] * 3 + [u8(lz)]).tobytes())
for o in (o1, o2, o3): o.stdin.close(); o.wait()
if len(sys.argv) > 1:
    fs = np.concatenate([lee("pre_17.mp4", "", "bgr24", 3, W, H), lee("p17b_C0644.mp4", "", "bgr24", 3, W, H)[:NF]]).astype(np.float32) / 255; im = []
    for k in [4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 39]:
        g, a, lz = pinta(CAPAS[k], M[k], k); f = fs[k]; m = M[k][..., None]; c = f * (1 - a[..., None]) + (g * a)[..., None]; c = c * (1 - m) + f * m; c = c * (1 - lz[..., None]) + lz[..., None]; c = cv2.resize(u8(c), (360, 640), interpolation=cv2.INTER_AREA); cv2.putText(c, str(k - PRE), (6, 24), 0, .7, (0, 0, 255), 2); im.append(c)
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(im[i:i + 6]) for i in range(0, 18, 6)]))
print("ok", N, "calor máx", round(float(CAPAS[-1][0].max()), 2), "vel", round(float(np.abs(v).max()), 1))
