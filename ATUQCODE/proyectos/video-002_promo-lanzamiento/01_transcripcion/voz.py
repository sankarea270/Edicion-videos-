import torch,time,sys,soundfile as sf,numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("qwen_base",device_map="cpu",dtype=torch.bfloat16,attn_implementation="sdpa")
y,sr=sf.read("/home/user/Edicion-videos-/ATUQCODE/proyectos/video-001_promo-servicios/01_transcripcion/na1.wav"); y=y[int(5.2*sr):int(14.4*sr)]
R="Somos Atuk Code, estudio de software y diseño, desde Cusco. Páginas web rápidas y claras. Tiendas en línea abiertas a toda hora."
p=m.create_voice_clone_prompt(ref_audio=(y.astype("f4"),sr),ref_text=R)
T={"a":"Toda gran idea tiene una parte agotadora: hacerla realidad. Tú solo quieres lanzarla, pero antes toca resolver el diseño, el código, la tienda, el hosting...",
"b":"¿Y si fuera simple? Somos Atuk Code.",
"c":"Cuéntanos qué necesitas. Nosotros lo diseñamos, lo programamos, y lo publicamos.",
"d":"Tu nueva web. Tu nueva tienda. Tu nueva aplicación.",
"e":"Escanea, y mira todo lo que podemos crear juntos.",
"f":"Imagínalo. Lo diseñamos. Lo lanzamos. Atuk Code: software y diseño, desde Cusco."}
import os; os.makedirs("v",exist_ok=True)
for sd in (1,2):
  for k,t in T.items():
    torch.manual_seed(sd*10+ord(k)); q=time.time(); w,s=m.generate_voice_clone(text=t,language="Spanish",voice_clone_prompt=p,max_new_tokens=220)
    sf.write(f"v/{k}{sd}.wav",w[0],s); print(k,sd,round(len(w[0])/s,2),"s en",round(time.time()-q),flush=True)
