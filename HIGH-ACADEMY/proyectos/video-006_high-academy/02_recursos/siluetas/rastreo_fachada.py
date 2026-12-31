"""Fachada en T1: homografía de cada fotograma con el de referencia (120). Guarda H1[n]: referencia → fotograma n (1080×1920)."""
import subprocess,numpy as np,cv2
W,Hh=1080,1920; REF=120; cv2.setNumThreads(2); clahe=cv2.createCLAHE(3,(8,8)); F=[]
p=subprocess.Popen(["ffmpeg","-v","error","-threads","2","-i","/home/user/Edicion-videos-/HIGH-ACADEMY/brutos/video-006/T1V6.MP4","-vf",f"scale={W}:{Hh}:flags=area","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
while True:
    b=p.stdout.read(W*Hh)
    if len(b)<W*Hh: break
    F.append(clahe.apply(np.frombuffer(b,np.uint8).reshape(Hh,W)))
N=len(F); al=lambda n:cv2.imread(f"alfa/T1_{min(n,209):04d}.png",0)
# polígono de la fachada en la referencia: tejado–quinta planta, por encima de la baranda y el arbusto
POL=np.float32([[60,90],[1075,-30],[1075,900],[230,820],[100,560]])
def paso(a,b,HA):     # HA: ref→a ; devuelve ref→b
    P=cv2.perspectiveTransform(POL[None],HA)[0]; m=np.zeros((Hh,W),np.uint8); cv2.fillPoly(m,[np.int32(np.clip(P,-3000,5000))],255); m[cv2.dilate(al(a),np.ones((25,25)))>20]=0
    q=cv2.goodFeaturesToTrack(F[a],900,.004,8,mask=m)
    if q is None or len(q)<30: return None,0,0
    r,s,_=cv2.calcOpticalFlowPyrLK(F[a],F[b],q,None,winSize=(41,41),maxLevel=5); z,s2,_=cv2.calcOpticalFlowPyrLK(F[b],F[a],r,None,winSize=(41,41),maxLevel=5); ok=(s.ravel()==1)&(s2.ravel()==1)&(np.abs(q-z).reshape(-1,2).max(1)<.8)
    if ok.sum()<20: return None,0,int(ok.sum())
    M,i=cv2.findHomography(q[ok],r[ok],cv2.USAC_MAGSAC,1.2,maxIters=5000,confidence=.999); return (M@HA)/(M@HA)[2,2],int(i.sum()),int(ok.sum())
H={REF:np.eye(3)}; mal=[]
for d in (1,-1):
    n=REF
    while 0<=n+d<N:
        M,i,t=paso(n,n+d,H[n])
        if M is None: mal.append((n+d,t)); M=H[n]
        elif i<60: mal.append((n+d,i,t))
        H[n+d]=M; n+=d
np.save("H1.npy",np.array([H[n] for n in range(N)])); print(N,"flojos",mal)
for n in (0,12,40,80,120,150,170,186,200,206): print(n,np.round(cv2.perspectiveTransform(np.float32([[[190,110],[620,110],[620,330]]]),H[n])[0]).tolist())
