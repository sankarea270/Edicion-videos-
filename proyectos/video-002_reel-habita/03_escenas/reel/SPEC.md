# SPEC — Reel Habita.pe «Únete al equipo» (v001)

GOAL:    Un agente inmobiliario entiende en 44 s qué le da Habita.pe y siente que unirse es el siguiente paso de su carrera.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, vertical 9:16 (Reels / TikTok / Shorts).
TIME:    44.6 s x 30 = 1338 frames. Sin música (no se ha proporcionado). Voz única: assets/audio/voz.wav (-14.9 LUFS, -1.5 dBTP).

SOURCE:  Material grabado T1–T7 (brutos/reel-habita_material-grabado). T4 y T6: solo audio (la imagen es una mano).
         Cortes por transcripción palabra a palabra (01_transcripcion/palabras_final_corregidas.json). EDL: ../../edl.json.
REFERENCIA: REFERENCIAS/pinterest — video01 (tipografía gigante detrás del protagonista, palabra clave en color),
         video04 (condensada blanca sobre exterior soleado, tarjeta informativa, cierre con logo sobre color de marca),
         video02/03 (fondos blancos limpios con un objeto protagonista).

LOOK:    Medio = «cartel editorial sobre documental exterior».
         - Suelo gráfico: papel blanco #FFFFFF y tinta negra #0F110F. Escenas oscuras: #0F110F plano (nunca degradado).
         - Acento único: verde Habita #23A74F (muestreado del logo oficial). Solo en UNA palabra/forma por plano.
         - Azul #2A98D5 solo dentro del logo oficial, nunca como color de interfaz.
         - Display: League Gothic 400, 300–520 px, tracking -1%, mayúsculas, siempre como bloque que llena ≥70% del ancho.
         - Texto: Inter 800 (subtítulos 58 px) / Inter 600 (etiquetas 34 px) / Inter 900 (titulares 84 px).
         - Subtítulos = cinta editorial: caja negra #0F110F por línea, radio 4 px, padding 10/20 px, texto blanco;
           palabra clave en cinta verde. Sin contornos, sin sombras exageradas, sin píldoras.
         - Fotografías: material real de habita.pe en tarjetas con radio 18 px y sombra 0 24px 60px rgba(0,0,0,.35).
OBJECTS: protagonista (siempre con la cara visible), logo oficial Habita.pe (isotipo trazado del PNG oficial + wordmark PNG),
         portátil con panel inmobiliario, asistente IA «Habby», dron sobre Cusco, fotógrafo de inmuebles, casa con piscina
         (todas de habita.pe), formulario (ilustrativo, sin datos), burbujas de chat (sin texto inventado).
MOTION:  Llegadas expo.out 0.45–0.6 s; salidas power3.in 0.25 s (40–50% de la entrada); cámara power2.inOut 0.6 s;
         palabras escalonadas 0.07 s; letras 0.035 s. Títulos quietos al aterrizar. Reencuadres = cortes de escala en
         la palabra clave. Transiciones (5 tipos con causa): inundación de color, iris desde el sujeto, cambio con
         desenfoque, «el objeto se convierte en el mundo» (casa del logo), corte duro con punch-in.
SAFE:    Todo texto en x 120–888, y 288–1248 (x ≤ 780 por debajo de y 840). Subtítulos con borde inferior ≤ 1248.

SHOTS (segundos del montaje):
 S1 0.00–4.47   T1. Gancho: cara visible en el fotograma 0 + «¿ERES» ya en pantalla. «AGENTE» gigante detrás de él,
                «INMOBILIARIO» en cinta verde. Punch-in en «carrera» y en «nivel». Sale con inundación blanca desde abajo.
 S2 4.47–10.83  T2. Blanco: el logo se construye (barras azules caen, casa verde sube, wordmark se revela) en «Habita.pe».
                El logo sube y aparece la silueta de él sobre blanco; en «ecosistema tecnológico» los 8 servicios que nombra
                el propio guion orbitan detrás de él. Iris desde su pecho de vuelta al exterior en «potenciar».
 S3 10.83–17.03 T3. Pantalla dividida: panel negro arriba con la idea activa (League Gothic) + prueba visual;
                él abajo. Tasaciones (casa + barrido de escaneo), análisis de mercado (línea que se dibuja, sin cifras),
                IA (imagen «Habby» de habita.pe).
 S4 17.03–24.57 T4 (solo audio). «CRM» gigante bajo la foto del portátil + filas de clientes abstractas → inundación blanca:
                procesos conectados por una línea verde → suelo verde: burbujas de chat, «24 HORAS» que cuenta 00→24.
 S5 24.57–30.50 T5. Exterior → el fondo se vuelve negro tras su silueta: «MARKETING» gigante detrás; luego fotos reales
                (dron, fotógrafo, casas) se abren en abanico detrás de él en «tus propiedades».
 S6 30.50–35.43 T6 (solo audio). Blanco editorial: Capacitación / Respaldo legal / Un equipo que te acompaña se apilan
                (la línea anterior pasa a gris). «creciendo»: la casa verde del logo crece hasta llenar el cuadro.
 S7 35.43–41.97 T7. Iris desde el verde al exterior. «ÚNETE» gigante detrás de él; tarjeta de formulario sube sin
                tapar la cara en «completa nuestro formulario»; punch-in final en «crecer con nosotros».
 S8 41.97–44.60 Cierre en blanco: logo oficial completo + «Únete al equipo». Se sostiene 2.6 s.

BANNED:  vacío oscuro con elementos pequeños; glow, neón, partículas, destellos; degradados morados/azules; tarjetas de cristal;
         píldoras/chips; etiquetas «01/02»; todo centrado y entrando con fade+slide-up; títulos que se mueven mientras se leen;
         tres tarjetas en fila; logo pegado en una esquina; estética CapCut (contornos, emojis, rebotes, karaoke);
         cifras, nombres o datos inventados; transiciones sin causa.
QA:      t=0.0 (miniatura: cara + «¿ERES»), 1.5 (AGENTE detrás 30–55% tapado), 5.6 (logo completo), 8.2 (ecosistema),
         13.0/15.0/16.5 (split), 18.0/20.0/23.0 (S4), 28.0/29.8 (S5), 33.5/35.2 (S6), 37.0/39.5/41.5 (S7), 43.5 (cierre).
