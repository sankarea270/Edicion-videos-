"""Aura v010 con humo real filmado (Mixkit 50951): humo negro transparente y, por dentro, hilos de seda blanca sobre una sombra suave.
Pedido: «aura la 1 y 2» (seda blanca + humo negro). En blanco y negro; la toma sigue en color y el humo va siempre detrás del profesor, sin pico sobre la cabeza.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/aura_v010.py [vista previa.jpg]
  → assets/video/pre_17_aura10.mp4 (cambio de plano ya compuesto) · aura10_p17b.webm (detrás) · luz10_p17b.webm (luz en su borde, delante)"""
import subprocess, sys, pathlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
cv2.setNumThreads(1); V = pathlib.Path("03_escenas/reel/assets/video"); HU = "02_recursos/broll/mixkit-50951_1080.mp4"; PRE, NF, IMP = 12, 30, 10; W, H = 864, 1536; N = PRE + NF
def ff(f, vf, pix, ch, w, h, ent=(), sal=()): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", *ent, "-i", str(f), "-vf", f"{vf}scale={w}:{h}:flags=area", *sal, "-f", "rawvideo", "-pix_fmt", pix, "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, h, w, ch)
al = ff(V / "p17b_C0644_silueta.webm", "alphaextract,", "gray", 1, W, H, ("-c:v", "libvpx-vp9"))[:NF, :, :, 0].astype(np.float32) / 255
gp, ga = ff(V / "pre_17.mp4", "", "gray", 1, W, H)[..., 0], ff(V / "p17b_C0644.mp4", "", "gray", 1, W, H)[0, :, :, 0]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); gr = lambda a, s: cv2.GaussianBlur(a, (0, 0), s); S1 = lambda x, a, b: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); ap = []      # silueta durante el cambio de plano: la del primer fotograma llevada con el movimiento de la imagen
for g in gp: fl = dis.calc(g, ga, None); ap.append(cv2.remap(al[0], xx + fl[..., 0], yy + fl[..., 1], cv2.INTER_LINEAR))
M = np.concatenate([np.array(ap), al]); assert len(M) == N
# humo a 0,8 de su velocidad e interpolado a 30 fotogramas: se mueve vivo pero sin nervios
humo = lambda ss, vf, v: ff(HU, f"{vf},setpts={1 / v}*PTS,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1,", "gray", 1, W, H, ("-ss", str(ss)), ("-frames:v", str(N)))[..., 0].astype(np.float32) / 255
HA, HB = humo(8.45, "transpose=1,vflip,hqdn3d=6:5:8:8", .8), humo(.85, "transpose=1,vflip,hflip,hqdn3d=6:5:8:8", .8)
ENT = lambda k: float(1 - (1 - np.clip((k - .5) / 11, 0, 1)) ** 2.2); GOLPE = lambda k: float(np.exp(-max(k - PRE - IMP, 0) / 7) * np.clip((k - PRE - IMP + 3) / 3, 0, 1))
def uno(k):
    m = M[k]; d = gr(cv2.distanceTransform((m < .5).astype(np.uint8), cv2.DIST_L2, 5), 5); f = int(np.argmax((m > .5).any(1))); fx = float(xx[f + 16:f + 70][m[f + 16:f + 70] > .5].mean()); hy = f + 120
    red = np.hypot(xx - fx, (yy - hy) * .92) - 100; dr = np.where(yy < hy, d + (np.maximum(red, d) - d) * np.clip((hy - yy) / 60, 0, 1), d)      # por encima de la cabeza, la distancia se mide en redondo: así no hace pico
    e, g = ENT(k), GOLPE(k); al1 = (.45 + .55 * e) * (1 + .10 * g); sube = k * 2.2; zoom = 1 + .0035 * k      # el humo nace pegado a él, se abre y no deja de subir
    mv = lambda a, s: cv2.warpAffine(a, np.float32([[zoom, 0, W / 2 * (1 - zoom)], [0, zoom, H * .6 * (1 - zoom) - sube * s]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a, b = np.clip((mv(HA[k], 1) - .09) / .75, 0, 1), np.clip((mv(HB[k], 1.4) - .09) / .75, 0, 1); hn = gr(1 - (1 - a) * (1 - .75 * b), 1.6); hb = 1 - (1 - .95 * b) * (1 - .45 * a)
    sombra = .70 * np.exp(-(dr / (150 * al1)) ** 1.7); negro = .90 * S1(hn, .03, .80) * S1(hn * .75 + .40 - dr / (205 * al1), 0, .72)
    hilos = np.clip((hb - gr(hb, 26)) * 1.9 + .78 * hb ** 1.25 - .04, 0, 1); seda = np.clip(hilos * (1 + .25 * g), 0, 1) * np.clip(1 - dr / (265 * al1), 0, 1) ** .7; luz = (.34 + .16 * g) * np.exp(-d / 12)
    bl = 1 - (1 - seda * .86) * (1 - luz); osc = 1 - (1 - sombra) * (1 - negro); wl = bl * .90; op = 1 - (1 - osc) * (1 - wl); gris = np.clip((wl * .99 + .03 * (op - wl)) / np.maximum(op, .05), 0, 1)
    op = np.clip(op * min(1, e * 1.25), 0, .97) * np.clip((yy + 40) / 150, 0, 1); borde = np.clip((m - gr(m, 5)) * m * (.95 + .4 * g) * e, 0, .7); return gris, op, borde
with ThreadPoolExecutor(4) as ex: OUT = list(ex.map(uno, range(N)))
def sale(f, w, h, pix, extra): return subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", pix, "-s", f"{w}x{h}", "-r", "30", "-i", "-", *extra, str(V / f)], stdin=subprocess.PIPE)
VP9 = ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "10", "-row-mt", "1", "-cpu-used", "3", "-auto-alt-ref", "0", "-g", "15"]; FW, FH = 1296, 2304; fp = ff(V / "pre_17.mp4", "", "bgr24", 3, FW, FH); gde = lambda a: cv2.resize(a, (FW, FH), interpolation=cv2.INTER_CUBIC).clip(0, 1)[..., None]; u8 = lambda a: (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)
o1, o2 = sale("aura10_p17b.webm", W, H, "bgra", VP9), sale("luz10_p17b.webm", W, H, "bgra", VP9); o3 = sale("pre_17_aura10.mp4", FW, FH, "bgr24", ["-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "10", "-g", "6", "-bf", "0", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart"])
for k in range(N):
    g, a, lz = OUT[k]
    if k < PRE: f = fp[k].astype(np.float32) / 255; A, G1, L, mm = gde(a), gde(g), gde(lz), gde(M[k]); c = f * (1 - A) + G1 * A; c = c * (1 - mm) + f * mm; c = c * (1 - L) + L; o3.stdin.write(u8(c).tobytes())
    else: o1.stdin.write(np.dstack([u8(g)] * 3 + [u8(a)]).tobytes()); o2.stdin.write(np.dstack([np.full((H, W), 255, np.uint8)] * 3 + [u8(lz)]).tobytes())
for o in (o1, o2, o3): o.stdin.close(); o.wait()
if len(sys.argv) > 1:
    fs = np.concatenate([ff(V / "pre_17.mp4", "", "bgr24", 3, W, H), ff(V / "p17b_C0644.mp4", "", "bgr24", 3, W, H)[:NF]]).astype(np.float32) / 255; im = []
    for k in (3, 6, 9, 12, 15, 18, 22, 26, 30, 36):
        g, a, lz = OUT[k]; f = fs[k]; m = M[k][..., None]; c = f * (1 - a[..., None]) + (g * a)[..., None]; c = c * (1 - m) + f * m; c = c * (1 - lz[..., None]) + lz[..., None]; im.append(cv2.resize(u8(c), (432, 768), interpolation=cv2.INTER_AREA))
    cv2.imwrite(sys.argv[1], np.vstack([np.hstack(im[:5]), np.hstack(im[5:])]))
print("ok", N)
