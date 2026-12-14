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
