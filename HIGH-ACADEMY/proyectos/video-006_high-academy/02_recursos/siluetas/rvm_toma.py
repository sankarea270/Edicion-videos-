"""Alfa de la presentadora sobre la toma completa a 1080×1920: python rvm_toma.py modelo toma a b → alfa/T{k}_{n:04d}.png"""
import sys,subprocess,numpy as np,cv2,onnxruntime as ort,pathlib
M,k,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); W,H=1080,1920; pathlib.Path("alfa").mkdir(exist_ok=True)
o=ort.SessionOptions(); o.intra_op_num_threads=2; s=ort.InferenceSession(M,o); r=[np.zeros((1,1,1,1),np.float32)]*4
i0=max(0,a-8); p=subprocess.Popen(["ffmpeg","-v","error","-threads","2","-ss",f"{i0/29.97:.4f}","-i",f"/home/user/Edicion-videos-/HIGH-ACADEMY/brutos/video-006/T{k}V6.MP4","-vf",f"scale={W}:{H}:flags=area","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
for n in range(i0,b):
    q=p.stdout.read(W*H*3)
    if len(q)<W*H*3: break
    im=np.frombuffer(q,np.uint8).reshape(H,W,3); fg,ph,*r=s.run(None,{"src":(im.astype(np.float32)/255).transpose(2,0,1)[None],"r1i":r[0],"r2i":r[1],"r3i":r[2],"r4i":r[3],"downsample_ratio":np.array([.375],np.float32)})
    if n>=a: cv2.imwrite(f"alfa/T{k}_{n:04d}.png",(ph[0,0]*255).astype(np.uint8))
print("ok",k,a,n)
