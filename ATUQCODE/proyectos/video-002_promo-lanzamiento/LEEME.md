# AtuqCode · vídeo 2 · promo de lanzamiento

Vertical 1080×1920, 30 fps, 44,5 s. Pedido del 31-12-2026: vídeo nuevo para promocionar los servicios, según el vídeo de referencia que mandó el usuario
(anuncio de lanzamiento de una app; la grabación llegó sin sonido). Estado y revisión en `05_revision/NOTAS_v001.md`.

## Cómo se rehace (desde esta carpeta)

1. Voz: `01_transcripcion/voz.py`, `voz2.py`, `voz3.py` generan las tomas (Qwen3-TTS); las elegidas ya están en `a1, b1, c4, d3, e7, g3, h4.wav`.
   `alinear_palabras.py` saca los tiempos por palabra y `monta_voz.py` las coloca sobre el pulso de la música (`voz.wav`, `palabras.json`).
2. Pantallas: `02_recursos/web/seq.js` graba Ladera (`lad`) y atuqcode.com (`atq`); `barra.py` les pone la barra de estado y `ladera_montaje.py` elige los cuatro momentos de Ladera; `03_escenas/reel/escaner.py` dibuja la cámara que lee el código.
3. 3D: `02_recursos/3d/lanz.py <pieza>` (necesita `bpy`; usa `lib.py` del vídeo 1). Piezas: `tel_demos`, `tel_servicios`, `monitor`, `muro`, `bolsa` y `obj_<nombre>`. ≈1 h en total.
   `tel_servicios` se renderiza entero hasta el fotograma 102; del 102 al 146 va desenfocado en el vídeo y basta `-p` (40 %).
4. `02_recursos/3d/codificar.py`, `02_recursos/fondos/fondos_v001.py`, `02_recursos/imagenes/tarjetas.js` y `recursos_v001.py` dejan todo en `03_escenas/reel/assets/`.
5. Audio: `02_recursos/audio/mezcla_v001.py`. Composición: `03_escenas/reel/construir_v001.py`, después `npx hyperframes check` y `render --quality delivery --crf 12`.

Las rutas de trabajo de los scripts apuntan a una carpeta temporal: cambiar `B`/`S` al empezar en otra máquina. Los fotogramas y los vídeos codificados no están en git.
