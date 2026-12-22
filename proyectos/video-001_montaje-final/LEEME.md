# Vídeo 1 · Habita.pe — sobre el MONTAJE FINAL del usuario

- Original (solo lectura, no va a GitHub): `brutos/video-001_montaje-final/final_9x16.mp4` (59 s, 1080×1920), enviado el 18-12-2026.
  Copia de trabajo `00_fuente/fuente.mp4`; recorte 0–31,6 s sin audio en `03_escenas/reel/assets/video/fuente_0-31.6.mp4`.
- Transcripción: `01_transcripcion/transcript.json` (Whisper medium, español).
- Voz limpia reconstruida desde las tomas originales (alineación por correlación: T1, T2 y T3 continuas): `02_recursos/audio/voz.py`.
- Composición: `03_escenas/reel/construir_v001.py` (genera `index.html`). Audio: `02_recursos/audio/mezcla_v001.py`.
- Tomas nuevas y música: Mixkit (ver `../video-001_material-v1/02_recursos/broll/FUENTES.md`).

## v001 (18-12-2026) — pedido del usuario
- 0:07 casa que se ve bien (Mixkit 4029) en tarjeta bajo «con fotos que no muestran su verdadero potencial».
- 0:17,5–0:21,3 tomas de marketing con pizarra (Mixkit 9069 y 8932) en lugar del sillón y la reunión; rótulos del montaje rehechos.
- 0:21 transición nueva: golpe de zoom + destello verde (sin el desenfoque del montaje).
- 0:27,3–0:30,4 animación de métricas en lugar del celular: vistas 12.4K, guardados 318, mensajes 27 (las cifras de la
  tarjeta «Tu anuncio en Habita.pe» que ya aparecía en el montaje del usuario).
- Termina tras «potenciales compradores» (0:31,5) con la imagen de cierre de Habita. Duración 35,0 s.
- Música Mixkit «Motivating Mornings»; 52 efectos de «SFX 1» en el fotograma de cada animación, más altos.
- Check: 0 errores. Render `04_versiones/v001.mp4`: −14,5 LUFS, pico −2,6 dBFS.

## v002 (19-12-2026) — vídeo completo hasta 0:59
- El usuario aclara que el vídeo no termina en 0:29: va completo hasta 0:59 con las mismas correcciones.
- 0:00–0:31,5 igual que v001 (casa, marketing con pizarra, transición nueva, métricas).
- 0:31,5–0:59 el montaje del usuario sin cambios (`assets/video/fuente_31.5-59.mp4`); en 0:59 entra la imagen de cierre de Habita (3,5 s).
- Voz T1–T6 reconstruida y verificada contra el montaje (desfase 0 ms): `02_recursos/audio/voz_v002.py`
  (T4 31,108 · T5 38,191 · T6 48,406).
- Mezcla `02_recursos/audio/mezcla_v002.py`: 85 efectos sin repetir; los nuevos (0:31,5–0:59) en el fotograma de cada
  corte, tarjeta, rótulo y la barra de WhatsApp (medidos por diferencia de fotogramas por zonas). Música Mixkit 33 en todo.
- Check: 0 errores. Render `04_versiones/v002.mp4`: 62,5 s, −14,5 LUFS, pico −1,5 dBFS.

## v003 (19-12-2026) — correcciones del usuario sobre v002
- 0:07 sin redundancia: se quitó la tarjeta sobre el celular; desde 8,25 s la toma es una casa (Mixkit 34015, ilustrativa)
  a pantalla completa con destello de cámara, y los rótulos del montaje rehechos encima.
- 0:21 transición nueva: zoom a través de la pizarra con desenfoque de movimiento + aterrizaje con zoom que se asienta y luz suave.
- 0:27 métricas rediseñadas: cabecera «Tu anuncio en Habita.pe» y tres tarjetas de cristal (vistas 12.4K, guardados 318,
  mensajes 27) con cifra que sube, «▲ subiendo» y curva ascendente.
- Efectos re-alineados con esas transiciones; voz +2,5 dB. Generador `construir_v003.py`, mezcla `mezcla_v003.py`.
- Check: 0 errores. Render `04_versiones/v003.mp4`: 62,5 s, −13,7 LUFS, pico −1,6 dBFS.

## v004 (19-12-2026) — carrusel sin piscinas
- 0:21–0:27: el carrusel del montaje tenía imágenes con piscina/lago. Se tapa con la toma limpia T3 (sin gráficos,
  alineada a 21,043 s, `assets/video/t3_limpia.mp4`) y se rehace el carrusel solo con las imágenes del propio usuario sin
  piscina ni lago (lotes, camino, casa, entrada; `02_recursos/imagenes/`), más los rótulos «en habita.pe», «creamos videos»,
  «lanzamos anuncios», ahora sincronizados con la voz. Efectos de esos rótulos re-sincronizados (`mezcla_v004.py`).
- Check: 0 errores. Render `04_versiones/v004.mp4`.

## v005 (19-12-2026)
- 0:08 sin piscina ni lago: interior de una casa latina sencilla (Mixkit 8733, opción elegida por el usuario; en Mixkit no hay
  fachadas de casas sudamericanas normales). A lo ancho sobre fondo desenfocado de la misma toma.
- Carrusel en órbita alrededor del presentador: las tarjetas pasan por delante y por detrás de él (silueta recortada con
  rembg u2net_human_seg, `02_recursos/imagenes/silueta_t3.py` → `assets/video/t3_silueta.webm`), solo cambian de escala
  (sin deformarse), más dinámico y con borde verde.
