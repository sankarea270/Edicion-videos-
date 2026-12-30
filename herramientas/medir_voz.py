import sys,subprocess,numpy as np
from speechmos import dnsmos
def L(a,sr=16000):
    f,*r=a.split("@"); r=r[0].split("+") if r else None
    c=["ffmpeg","-v","error"]+(["-ss",r[0],"-t",r[1]] if r else [])+["-i",f,"-af","aformat=channel_layouts=stereo,pan=mono|c0=.5*c0+.5*c1","-ar",str(sr),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32)
for a in sys.argv[1:]:
    x=L(a); x=x/np.abs(x).max()*.7; r=dnsmos.run(x,16000); print(f"{a.split('/')[-1]:34s} voz {r['sig_mos']:.2f}  fondo {r['bak_mos']:.2f}  global {r['ovrl_mos']:.2f}  p808 {r['p808_mos']:.2f}")
