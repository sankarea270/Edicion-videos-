# Vídeo 6 · Reel Habita.pe «La nueva forma de comprar y vender propiedades»

Pedido (30-12-2026): «Comencemos con este nuevo vídeo con nuestro estilo, ya sabes, el que tiene Habita, pero no hagas iconos y efectos básicos, más profesional, pero tampoco te compliques renderizando; como siempre el flujo de trabajo».

## Material
- Originales protegidos (no están en git): `brutos/video-006_material-v6/T1V6.mp4` … `T8V6.mp4`, 2160×3840, 30 fps. `T4V6_off` y `T7V6_off` son solo voz.
- Una presentadora en la Plaza de Armas del Cusco: T1 pileta, T2 plaza, T3 y T5 sentada en una banca, T6 jardín, T8 calle con portales y balcones coloniales.

## Guion (transcrito)
1. ¿Todavía buscas propiedades o intentas vender la tuya de manera tradicional?
2. El mercado inmobiliario está cambiando y en Habita.pe queremos que seas parte de esa transformación.
3. Si quieres vender, te ayudamos a mostrar tu propiedad a compradores potenciales.
4. (off) Con una plataforma diseñada para darle mayor visibilidad a tu propiedad y una estrategia de promoción para facilitar su venta.
5. Y si quieres comprar, encuentra casas, terrenos y departamentos según tu presupuesto y ubicación.
6. Con inteligencia artificial que te ayuda a buscar opciones según lo que estás buscando.
7. (off) Todo esto con herramientas digitales, asesoría legal y acompañamiento total desde la promoción hasta la firma.
8. Descubre una nueva forma de comprar y vender propiedades en Cusco con Habita.pe. Escríbenos.

## Cómo se genera
| Paso | Archivo |
|---|---|
| Cortes al pulso y tiempos por palabra | `edl.json`, `01_transcripcion/palabras_montaje.json`, `01_transcripcion/cabeza.json` (posición de su cabeza) |
| Fotos, periódico, papel rasgado y portón | `02_recursos/borrar_numeros_v001.py` (ya aplicado) y `02_recursos/preparar_v001.py` → `03_escenas/reel/assets/img/` |
| Base: tomas desde el 4K, reencuadre que sigue su cabeza y transiciones | `montar_v001.py <trabajo> base a b` (por partes, luego `concat` de ffmpeg) → `assets/video/base_v001.mp4`; `… firma` → `firma_0987.webm` |
| Siluetas («artificial» y «Cusco» detrás de ella) | `montar_v001.py … camara 730 762` y `1068 1108`; `02_recursos/siluetas/silueta_v001.py` (733–759 y 1072–1105) |
| Clips de manos | ffmpeg desde `02_recursos/broll/` (recorte 926×720 a 980×762; la firma 1060×1080 a 800×816 desde 4,0 s; la asesoría con gamma 1,45) |
| Voz, música y efectos | `02_recursos/audio/limpiar_v001.py`, `voz_v001.py`, `mezcla_v001.py` |
| Composición | `03_escenas/reel/construir_v001.py` |

Procedencia de cada recurso: `02_recursos/FUENTES.md`. Versiones: `05_revision/NOTAS_v001.md`.
