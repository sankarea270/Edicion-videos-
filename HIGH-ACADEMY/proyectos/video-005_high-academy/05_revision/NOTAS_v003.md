# Vídeo 5 · v003 (24-12-2026)

Correcciones del cliente sobre la v002 («perfecto, cambia…»). La voz, los cortes y el resto de escenas son los mismos.

| Pedido | Qué se hizo |
| --- | --- |
| «cambia esta toma por otra, se repite» (0:02, franja del medio) | Otra toma del profesor, hablando en sincronía («por mis aulas, que ahora») |
| «detrás podrías poner foto de unos graduados de cada carrera» (0:03–0:05) | Él conserva el borde blanco; detrás, un grupo de medicina y otro de ingeniería recortados, sobre un fondo de cada profesión, con birretes que caen |
| «trayectoria: otra animación», «algo más profesional, elegante» y, con una imagen de referencia, «mejorar el gráfico como el de la imagen, animado, creciendo en gradas, con los colores y atrás de la persona» (0:12) | Gráfico en gradas detrás de él: ocho gradas de cristal con los ocho colores del logo que suben una a una, curva dorada con hitos (átomo y birrete) y flecha que llega arriba al decir «comprobada». Sala oscurecida en azul para que brille. Sin años ni porcentajes: no hay datos reales del cliente |
| «cambia de música más al caso» | «PlaceIt World 02», de Lily J (Mixkit 725, licencia gratuita): cinematográfica, crece poco a poco; la percusión entra en «Y ojo» |
| «efecto de sonido a lo que apunta su mano o mejorar esa sección» y luego «quítale ese fondo morado… animación en la mano, profesional, no robótico» (0:30) | Toma real sin fondo de color. Cintas de luz con los colores del logo se enroscan en la mano, llegan a la punta del dedo y se sueltan, con su propio sonido (giro, toque y cristal). El efecto sigue el dedo fotograma a fotograma. El cliente dio por buena esta animación |
| «esa animación de cierre de su dedo… anímala, no robótico» y «ese destello amarillo no; el otro, que se arma del logo, está perfecto» (0:31) | Los trazos de colores vuelven a la punta del dedo y arman el logo real de la academia (sus ocho puntas y el texto, `02_recursos/logos_piezas.py`); la toma se funde al blanco del cierre y el logo sigue creciendo y girando en un solo movimiento. Sin destello |

Los médicos e ingenieros son imágenes de archivo gratuitas (Mixkit), **no** ingresados de la academia: `02_recursos/broll/FUENTES.md`. Si el cliente manda fotos reales, se cambian.

Descartado durante la v003: camino amarillo con curvas y línea de luz alrededor de él en «trayectoria»; fondo morado con rayos, estrella amarilla y círculo de luz en «¡ÚNETE!».

Fecha confirmada por el cliente: **3 de enero**. La imagen de cierre decía «04 DE ENERO»; se cambió la cifra sobre una copia (`MARCA/cierre/cierre-high-academy_03-enero.png`, `02_recursos/cierre_fecha.py`).

Revisión: el primer render (borrador no enviado, borrado) tenía dos fallos de recorte, corregidos en `v003.mp4`: el profesor aparecía de golpe en «médicos» (a la silueta le
faltaban los 12 primeros fotogramas) y su silueta se rompía al final de «trayectoria» (giro rápido de cámara con máscaras interpoladas). `recorte_fino.py` calcula ahora todos los
fotogramas donde hay movimiento rápido.

Render final `v003.mp4` (enviado el 24-12-2026): 1080×1920, 30 fps, 39,8 s, −13,8 LUFS, pico −1,7 dBFS, sin fotogramas negros ni congelados; voz completa comprobada con transcripción.
Cierre con «03 DE ENERO». Pendiente: aprobación para copiar a `HIGH-ACADEMY/entregas/`.