- Check: 0 errores. Render `04_versiones/v005.mp4`: 62,5 s, −13,7 LUFS, pico −1,0 dBFS.

## v006 (19-12-2026)
- «tres errores» (5,6–6,2 s): se quitan el corte de aire (paula_air_cut) y el golpe (wooshboom_4), que sonaban raros; ahora un whoosh corto y limpio en el reencuadre (quickwhoosh_1, 5,6 s) y un acento de título (tittle_3) cuando aparece «errores» (6,22 s).
- Carrusel 0:21–0:27 según la referencia 9 de Pinterest (`REFERENCIAS/pinterest/partes/video09`): 7 tarjetas (antes 8), más grandes (300×420), sin borde, esquinas redondeadas y sombra suave; giro en cilindro con perspectiva (las laterales giran en 3D), a velocidad constante y entrada suave.
- Cierre: imagen enviada por el usuario (`assets/img/cierre-habita-usuario-v2.png`).
- Archivos: `03_escenas/reel/construir_v006.py`, `02_recursos/audio/mezcla_v006.py`; render `04_versiones/v006.mp4` (62,5 s); check 0 errores; snapshots en `05_revision/snapshots/v006`.

## v007 (19-12-2026)
- Carrusel recto: todas las tarjetas a la misma altura (antes el anillo parecía inclinado), giro 3D más suave (40°).
- «01 / 02 / 03» del montaje → «1 / 2 / 3» simétricos (logo + ERROR + número, mismo bloque centrado en los tres; 7,12 / 11,47 / 16,47 s). Los números originales se quitan del montaje con `02_recursos/imagenes/sin_numeros_v007.py` (inpainting del verde + desenfoque del plano como fondo de rótulo) → `assets/video/fuente_0-31.6_v007.mp4`.
- 0:31,5–0:34,4 «usamos IA» rehecho sobre la toma limpia T4 (`assets/video/t4_limpia.mp4`, silueta `t4_silueta.webm` con `02_recursos/imagenes/silueta_t4.py`): fondo en blanco y negro, presentador en color, contorno verde suave y estable (sin el destello fuerte), teléfono con el chat de Habby rehecho con el mismo texto del montaje y movimientos suaves.
- Audio `mezcla_v007.py`: el mismo acento limpio (tittle_2) en cada número, sin glitch ni sonidos de error; pops suaves en los mensajes del chat.
- Render `04_versiones/v007.mp4` (62,5 s, −13,7 LUFS, pico −1,0 dBFS); check 0 errores; snapshots `05_revision/snapshots/v007`.

## v008 (19-12-2026)
- Carrusel rehecho igual que la animación de la referencia 9 (1,8–4,4 s): cilindro 3D real de 7 tarjetas casi cuadradas sin borde; entra pequeño por detrás del presentador a la derecha, se acerca y crece, gira continuo de izquierda a derecha (~90°/s) y sale encogiéndose hacia la derecha por detrás. Rótulos k1–k6 bajados a 1300/1362. Mezcla `mezcla_v008.py` (+ swoosh de salida en 26,45 s).

## v009 (19-12-2026)
- Según la imagen de referencia del usuario («están rectas y sincronizadas»): casi sin perspectiva (perspective 9000: las laterales no se deforman en trapecio, bordes alineados), tarjetas 440×380 pegadas entre sí (radio 462 = heptágono), girando juntas. Render `04_versiones/v009.mp4` (62,5 s, −13,7 LUFS, pico −1,0 dBFS); check 0 errores; snapshots `05_revision/snapshots/v008`, `v009`.

## v010 (19-12-2026)
- Tarjetas del carrusel verticales con la proporción del reel (9:16, 300×533) y separadas entre sí (radio 400, hueco ≈ 85 px); mismo cilindro recto y sincronizado. Imágenes `assets/img/carrusel/*_v10.jpg`. Render `04_versiones/v010.mp4` (62,5 s, −13,7 LUFS, pico −1,0 dBFS); check 0 errores; snapshots `05_revision/snapshots/v010`.

## v011 (pedido del 22-12-2026, en preparación)
Correcciones del cliente («Video 01 Habita.pe»):
1. Música: la del usuario (`02_recursos/audio/musica_usuario/nastelbom-funky-412552.mp3`).
2. Las tomas del montaje no son las colorizadas de la carpeta «VIDEO 01». Tomas colorizadas recibidas en
   `brutos/video-001_tomas-colorizadas/` (T1, T3–T6 4K verticales; T2 off 4K horizontal). Comprobación: son las mismas
   que `../video-001_material-v1/00_fuente_1080/` (mismo color y tiempos, diferencia media 1,2/255), pero el montaje del
   usuario (`final_9x16.mp4`) usa otra versión: más fría y menos saturada, y reencuadrada. Para cumplir hay que rehacer
   las partes del presentador desde las tomas colorizadas (con los rótulos rehechos encima), no desde el montaje.
3. 0:02 — agregar las tres imágenes del usuario (`02_recursos/imagenes/usuario_v011/Video_*f.jpg`).
4. 0:07 — agregar una o varias fotos que entren con un efecto (`Foto_1–3.jpg`).
5. 0:56 — quitar el cierre del montaje («¿Quieres vender tu propiedad en Cusco?»): queda solo la imagen de cierre.
6. Bajar efectos y música, subir la voz.
7. Imagen de cierre oficial nueva: `../../MARCA-HABITA/cierre/cierre-habita.png` (928 240 004 / 917 442 678).
