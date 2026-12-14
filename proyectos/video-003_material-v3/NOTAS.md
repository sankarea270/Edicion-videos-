# video-003 · Material V3 (pendiente de editar)

Guardado el 2026-12-14 para un próximo trabajo. Todavía no se ha editado nada.

## Material original
Copia protegida en `brutos/video-003_material-v3/` (verificada byte a byte contra el original). No modificar.

Grabación vertical (4K con rotación de 90°): una presentadora con chaqueta de cuero en exteriores, con Cusco de fondo, de pie y sentada en rocas.

| Clip | Duración | Original (solo en el PC) |
| --- | --- | --- |
| T1V3 | 6,5 s | 3840x2160 rotado, 29,97 fps, audio PCM 48 kHz estéreo |
| T2V3 | 7,5 s | igual |
| T3V3 | 4,5 s | igual |
| T4V3 | 6,5 s | igual |
| T5V3 | 6,0 s | igual |
| T6V3 | 6,0 s | igual |

## Copias de trabajo para la nube (en GitHub)
`00_fuente_1080/T1V3_1080.mp4` … `T6V3_1080.mp4`: 1080x1920 (ya giradas), H.264 CRF 16, audio AAC 320 kbps, misma duración que el original.
Bastan para editar y renderizar en 1080p desde la nube o el móvil. Los 4K originales no se suben porque superan el límite de 100 MB por archivo de GitHub.

## Próximos pasos (cuando se retome)
1. Definir con el usuario el objetivo del vídeo y el formato (16:9 por defecto, o 9:16 si es reel).
2. Transcribir cada clip desde `00_fuente_1080/`: `npx hyperframes transcribe <clip> --language es`.
3. Seguir las reglas de `CLAUDE.md` (dirección artística, versiones v001…, check antes de renderizar).

Los brutos 4K (705 MB) se quedan en el PC de edición, en `brutos/video-003_material-v3/`.
