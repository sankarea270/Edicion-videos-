# Vídeo 4 · Reel Habita.pe «Encuentra tu propiedad»

## Material

**Originales protegidos** (no se suben a GitHub): `brutos/video-004_material-v4/T1V4_1.mp4` … `T6V4_1.mp4`, subidos por el usuario el 2026-12-14.

| Clip | Formato del original | Copia de trabajo (`00_fuente_1080/`) |
| --- | --- | --- |
| T1, T3, T5, T6 | 720p vertical (rotación 90°) | 1080×1920 |
| T2 | 4K vertical | 1080×1920 |
| T4 | Plano de una mano en horizontal | `T4V4_720_horizontal.mp4`; solo se usa su voz como locución |

## Proceso
- **Transcripción:** Whisper medium en español, recortando el silencio inicial y sumando después el desfase.
  - Correcciones: «Habitat.p» → «Habita.pe», «Ysi» → «Y si», «propiada» → «propiedad».
- **Montaje:** según `edl.json`. La voz dura 47,7 s y se añade un cierre de 3,5 s (total 51,2 s).
- **Siluetas:** `02_recursos/siluetas/generar_siluetas.py`.
  - En T2 se usa isnet y una limpieza de la máscara para quitar a los transeúntes del fondo.
- **Fondos editoriales:** `02_recursos/fondos/generar_fondos.py`.
- **Efectos de sonido:** `02_recursos/audio/sfx/generar_sfx.py`, con 155 efectos sintetizados. No hay música.
- **Composición:** `03_escenas/reel/construir.py`. El plan está en `SPEC.md`.

## v001
- `npx hyperframes check`: 0 errores.
- Quedan tres avisos de zona segura de YouTube Shorts y TikTok, en el borde superior o derecho.
- Mezcla: −12,1 LUFS, pico −1,6 dBFS.

## v002 (pedido del usuario sobre la v001)
- **Tipografía:** la del vídeo 2.
  - Poppins 700 para las frases, que aparecen palabra a palabra.
  - Poppins 800 en minúsculas para la palabra clave, con degradado verde y halo.
  - Subtítulos en Poppins 700 blanco, sin caja.
- **Escena 2:** se quita el recorte sobre papel, cuyos bordes no se distinguían por la luz, y se usa el fondo real de la toma T2. La silueta solo sirve para que la palabra quede detrás de la cabeza.
- **Efectos de sonido:** 209 en total, con todos los niveles +3 dB y una capa moderna nueva:
  - golpes graves en las palabras clave;
  - glitch en los cortes;
  - barridos en cada frase;
  - pitidos de interfaz en el logo, los chips, el mapa y el asistente;
  - un riser antes de «Entra a Habita.pe».
- **Bus de efectos:** +9 dB con limitador. La mezcla queda en −11,7 LUFS, con pico de −1,4 dBFS.
- **Check:** 0 errores.

## v003 (pedido del usuario del 28-12-2026)
- Cierre oficial con dos números, 6 s.
- Voz rehecha desde los brutos, música «Deep Urban» por debajo de la voz y efectos suaves (sustituye los 209 efectos de la v002).
- Estilo de letras del vídeo 1 e iconos 3D propios con el isotipo de Habita.
- Detalle en `05_revision/NOTAS_v003.md`.

## v004 (pedido del usuario del 29-12-2026)
- Tres tomas de apoyo con licencia libre sobre la v003. Detalle en `05_revision/NOTAS_v004.md`.

## v005 (pedido del usuario del 29-12-2026)
- El usuario elige la v003; la v004 (tomas de apoyo) queda descartada.
- v003 con fotos reales de casas, departamentos y terrenos en las tarjetas (0:02, 0:37, 0:40 y 0:43). Detalle en `05_revision/NOTAS_v005.md`.
