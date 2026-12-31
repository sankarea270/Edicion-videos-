"""Sigue el suelo de la plaza en T2 (homografía de un fotograma al siguiente con los ladrillos). Guarda H[k]: suelo del fotograma k → fotograma de referencia."""
import subprocess, numpy as np, cv2, sys
W,Hh=1080,1920; A,B=int(sys.argv[1]),int(sys.argv[2])
p=subprocess.Popen(["ffmpeg","-v","error","-i",sys.argv[3],"-vf",f"select='between(n,{A},{B})',scale={W}:{Hh}:flags=area","-vsync","0","-f","rawvideo","-pix_fmt","gray","-"],stdout=subprocess.PIPE)
clahe=cv2.createCLAHE(3,(8,8)); prev=None; H=[np.eye(3)]; info=[]
def masc(g):   # suelo: por debajo de los bancos, sin ella (columna central) ni los maceteros azules
    m=np.zeros_like(g); m[1130:1910,10:1070]=255; return m
k=A
while True:
    b=p.stdout.read(W*Hh)
    if len(b)<W*Hh: break
    g=clahe.apply(np.frombuffer(b,np.uint8).reshape(Hh,W))
    if prev is not None:
        q=cv2.goodFeaturesToTrack(prev,1500,.004,9,mask=masc(prev)); r,st,_=cv2.calcOpticalFlowPyrLK(prev,g,q,None,winSize=(31,31),maxLevel=4); s,st2,_=cv2.calcOpticalFlowPyrLK(g,prev,r,None,winSize=(31,31),maxLevel=4)
        ok=(st.ravel()==1)&(st2.ravel()==1)&(np.abs(q-s).reshape(-1,2).max(1)<.6); M,inl=cv2.findHomography(r[ok],q[ok],cv2.USAC_MAGSAC,1.0,maxIters=5000,confidence=.999)   # del actual al anterior
        H.append(H[-1]@M); H[-1]/=H[-1][2,2]; info.append((k,int(ok.sum()),int(inl.sum())))
    prev=g; k+=1
np.save(sys.argv[4],np.array(H)); I=np.array(info); print(len(H),"min puntos",I[:,1].min(),"min coinciden",I[:,2].min(),"media",(I[:,2]/I[:,1]).mean().round(2), I[np.argsort(I[:,2]/I[:,1])[:8]].tolist())
