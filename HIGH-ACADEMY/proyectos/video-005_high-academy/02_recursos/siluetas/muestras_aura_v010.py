"""Muestras de aura con humo real filmado (Mixkit 50951): A humo negro transparente · B seda blanca sobre sombra suave · C sombra y borde de luz, sin humo.
Uso (desde la carpeta del proyecto): python3 02_recursos/siluetas/muestras_aura_v010.py <carpeta de salida>"""
import subprocess, sys, pathlib, numpy as np, cv2
S=pathlib.Path(sys.argv[1]); V=pathlib.Path("03_escenas/reel/assets/video"); W,H=864,1536; KS=[14]
def lee(f,vf,pix,ch,w,h,dec=()): return np.frombuffer(subprocess.run(["ffmpeg","-v","error",*dec,"-i",str(f),"-vf",f"{vf}scale={w}:{h}:flags=area","-frames:v","30","-f","rawvideo","-pix_fmt",pix,"-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,h,w,ch)
al=lee(V/"p17b_C0644_silueta.webm","alphaextract,","gray",1,W,H,("-c:v","libvpx-vp9"))[...,0].astype(np.float32)/255; fo=lee(V/"p17b_C0644.mp4","","bgr24",3,W,H).astype(np.float32)/255
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); gr=lambda a,s:cv2.GaussianBlur(a,(0,0),s); S1=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def humo(ss,vf): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-i","02_recursos/broll/mixkit-50951_1080.mp4","-vf",vf+f",scale={W}:{H}","-frames:v","30","-f","rawvideo","-pix_fmt","gray","-"],capture_output=True,check=True).stdout,np.uint8).reshape(-1,H,W).astype(np.float32)/255
A=humo(3.0,"transpose=1,vflip,hqdn3d=6:5:8:8"); B=humo(14.0,"transpose=2,hflip,hqdn3d=6:5:8:8"); 
f=cv2.calcOpticalFlowFarneback((A[4]*255).astype(np.uint8),(A[6]*255).astype(np.uint8),None,.5,4,31,3,7,1.5,0); print("flujo A",f[...,0].mean().round(2),f[...,1].mean().round(2)); f=cv2.calcOpticalFlowFarneback((B[4]*255).astype(np.uint8),(B[6]*255).astype(np.uint8),None,.5,4,31,3,7,1.5,0); print("flujo B",f[...,0].mean().round(2),f[...,1].mean().round(2))
filas=[]
for modo in "ABC":
    im=[]
    for k in KS:
        m=al[k]; d=cv2.distanceTransform((m<.5).astype(np.uint8),cv2.DIST_L2,5); d=gr(d,5); a=np.clip((A[k]-.09)/.75,0,1); b=np.clip((B[k]-.09)/.75,0,1); h=1-(1-a)*(1-.75*b); sh=np.exp(-(d/95)**1.5); f=int(np.argmax((m>.5).any(1))); fx=float(xx[f+16:f+70][m[f+16:f+70]>.5].mean()); hy=f+120; red=np.hypot(xx-fx,(yy-hy)*.92)-100; dr=np.where(yy<hy,d+(np.maximum(red,d)-d)*np.clip((hy-yy)/60,0,1),d)
        det=np.clip((h-gr(h,14))*3.2+.0,0,1)
        if modo=="A":      # humo oscuro real, transparente
            h=gr(h,1.6); borde=S1(h*.75+.38-dr/190,0,.75); op=1-(1-.86*S1(h,.03,.85)*borde)*(1-.50*np.exp(-(dr/80)**1.5)); g=.05+.70*np.clip((h-gr(h,16))*2.6,0,1)*S1(h,.25,.9)
        elif modo=="B":      # sombra suave con humo blanco de seda
            so=.84*np.exp(-(dr/165)**1.7); hu=np.clip(h**1.15*1.15,0,1)*np.clip(1-dr/270,0,1)**.7; luz=.42*np.exp(-d/13); hu=1-(1-hu*.88)*(1-luz); op=1-(1-so)*(1-hu*.85); g=hu*.98/np.maximum(op,.2)
        else:      # sombra suave y filo de luz, sin humo
            so=.74*np.exp(-(dr/175)**1.6); fi=np.exp(-(d/3.6)**2)*.9+.34*np.exp(-d/20); op=1-(1-so)*(1-fi); g=fi/np.maximum(op,.2)
        op=op*np.clip((yy+40)/150,0,1); c=fo[k]*(1-op[...,None])+(np.clip(g,0,1)*op)[...,None]; mm=m[...,None]; c=c*(1-mm)+fo[k]*mm; rim=np.clip(m-gr(m,5),0,1)*m*(.9 if modo!="A" else .7); c=c*(1-rim[...,None])+rim[...,None]; im.append((np.clip(c,0,1)*255).astype(np.uint8))
    cv2.imwrite(str(S/f"aura_{modo}.png"),im[0])
