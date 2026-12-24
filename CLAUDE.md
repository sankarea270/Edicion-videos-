# Sistema profesional de edición de vídeo — Claude Code + HyperFrames

Esta carpeta es un sistema de edición. Todo el trabajo se hace en español y sigue estas reglas.

## Estructura

```
brutos/        Vídeos originales protegidos (solo lectura). Nunca se modifican, mueven ni eliminan.
proyectos/     Una carpeta por vídeo: video-NNN_<nombre>/
  00_fuente/       Copia de trabajo del bruto (fuente.mp4)
  01_transcripcion/ Transcripción palabra por palabra (JSON) y subtítulos (SRT/VTT)
  02_recursos/     logos/ imagenes/ broll/ tipografias/ audio/  (cada recurso con su fuente anotada)
  03_escenas/      Proyecto HyperFrames (composición, escenas, estilos)
  04_versiones/    Renders v001, v002, v003… (nunca se sobrescriben)
  05_revision/     Snapshots y notas de control de calidad
entregas/      Únicamente vídeos finales terminados.
REFERENCIAS/   Material de referencia de estilo (p. ej. REFERENCIAS/pinterest). No es material del cliente.
MATERIAL-GRABADO/  Grabaciones de cámara del usuario (tratar como brutos: no modificar).
```

## Reglas permanentes

1. Los brutos nunca se modifican. Nunca se modifican, mueven ni eliminan archivos dentro de `brutos/` (ni de `MATERIAL-GRABADO/`).
2. Todo se trabaja sobre una copia dentro de `proyectos/`.
3. Antes de editar, siempre se transcribe con tiempos por palabra:
   `npx hyperframes transcribe <archivo> --language es` (motor Parakeet v3, multilingüe).
   Reserva: `--engine whisper --model medium --language es`. Nunca usar modelos que terminen en `.en`.
4. Cada corte, texto, zoom o animación se sincroniza con el discurso, usando la transcripción como referencia.
5. FFmpeg se usa para cortes, audio y procesamiento audiovisual.
6. HyperFrames se usa para textos, gráficos, logos, animaciones y composición.
7. Antes de renderizar, ejecutar `npx hyperframes check`.
8. Cada edición genera una versión nueva (v001, v002, v003…). Nunca se sobrescriben versiones anteriores.
9. No inventar información ni mostrar elementos sin una fuente real: cifras, precios, ubicaciones, clientes o instalaciones.
   Las imágenes de stock nunca se presentan como instalaciones reales de la empresa. Priorizar el material original del usuario.
10. En `entregas/` solo van vídeos finales terminados; todo el trabajo intermedio se queda en `proyectos/`.
11. El formato final por defecto es horizontal (16:9), salvo que el usuario pida otro.
12. Al usuario se le envía **solo** el vídeo en la mejor resolución (`--quality delivery --crf 12`), nunca una versión ligera o en baja (pedido del 24-12-2026). La copia `_ligero` solo se usa para guardar en GitHub cuando el archivo pasa de 100 MB.

## Dirección artística (antes de editar)

- Analizar el contenido, el mensaje y el objetivo del vídeo; identificar las frases clave y los momentos que piden apoyo visual.
- Definir y documentar en el proyecto: paleta de colores, tipografías profesionales y estilos de títulos, subtítulos, gráficos y animaciones.
- Estética profesional, moderna, elegante y cinematográfica. Coherencia visual en todo el proyecto. Nada de apariencia de plantilla genérica.
- Prioridad: calidad visual, legibilidad y limpieza.

## Fondos y composición

- Fondos que aporten profundidad y estén relacionados con el contenido: minimalistas, oscuros cinematográficos, claros corporativos, degradados sutiles, texturas, desenfoques, arquitectura, geometría discreta. Variar según la escena.
- Cuidar la jerarquía, el equilibrio entre vacío y contenido, la alineación, los márgenes, las proporciones, el contraste y la consistencia entre escenas (diseño editorial, publicitario y cinematográfico).
- Protagonista: rostro siempre visible; no tapar ojos, boca ni expresiones. Reencuadres profesionales que alternen plano completo, plano medio y acercamiento digital. Los elementos gráficos no compiten con la persona.
- Composiciones dinámicas con razón narrativa: pantalla dividida, persona y texto, persona con imágenes, fotografía con titular, tarjetas informativas, collage, pantalla completa, capas con profundidad.

## Textos, títulos y subtítulos

- Subtítulos en español a partir de la transcripción palabra por palabra: sincronización precisa, sin inventar ni cambiar palabras (solo corregir errores evidentes), segmentación natural, líneas cortas, zonas seguras, sin tapar el rostro.
- Diseño: tipografía legible y profesional, pesos variados, resaltado de palabras clave con color de marca, entradas y salidas suaves, bloques de palabras. Sombras o fondos semitransparentes solo si hacen falta. Sin contornos exagerados ni exceso de colores.
- Títulos: titulares de impacto, frases destacadas, palabras clave grandes y jerarquía tipográfica, solo cuando el discurso lo justifique.
- Datos reales (precios, %, m², ubicaciones, servicios, contacto) en tarjetas, etiquetas e iconos. Nunca inventar cifras.
- Animación tipográfica: fade, slide, scale, tracking, máscaras de revelado, resaltado progresivo sincronizado con la voz. Sin repeticiones ni exageración.
- Revisión: ortografía, acentos, legibilidad, contraste, tamaños, alineación, sincronización, consistencia; nada cortado y nada fuera de los márgenes seguros.

## Animación, transiciones y B-roll

- Animaciones con propósito: texto, motion graphics, iconos, cifras, zooms progresivos, cámara digital, logotipo.
- Transiciones justificadas: corte directo, zoom, whip pan, máscara, desenfoque, match cut, transición por movimiento.
- B-roll directamente relacionado con lo que se dice (arquitectura, interiores, ubicaciones, dron, personas, oficinas). Nunca inventar propiedades, clientes ni instalaciones.
- Mantener al protagonista como eje de la narrativa.

## Ritmo

Variedad sin perder la profesionalidad: evitar planos demasiado largos y también los cortes excesivos, alternar protagonista y B-roll, cambios de encuadre sutiles y cambios visuales sincronizados con el discurso. La claridad va antes que el dinamismo.

## Audio

La voz es el elemento principal. Limpiar y normalizar sin sobreprocesar; eliminar ruidos evidentes; niveles consistentes; sin distorsión ni saturación.
No añadir música si el usuario no la ha proporcionado o pedido.

## Control de calidad (antes de cada entrega)

1. `npx hyperframes check`
2. `npx hyperframes snapshot` de los momentos visuales principales y revisión fotograma a fotograma.
3. Revisar fondos, color, composición, encuadres, textos, subtítulos, tipografías, logos, cifras, animaciones, transiciones, B-roll, sincronización, márgenes, elementos cortados y errores de render.
4. Revisar con criterio de editor, diseñador gráfico y director de arte. Si algo parece genérico o pobre, mejorarlo antes de renderizar.
5. Renderizar en horizontal a `04_versiones/vNNN.mp4`; copiar la versión aprobada a `entregas/`.
