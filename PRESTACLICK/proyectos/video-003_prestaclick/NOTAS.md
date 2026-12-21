# Prestaclick · vídeo 3

**Brutos:** `PRESTACLICK/brutos/video-003/` (zip de Drive del 19-12-2026): T1V1, T2V1, T3V1, T4V1, T6V1 en vertical 4K; «T5V1 off» (mano y plaza) solo se usa la voz.
**Transcripción:** whisper medium, español (`01_transcripcion/`). Correcciones evidentes: PrestaClip → Prestaclick, 2.000 → dos mil,
Ylo → Y lo, Ysi → Y si, Suscríbenos → Escríbenos. Revisión de tono: no hay voces de hombre en los tramos usados.
**Montaje:** `montar_edl.py` → 28,41 s de voz + 3,5 s de cierre = 31,91 s.

## v001 (19-12-2026) — en revisión
- Pedido: mismo estilo de marca, efectos distintos, efectos de sonido y música acordes.
- Estilo de marca de los vídeos 1 y 2 (Rubik, paleta, titulares arriba, lo secundario a la altura del ombligo, cierre del cliente).
- Animaciones nuevas: cinta lima «Cusco» con chincheta; calendario 3D que pasa hojas y marca el día; barra de dinero que se queda
  a medias y tiembla; golpe de zoom con marcador lima en «interesa»; logo revelado con máscara y brillo; «rápidos» en cursiva
  con líneas de velocidad; S/ 2,000 tipo odómetro con monedas; cinta transportadora de artículos; sello «GARANTÍA» con golpe de cámara;
  estrellas en «y lo mejor»; etiqueta «SE VENDE» tachada que cae; anillo que se completa con check («recuperarlo… pagar»);
  escena clara con apertura circular, peana, lupa y escaneo («tasación»), píldoras «Rápida» y «Sin compromiso»;
  burbuja de chat con puntos de escritura y el 917 661 758 (de la imagen de cierre); logo final. Transiciones: barridos laterales.
- Audio: voz +1,5 dB; música Mixkit 140; 43 efectos, banco nuevo sintetizado para cada animación (ver `02_recursos/audio/sfx_v3/FUENTES.md`).
- Render `04_versiones/v001.mp4`: 1080×1920, 31,93 s, −13,8 LUFS, pico −3,1 dBFS. Check: 0 errores.

## v002 (21-12-2026) — en revisión
- Correcciones del cliente: «Seg 0:12 – cambiar el ícono de audífonos por una consola; cambiar la música de fondo por la
  subida; subir más y mejorar el volumen de la voz»; entrega en máxima resolución.
- Cinta transportadora: los audífonos pasan a ser el mando de consola del vídeo 2 v003 (mismo formato con volumen); mientras
  corre, sus botones se encienden en secuencia, los sticks se mueven y la barra de luz late (`construir_v002.py`).
- Música «Dance Upbeat Pop» de Kulakovka (archivo del usuario, `02_recursos/audio/musica/usuario_kulakovka-dance-upbeat-pop-611603.mp3`),
  desde 16,02 s (golpe de entrada del ritmo completo, 117 BPM).
- Voz (`mezcla_v002.py`): EQ (250 Hz −2 dB, 3,5 kHz +2,5 dB, agudos +1,5 dB), compresión suave 2,5:1, +4 dB (antes +1,5);
  música 1 dB más baja mientras habla. Tramo hablado −11,8 LUFS (antes −13,5).
- check: 0 errores. Render `04_versiones/v002.mp4` (`--quality delivery --crf 12`): 1080×1920, ~27,5 Mbps, 31,93 s,
  −12,1 LUFS, pico −2,6 dBFS.
