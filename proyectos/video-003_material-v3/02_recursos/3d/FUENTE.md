# Iconos 3D del vídeo 3 (v013)

Piezas propias, modeladas por código en Blender (`bpy`, Cycles). No hay modelos descargados.

| Archivo | Qué es |
|---|---|
| `base3d.py` | Utilidades: materiales, perfiles redondeados, piezas de torno, luces y cámara |
| `iconos_v013.py` | Casa con su terreno (0:07.7), celular en llamada (0:14.7) y monedas de soles (0:22.8), con su animación |
| `pantalla.cjs` | Pantalla del celular: «propietario», sin nombres ni números |
| `montar_v013.py` | Pasa los renders a `assets/video/ico3d_*.webm` con transparencia |

Son ilustraciones: la casa no es una propiedad de Habita y las monedas no indican ningún monto.

Para rehacerlos: `node pantalla.cjs <carpeta>`; copiar a esa carpeta Poppins 800 en TTF como `poppins800.ttf`; `python iconos_v013.py <carpeta> casa|celular|monedas`; `python3 montar_v013.py <carpeta>`.
