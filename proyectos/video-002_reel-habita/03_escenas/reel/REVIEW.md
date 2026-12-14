# REVIEW — Reel Habita.pe v001

## Decisiones creativas
- **Paleta:** blanco, negro y verde Habita #23A74F. El dorado que pedía la guía pegada se sustituye por el verde del logo, porque así lo pidió el usuario para esta pieza. El azul #2A98D5 solo aparece dentro del logo oficial.
- **Estilo de referencia** (REFERENCIAS/pinterest):
  - tipografía condensada gigante detrás del protagonista («AGENTE», «MARKETING», «ÚNETE»), de video01 y video04;
  - fondos blancos limpios con un objeto protagonista (escenas 2, 6 y 8), de video02 y video03;
  - cierre con el logo de marca, de video04.
- **Subtítulos en «cinta editorial»:** caja negra y palabra clave en verde. Se descartaron los estilos del registro (neón, karaoke, glitch) por tener la estética CapCut que había que evitar.
- **T4 y T6 (solo audio):** se resuelven con motion graphics fieles a lo que dice el guion (CRM, procesos, chatbots 24 h; capacitación, respaldo legal, equipo). No hay cifras, nombres ni clientes inventados. Las burbujas de chat no llevan texto.
- **Imágenes de apoyo:** todas son material publicado en habita.pe (panel en portátil, asistente IA «Habby», dron sobre Cusco, fotografía de inmuebles, casas). Fuente en assets/img/FUENTES.txt.
- **Isotipo:** trazado como SVG a partir del PNG oficial, con las coordenadas medidas píxel a píxel, para animarlo nítido. El wordmark es el PNG oficial (escalado ×2 con Lanczos).
- **Formulario (escena 7):** ilustrativo, con campos genéricos y sin datos. Representa «completa nuestro formulario»; no es una captura real.

## Qué se midió y qué solo se miró
- `npx hyperframes check`: pasa. Queda 1 aviso aceptado: «ÚNETE» toca el borde superior de la zona segura en algún fotograma de la animación de escala; en los snapshots queda por debajo de 288 px una vez aterriza.
- Voz: −14,9 LUFS integrados, pico −1,5 dBTP (ebur128). **No se ha escuchado**: solo se midió y se transcribió de nuevo. Las 95 palabras están presentes y en orden después del montaje.
- Snapshots revisados en 3 pases (05_revision/snapshots/v001-pase1..3).

## Plano más débil y mejoras posibles
- Escena 5: la silueta (u2net) deja un halo verdoso fino en los bordes de la chaqueta y una mancha en la rodilla derecha sobre el fondo negro. Con más tiempo: un matte de mejor calidad o un fondo menos contrastado.
- Escena 4A: la foto del portátil es de 1280 px y se ve algo blanda a 960 px de ancho.
- Escena 3: las tarjetas de imagen del panel son bajas (240 px). Una versión con la imagen a sangre completa ganaría impacto.

## Sin música
No se añadió música porque no se proporcionó ni se pidió (regla del CLAUDE.md del proyecto).

## v002 — tomas de apoyo del usuario (TOMAS-DE-APOYO, copiadas a brutos/reel-habita_tomas-apoyo)
Grabaciones reales de la plataforma Habita.pe en portátil (iPhone 4K 60 fps, recortadas a 1080x1920 30 fps en assets/video/broll):
- Escena 3: TASACIONES → listados (IMG_3714); ANÁLISIS de mercado → mapa con pines (IMG_3716, sustituye a la gráfica dibujada); INTELIGENCIA artificial → «Insights de IA» (IMG_3729).
- Escena 4 (solo audio): «Un CRM» → lista real de leads a sangre (IMG_3727); «y chatbots» → chat de Habby AI (IMG_3737).
- Escena 6 (solo audio): «un equipo que te acompaña» → portada «…una red diseñada para crecer contigo» (IMG_3720).
- Sin usar: IMG_3708, 3718, 3722 y 3730, para no repetir ni saturar el ritmo.
Las pantallas tienen reflejos del cielo; se dejaron con un ajuste leve de contraste y saturación porque son reales.
Medido en v002: −12,0 LUFS integrados, pico −1,3 dBFS.

## v003 — mezcla con la otra edición (REFERENCIAS/version-whatsapp/otra-edicion.mp4) y vacíos negros rellenados
Tomado de la otra edición: estructura numerada «BENEFICIO 01–04», tomas de plataforma a sangre, cierre con llamada a la acción (pregunta, «Completa el formulario», habita.pe).
Se descartaron sus imágenes de stock (chat de reparto en inglés, sala de formación, oficina con personas): no son de Habita.pe y podrían leerse como su equipo o sus instalaciones (regla 9).
Conservado de la nuestra: tipografía cinética, construcción del isotipo, texto detrás del protagonista, formulario animado, subtítulos en cinta.
- Escena 3: el panel negro ahora es vídeo a sangre (listados, mapa, Insights de IA) con degradado para el texto.
- Escena 4: degradado más ligero abajo; etiqueta «BENEFICIO 02 · GESTIÓN».
- Escena 5: el fondo negro tras MARKETING es la portada real de Habita.pe (IMG_3708), desenfocada y oscurecida.
- Escena 6: la tarjeta lleva tomas reales desde «capacitación» (IMG_3718, luego IMG_3720).
- Escena 8: cierre ampliado 1 s (45,6 s en total) para leer la llamada a la acción.

