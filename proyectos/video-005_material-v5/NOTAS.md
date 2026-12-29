# Vídeo 5 · Reel Habita.pe «Una nueva forma de vender propiedades»

Pedido (29-12-2026): «pasemos al vídeo 5, te paso las tomas; agrega música, efectos de sonido, transiciones dinámicas entre tomas y nuestro estilo, ya sabes».

## Material
- Originales protegidos (no están en git): `brutos/video-005_material-v5/T1V5.mp4` … `T8V5.mp4`, 2160×3840, 30 fps, subidos por el usuario el 29-12-2026.
- Una presentadora en un bosque de eucaliptos: T1, T2, T6, T7 y T8 de pie; T3, T4 y T5 sentada en un tronco.

## Guion (transcrito)
1. ¿Y si pudieras vender tu propiedad con ayuda de la inteligencia artificial?
2. En Habita.pe estamos transformando la forma de vender tu inmueble en Cusco.
3. Utilizamos marketing digital para promocionar tu propiedad.
4. Recorridos virtuales 360 para que los compradores lo vean mejor.
5. Y un asistente con inteligencia artificial disponible las 24 horas.
6. Además, nuestro sistema CRM permite organizar los contactos y dar seguimiento a cada oportunidad comercial.
7. Más tecnología, más organización y una nueva forma de vender propiedades.
8. Ya sabes, escríbenos ahora mismo y agendamos una reunión.

## Cómo se genera
| Paso | Archivo |
|---|---|
| Cortes al pulso y tiempos por palabra | `edl.json`, `01_transcripcion/palabras_montaje.json` |
| Base: tomas desde el 4K, reencuadres y transiciones | `montar_v001.py` (partes `base a b`, luego se unen con ffmpeg `concat`) → `03_escenas/reel/assets/video/base_v001.mp4` |
| Siluetas | `montar_v001.py … camara a b` y `02_recursos/siluetas/silueta_v001.py` (66–100, 514–584, 780–846; 372–418 con `alfa` para el anillo 360) |
| Objetos 3D propios | `02_recursos/3d/escenas_v001.py` (Blender, ≈1 h) y `montar_v001.py` |
| Sala 360 | `02_recursos/recorrido360/` |
| Voz, música y efectos | `02_recursos/audio/limpiar_v001.py`, `voz_v001.py`, `mezcla_v001.py` |
| Composición | `03_escenas/reel/construir_v001.py` |

Reutiliza del vídeo 4: isotipo, globo del asistente y casa en 3D (`i3_iso`, `i3_burbuja`, `i3_casa`), fotos de anuncios de habita.pe, tipografía y cierre oficial.
