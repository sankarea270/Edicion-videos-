"""Amplía la panorámica ×4 con Real-ESRGAN general (por baldosas) y la deja en 6144×3072, con un poco del original para no inventar textura."""
import numpy as np, cv2, onnxruntime as ort, sys, time
s = ort.InferenceSession(sys.argv[1], providers=["CPUExecutionProvider"]); print([(i.name, i.shape) for i in s.get_inputs()], flush=True)
I = cv2.imread(sys.argv[2]); H, W = I.shape[:2]; P = 16; T = 256; J = np.concatenate([I[:, -P:], I, I[:, :P]], 1); J = cv2.copyMakeBorder(J, P, P, 0, 0, cv2.BORDER_REFLECT); O = np.zeros((H * 4, W * 4, 3), np.float32); t = time.time()
for y in range(0, H, T):
    for x in range(0, W, T):
        b = J[y:y + T + 2 * P, x:x + T + 2 * P][..., ::-1].astype(np.float32) / 255; o = s.run(None, {s.get_inputs()[0].name: b.transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)[..., ::-1]; h, w = min(T, H - y), min(T, W - x); O[y * 4:(y + h) * 4, x * 4:(x + w) * 4] = o[P * 4:(P + h) * 4, P * 4:(P + w) * 4]
    print(y, round(time.time() - t, 1), flush=True)
O = np.clip(O * 255, 0, 255) * .85 + .15 * cv2.resize(I, (W * 4, H * 4), interpolation=cv2.INTER_CUBIC); cv2.imwrite(sys.argv[3], cv2.resize(O.astype(np.uint8), (6144, 3072), interpolation=cv2.INTER_AREA))