## v004 — pedido del usuario
- Chatbots: franja a todo el ancho (1080x420) con el clip del móvil de la otra edición (21,4–24,25 s, recortado a la zona de burbujas, sin sus textos quemados; cámara lenta 0,8x).
- Respaldo legal y equipo: tomas de personas de la otra edición (formación 31,15 s, firma 32,1 s, oficina 33,2 s), recortadas para evitar sus textos. Las pidió el usuario; son ilustrativas y no se presentan como instalaciones de Habita.pe.
- Siluetas de los segundos 8 y 28: máscara encogida 5 px, suavizada 2 px y promediada en 3 fotogramas (seg02/seg05_*_silueta_v2.webm). Desaparece el halo gris y verde del fondo.
- Fuente de 720p: algo más blanda que el resto al ampliarla.

## v005 — pedido del usuario
- Chatbots: chat a media pantalla (1080x960, arriba) con «y chatbots» en cinta negra; «que atienden las 24 HORAS por ti.» en la mitad verde.
- Capacitación, respaldo legal y equipo: franja de personas a todo el ancho (1080x676) con borde verde.
- Segundo 8: fondo «ecosistema tecnológico» dinámico, con la plataforma real (IMG_3714) clara y desenfocada, una retícula de puntos en movimiento y líneas verdes que conectan los 8 servicios con él. Etiquetas en pastilla blanca para que se lean.
- Color pastel como la referencia: exposición +0,14, contraste −0,14, altas luces −0,18, sombras +0,22, saturación −0,12 y temperatura −0,05 (media-treatment), aplicado a todas las tomas del protagonista y a sus siluetas.

## v006 — tipografía de la referencia (pedido del usuario)
Se toma de REFERENCIAS/version-whatsapp/otra-edicion.mp4 el estilo de letra de títulos y subtítulos. Se sustituyen League Gothic, Inter y los subtítulos en cinta de la v005.
- **Familia:** Poppins en todo el vídeo, incluida en HyperFrames. Es la sans geométrica que se ve en la referencia; la familia exacta no está confirmada.
- **Subtítulos:** la frase va en blanco, Poppins 700 a 52 px, sin caja y con sombra suave. La palabra clave va debajo, grande (102–140 px según su ancho), en minúsculas, Poppins 800, con degradado verde (#8af5a6 → #3bd06a → #15993f) y un halo suave. Entra cuando se pronuncia, según palabras_final_corregidas.json.
- **Títulos de beneficio:** «BENEFICIO» en Poppins 500 de 28 px con tracking .5em, y el número 01–04 grande en degradado verde, como en la referencia. Se quitan las coletillas «· TECNOLOGÍA», «· GESTIÓN» y «· RESPALDO».
- **Palabras grandes:** agente, inmobiliario, tasaciones, análisis, inteligencia, CRM, procesos, marketing, únete y creciendo pasan a Poppins 800 en minúsculas. La palabra clave lleva el degradado verde; las palabras de apoyo van en blanco o tinta.
- **Fondo blanco:** el degradado se oscurece (#45d873 → #107a34) para mantener el contraste.
- **Escenas 2, 7 (tarjeta) y 8:** solo cambia la familia, de Inter a Poppins.
- **Sin cambios:** montaje, voz, tomas, tiempos de escena y texto de los subtítulos.
- **GSAP:** ahora se carga desde una copia local (assets/vendor/gsap.min.js). El entorno de la nube no tiene acceso a cdn.jsdelivr.net.
- **Control:** `hyperframes check` sin errores ni avisos. Snapshots en 05_revision/snapshots/v006 y v006b.

## v007 — efectos de sonido (pedido del usuario: «marcados, tipo reel»)
- 106 efectos sintetizados (sin muestras de terceros, ver 02_recursos/audio/sfx/FUENTE.txt), sincronizados con las animaciones de cada escena y con las palabras clave de la transcripción:
  - whoosh en transiciones, barridos e iris;
  - impacto grave en «agente», los BENEFICIO 01–04, «CRM», «24 HORAS» y «únete»;
  - pop en cada palabra clave verde;
  - tics en los servicios del ecosistema, los nodos de procesos y el contador 00→24;
  - golpe de cámara en los punch-in;
  - abanico de fotos, clic del botón del formulario y brillo del logo en el cierre.
- Mezcla: los efectos van unos 11 LU por debajo de la voz. La voz sigue siendo el elemento principal (−12,0 LUFS integrados, pico −1,0 dBFS con limitador).
- Música: no se ha añadido. Queda pendiente de que el usuario aporte una pista con licencia.
- Los efectos no se han escuchado: solo se midieron. Hay que revisarlos a oído.
