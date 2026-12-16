# Vídeo 2 (material V2) · v001 — notas de revisión

Render: `04_versiones/v001.mp4` · 1080×1920 vertical · 30 fps · 44,27 s · −14,9 LUFS, pico −2,5 dBFS.
Generador: `03_escenas/reel/construir_v001.py` · audio `02_recursos/audio/mezcla_v001.py` (efectos en `efectos_v001.json`).

## Método (el mismo del vídeo 3)
- Montaje según `edl.json`: 7 tomas (T1–T7). T4 y T6 son solo voz (la imagen era una mano): sus tramos se cubren con escenas gráficas.
- Transcripción Parakeet por segmento recortado y ajuste de inicios a la energía de la voz (`01_transcripcion/ajustar_tiempos.py`), con correcciones evidentes: Habita.pe, «Con tasaciones», «disposición».
- Referencia 6: titulares grandes detrás de la persona (siluetas rembg), cámara digital, cortes y flashes en el ritmo de la voz.
- Referencia 2: papel claro con estrella cóncava verde oscuro, líneas tecleadas, iconos de trazo, fondos negros con brillos verdes en las esquinas, tarjetas.
- Colores Habita: verde #23A74F, tinta #10241a, papel claro. Tipografía Poppins.
- Escena 2: retrato recortado sobre papel que se funde hacia abajo (quita los restos de la baranda del parque).
- Imágenes de habita.pe (servicios: dron, fotografía, automatización, IA, casa con piscina) como tarjetas de la plataforma; no se presentan como propiedades de un cliente.
- Cierre: logo, «agentes inmobiliarios», «únete al equipo», www.habita.pe · 917 442 678 (datos de la tarjeta de cierre del cliente del vídeo 3).
- Formulario: solo una tarjeta con botón, sin campos ni datos inventados.

## Audio
- Voz limpia (paso alto 80 Hz, reducción de ruido suave) y normalizada.
- Música del usuario `AUD-20261215-WA0044.mp3` con ducking bajo la voz.
- 70 efectos de la carpeta Drive «SFX 1» y de los efectos del usuario, sin repetir, sincronizados con cada animación, al nivel aprobado en el vídeo 3 («40 de 60»).

## Control de calidad
- `hyperframes check`: 0 errores. Avisos: algunas palabras sueltas duran menos que el mínimo de lectura porque siguen el ritmo de la voz.
- Corregido tras snapshots: barra negra en S1, textos sobre el pelo, «marketing» y «propiedades» cortados, desbordes, solapes en S3/S4/S6, subtítulo suelto «y» en el cierre, restos de fondo en la silueta.
