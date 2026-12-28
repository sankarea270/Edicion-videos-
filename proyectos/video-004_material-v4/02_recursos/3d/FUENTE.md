# Piezas 3D del vídeo 4 (v003)

Modeladas por código con Blender (`bpy`, Cycles) para este vídeo; no hay modelos ni imágenes descargados.

- `base3d.py`: utilidades comunes (las mismas del vídeo 3).
- `piezas.py`: casa, edificio, terreno, isotipo de Habita (a partir de `iso-habita.svg`), pin, burbuja del asistente y barrio en miniatura.
- `escenas_v003.py <carpeta de trabajo> <escena>`: animaciones a 30 f/s con los tiempos del montaje. La carpeta de trabajo lleva `poppins800.ttf` (Google Fonts, licencia OFL).
- `montar_v003.py <carpeta de trabajo>`: pasa los fotogramas a `assets/video/i3_*.webm`, `assets/video/mapa.mp4` y `assets/img/il*.jpg`.

Son **ilustraciones**: las casas, el edificio, el terreno y el barrio no representan propiedades ni zonas reales, y no llevan precios ni datos.
