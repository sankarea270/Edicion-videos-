# Habita.pe · vídeo 2 (agentes) · v006 (23-12-2026)
Pedido: «bajar el volumen de los efectos de sonido y música y subir el volumen de la voz, y mejorar efectos y transiciones, más acorde al avance del 1».

**Audio** (`02_recursos/audio/mezcla_v006.py`): mismos niveles que el vídeo 1 aprobado. Voz −13,5 LUFS (antes la mezcla entera quedaba en −14,7),
música del usuario (la misma) 15 LU por debajo mientras habla y −7 en el cierre, efectos normalizados y bajos. Fuera `paula_air_cut` y `wooshboom_4`.
Voz recolocada por tramo: desfase con los labios 0 ms (antes 25 ms), medido con `05_revision/sync_v006.py`.

**Imagen** (`03_escenas/reel_v006/construir_v006.py`): dirección visual rehecha con el sistema del vídeo 1 (Inter Tight, frase pequeña + palabra grande,
texto detrás de él, encuadre que se convierte en tarjeta, iris). Transiciones: barras verdes que suben (0:04, 0:34), encuadre→ecosistema (0:07),
panel que gira y cambia de función (0:12, 0:14), pantalla del portátil (0:16), iris desde el check y desde el reloj (0:19, 0:23), pantalla que se reparte en tres (0:29).

**Se conserva:** guion, tomas, CRM en portátil, chat cliente→Habita, las 3 imágenes del usuario (dron, fotógrafo 360, lotes 3D), isotipo a la altura del ombligo.
**Cambia:** cierre con la imagen oficial nueva (dos teléfonos). T7 se alarga 0,3 s para que el cierre no pise «nosotros».

**Tomas de apoyo de stock** (Mixkit, licencia libre; no son personas ni oficinas de Habita): 45957 (capacitación), 307 (firma), 32833 (equipo).
Las etiquetas del CRM y del flujo (nuevo cliente, consulta, visita, cierre…) son ilustrativas, sin cifras.

**Para rehacerlo** (desde `video-002_material-v2`): `montar_v006.py` → `02_recursos/siluetas/silueta_v006.py T1 0 127 TMP` y `T7 0 211 TMP` →
`02_recursos/audio/mezcla_v006.py` → en `03_escenas/reel_v006`: `construir_v006.py`, check, render `--quality delivery --crf 12`.
B-roll: descargar los tres ids en `02_recursos/broll/`, recortar a 1920×1080 (están también en `assets/broll/`).

**Render v006:** 45,07 s, 1080×1920, 126 MB, −13,8 LUFS, pico −1,3 dBFS, voz a 1 ms de los labios en todos los tramos, check sin errores, sin negros.
