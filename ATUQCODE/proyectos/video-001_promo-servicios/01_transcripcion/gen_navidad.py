import torch,time,soundfile as sf,numpy as np
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
m=Qwen3TTSModel.from_pretrained("qwen_base",device_map="cpu",dtype=torch.bfloat16,attn_implementation="sdpa")
y,sr=sf.read("voz/na1.wav"); y=y[int(5.2*sr):int(14.4*sr)]
R="Somos Atuk Code, estudio de software y diseño, desde Cusco. Páginas web rápidas y claras. Tiendas en línea abiertas a toda hora."
p=m.create_voice_clone_prompt(ref_audio=(y.astype("f4"),sr),ref_text=R)
for sd in (1,2,3,4):
    torch.manual_seed(sd); t=time.time(); w,s=m.generate_voice_clone(text="¡Feliz Navidad!" if sd<3 else "Escríbenos hoy. ¡Feliz Navidad!",language="Spanish",voice_clone_prompt=p,max_new_tokens=90)
    sf.write(f"voz/fn{sd}.wav",w[0],s); print(sd,round(len(w[0])/s,2),"s en",round(time.time()-t),flush=True)
