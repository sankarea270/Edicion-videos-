# Notas de revisión · v007 (High Academy, vídeo 2)

Pedido del cliente sobre v006: «De las tomas de apoyo, el audio de las voces está bien, pero tienen una música de fondo: quítala».

- Imagen idéntica a v006 (vídeo copiado tal cual); solo cambia el audio (`02_recursos/audio/mezcla_v007.py`).
- Los clips de TikTok traen música debajo de la voz. Se separaron las voces con un modelo MDX-Net de voces
  (UVR «Kim_Vocal_2.onnx», github.com/TRvlvr/model_repo) ejecutado con onnxruntime: `02_recursos/audio/separar_voz.py`
  → `m02_MEMEnino_v005_voz.wav`, `m04_MEMEpapi_v005_voz.wav`.
  Comprobación: la voz separada se sigue transcribiendo igual («…¡causa! ¡Gaaa!», «¡Papi, papi!»); en lo quitado no hay voz
  (solo música). En «¡Papi, papi!» el arranque, antes de que hable, queda en silencio.
- La música del reel también se apaga del todo mientras suena cada meme (fundidos de 0,15 s): en las tomas de apoyo solo
  se oyen las voces (y el barrido de transición). Fuera de los memes, la mezcla es la de v005/v006.

Control: check sin errores de audio, lint, runtime ni layout. Contraste: el mismo aviso de v006 (subtítulo blanco con sombra
del estilo del vídeo 1 sobre el polo; el control no cuenta la sombra; se lee en los snapshots).
Render: 04_versiones/v007.mp4 · 1080×1920 · 26.97 s · −12.6 LUFS · pico −2.4 dBFS.
