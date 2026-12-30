# hoja rápida con ffmpeg: hf.py salida columnas video ancho f…
import subprocess,sys,numpy as np,cv2
o,c,v,w=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]); F=sorted(set(map(int,sys.argv[5:]))); h=w*16//9
b=subprocess.run(["ffmpeg","-v","error","-i",v,"-vf","select='"+"+".join(f"eq(n,{f})" for f in F)+f"',scale={w}:{h}","-vsync","0","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout; A=np.frombuffer(b,np.uint8).reshape(-1,h,w,3).copy(); I=[]
for f,i in zip(F,A): cv2.putText(i,f"{f} {f/30:.2f}",(6,20),0,.55,(0,0,255),2); I.append(i)
I+=[np.zeros((h,w,3),np.uint8)]*(-len(I)%c); cv2.imwrite(o,np.vstack([np.hstack(I[k:k+c]) for k in range(0,len(I),c)]),[1,86])
