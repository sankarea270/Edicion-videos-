"""Siluetas de la presentadora (vídeo 6 v001) sobre los fotogramas ya reencuadrados de montar_v001.py: RobustVideoMatting (ONNX mobilenetv3), con el borde limpio del color del fondo.
Uso (desde video-006_material-v6): python3 02_recursos/siluetas/silueta_v001.py MODELO.onnx <trabajo> a b [alfa]     → 03_escenas/reel/assets/video/sil_aaaa.webm (VP9 con alfa); con 'alfa' → <trabajo>/alfa4/*.png"""
import sys, subprocess, pathlib, numpy as np, cv2, onnxruntime as ort
M, T, a, b = sys.argv[1], pathlib.Path(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); solo = "alfa" in sys.argv; W, H = 1080, 1920; y0 = 330; dr = .4
o = ort.SessionOptions(); o.intra_op_num_threads = 2; s = ort.InferenceSession(M, o); r = [np.zeros((1, 1, 1, 1), np.float32)] * 4; L = lambda f: cv2.imread(str(T / f"cam/{f:04d}.jpg"))
def red(im, r): fg, ph, *r = s.run(None, {"src": (im[y0:, :, ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None], "r1i": r[0], "r2i": r[1], "r3i": r[2], "r4i": r[3], "downsample_ratio": np.array([dr], np.float32)}); return fg[0].transpose(1, 2, 0)[..., ::-1] * 255, ph[0, 0], r
for f in range(min(b, a + 9) - 1, a, -1): _, _, r = red(L(f), r)
p = None if solo else subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "13", "-row-mt", "1", "-threads", "2", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", f"03_escenas/reel/assets/video/sil_{a:04d}.webm"], stdin=subprocess.PIPE)
for f in range(a, b):
    F = L(f); G, m, r = red(F, r); n, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); m = m * cv2.dilate((lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8), np.ones((11, 11), np.uint8)); q_ = np.clip((m - .12) / .82, 0, 1); al = np.zeros((H, W), np.uint8); al[y0:] = (q_ * 255).round().astype(np.uint8)
    if solo: cv2.imwrite(str(T / f"alfa4/{f:04d}.png"), al); continue
    z = F[y0:].astype(np.float32); d = cv2.erode((m > .97).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32); q = cv2.GaussianBlur(d, (0, 0), 8) + 1e-4; loc = cv2.GaussianBlur(z * d[..., None], (0, 0), 8) / q[..., None]; fg = G.astype(np.float32); t = np.clip((1 - q_) * 1.4, 0, 1)[..., None]
    fg = np.where((fg > loc) & (q[..., None] > .02), fg * (1 - t) + loc * t, fg); fg = np.where(q_[..., None] > .985, z, fg); rgb = F.copy(); rgb[y0:] = np.where(m[..., None] > 0, fg, z).clip(0, 255).astype(np.uint8); p.stdin.write(np.dstack([rgb, al]).tobytes())
if p: p.stdin.close(); assert p.wait() == 0
print("ok", a, b)
