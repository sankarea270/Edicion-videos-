"""Siluetas finas del presentador (v003): RobustVideoMatting (red pensada para vídeo: borde estable entre fotogramas y pelo con detalle), modelo ONNX mobilenetv3.
El borde se limpia del color del fondo tomando el tono del interior más cercano. Uso (desde video-004_material-v4): python3 02_recursos/siluetas/silueta_v003.py MODELO.onnx 1 [2 3 6]
Salida: 03_escenas/reel/assets/video/TN_sil.webm (VP9 con alfa, mismo tamaño y fotogramas que TN.mp4)."""
import sys, subprocess, numpy as np, cv2, onnxruntime as ort
B = "03_escenas/reel/assets/video/"; Z = {1: ((240, 420, 600, 1500), .6), 2: ((330, 840, 990, 2040), .4), 3: ((60, 330, 960, 1590), .45), 5: ((0, 300, 1080, 1620), .4), 6: ((0, 120, 1080, 1800), .4)}
o = ort.SessionOptions(); o.intra_op_num_threads = 2; s = ort.InferenceSession(sys.argv[1], o)
for k in map(int, sys.argv[2:]):
    c = cv2.VideoCapture(f"{B}T{k}.mp4"); W, H, N = (int(c.get(q)) for q in (3, 4, 7)); (x, y, w, h), dr = Z[k]; r = [np.zeros((1, 1, 1, 1), np.float32)] * 4
    def red(im, r):
        fg, ph, *r = s.run(None, {"src": (im[y:y + h, x:x + w][..., ::-1].astype(np.float32) / 255).transpose(2, 0, 1)[None], "r1i": r[0], "r2i": r[1], "r3i": r[2], "r4i": r[3], "downsample_ratio": np.array([dr], np.float32)}); return fg[0].transpose(1, 2, 0)[..., ::-1] * 255, ph[0, 0], r
    ini = [c.read()[1] for _ in range(15)]
    for im in ini[:0:-1]: _, _, r = red(im, r)      # arranque con fotogramas en espejo: la memoria de la red ya está asentada en el primero
    c.release(); c = cv2.VideoCapture(f"{B}T{k}.mp4"); del ini
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "14", "-row-mt", "1", "-threads", "2", "-cpu-used", "4", "-auto-alt-ref", "0", "-g", "15",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", f"{B}T{k}_sil.webm"], stdin=subprocess.PIPE)
    for i in range(N):
        F = c.read()[1]; G, m, r = red(F, r); n, lab, st, _ = cv2.connectedComponentsWithStats((m > .3).astype(np.uint8)); m = m * cv2.dilate((lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8), np.ones((11, 11), np.uint8)); a = np.clip((m - .12) / .82, 0, 1)
        z = F[y:y + h, x:x + w].astype(np.float32); d = cv2.erode((m > .97).astype(np.uint8), np.ones((3, 3), np.uint8)).astype(np.float32); q = cv2.GaussianBlur(d, (0, 0), 8) + 1e-4; loc = cv2.GaussianBlur(z * d[..., None], (0, 0), 8) / q[..., None]
        fg = G.astype(np.float32); t = np.clip((1 - a) * 1.4, 0, 1)[..., None]; fg = np.where((fg > loc) & (q[..., None] > .02), fg * (1 - t) + loc * t, fg); fg = np.where(a[..., None] > .985, z, fg)
        rgb = F.copy(); rgb[y:y + h, x:x + w] = np.where(m[..., None] > 0, fg, z).clip(0, 255).astype(np.uint8); al = np.zeros((H, W), np.uint8); al[y:y + h, x:x + w] = (a * 255).round().astype(np.uint8); p.stdin.write(np.dstack([rgb, al]).tobytes())
    p.stdin.close(); assert p.wait() == 0; print("ok", k, N, flush=True)
