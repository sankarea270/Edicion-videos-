# Prestaclick · vídeo 2

**Brutos:** `PRESTACLICK/brutos/video-002/` (T1V2, T2V2, T3V2, T5V2 en vertical 4K; «T4V2 off» solo se usa la voz).
**Transcripción:** whisper medium, español (`01_transcripcion/`). Correcciones: «2.000» → dos mil, «previsto» → imprevisto, Prestaclick, click.
**Montaje:** `01_transcripcion/montar_edl.py` → 22.85 s de voz + 3.5 s de cierre = 26.35 s.

## v001 (19-12-2026) — en revisión
- Estilo del vídeo 1 (Rubik, titulares arriba, chips, velo, cortes con flash) mezclado con la ref 03:
  píldoras de cristal (Cusco, «tus artículos»), botón 3D con candado, teléfono 3D con el logo, contador S/ 0 → 2,000,
  tachado lima de «vender», escena azul con rejilla en perspectiva y lista de motivos (cubre la toma off T4),
  botones 3D Rápido / Seguro / Profesional, chip «en un click» con cursor. Cierre con `cierre-prestaclick.png`.
- Audio: voz +1.5 dB; música Mixkit 130 (ver `02_recursos/audio/musica/FUENTES.md`); 50 efectos sin repetir,
  casi todos distintos a los del vídeo 1, alineados a su pico con cada animación (`02_recursos/audio/mezcla_v001.py`).
- Render `04_versiones/v001.mp4`: 1080×1920, 26.37 s, −14.0 LUFS, pico −3.3 dBFS. Check: 0 errores.

## v002 (19-12-2026) — en revisión
- Pedido: en «¿tienes alguno de estos artículos?» el texto abajo y los iconos arriba; iconos más realistas y dinámicos.
- Texto a la altura del ombligo (top 1210/1435) con velo azul suave; los 4 artículos en arco sobre su cabeza, en espejo,
  sin tocar el rostro. Ilustraciones rellenas con volumen (celular con pantalla y apps, laptop con gráfico, audífonos,
  cámara con lente y reflejo) dentro de las mismas baldosas azul/lima; giran en 3D al caer, las cruza un brillo y flotan.
- Audio igual que v001 (los efectos ya caían en los mismos tiempos). Builder `03_escenas/reel/construir_v002.py`.

## v003 (21-12-2026) — en revisión
- Pedido del cliente sobre la v002 aprobada: en el segundo 3, los audífonos pasan a ser un mando de consola con el mismo
  formato que los otros iconos, pero más dinámico; los espacios bien repartidos y la persona con su espacio; música nueva
  (la pasó el usuario); entrega en alta resolución.
- Mando de consola ilustrado con volumen (baldosa 3D lima). Al caer vibra, los botones se encienden uno tras otro, los
  sticks se mueven y la barra de luz late.
- Arco simétrico: baldosas de 180 px, separación de 67 px, márgenes de 80 px; y 250 las centrales, 360 las de los
  extremos, todas sobre la cabeza y lejos de las manos.
- Música «The Mountain – Beach Vibes» (archivo del usuario, `02_recursos/audio/musica/usuario_the_mountain-beach-vibes-649206.mp3`),
  desde 16,70 s, donde entra el ritmo completo; mismos niveles y efectos que la v002 (`mezcla_v003.py`).
- check: 0 errores. Render `04_versiones/v003.mp4` en alta calidad (`--quality delivery --crf 12`): 1080×1920, ~26 Mbps,
  26,37 s, −14,1 LUFS, pico −2,0 dBFS.
