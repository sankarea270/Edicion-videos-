# Vídeo 3 · v001

## Pedido del cliente

- Material: T1V3, T2V3, T3V3 y «Summer Fever» («siguiendo el flujo de siempre»).
- Después llegó T2V3_1: «Este clip faltaba, únelo y ordénalo; mejora los diseños, transiciones, efectos y más; toma de
  referencia Habita y Prestaclick: tienen estilos y animaciones, pero en la academia falta eso».

## Montaje (edl.json, 22,16 s)

| Tramo | Contenido | Duración |
| --- | --- | --- |
| T1V3 | «Yo, Miguel Ugarte, el zorro de física, te doy tres ventajas para matricularte en High Academy.» | 5,69 s |
| Meme | Patacláun «¡La curiosidad me está matando!» (frase completa, solo su voz) | 1,64 s |
| T2V3_1 | «Número 1. Profesores top con alto nivel académico.» (clip 4K añadido; sustituye al tramo 720p de T2V3) | 3,59 s |
| T3V3 | «Número 2, fichas y boletines actualizados.» | 3,24 s |
| Cierre | Cierre de 8 s del vídeo 2 v014+ (aprobado), igual | 8 s |

- Cortes en frases completas, con los tiempos de cada palabra medidos por energía (`alinear_palabras.py`).
- Solo existen las ventajas 1 y 2. No se inventa la 3 ni se muestra ninguna lista de tres.

## Diseño (construir_v001.py)

De Habita y Prestaclick se toman solo las técnicas de animación. Colores, tipografía, logo y cierre son de High Academy.

- **Subtítulos:**
  - Siguen el estilo del vídeo 1: Poppins 800 blanco con la palabra clave en amarillo.
  - Ahora aparecen palabra a palabra, en el instante en que se dicen; cada palabra sube con desenfoque.
  - Llevan detrás un velo oscuro suave para leerse sobre la camiseta blanca (contraste ≥ 3:1 en el check).
- **Palabras grandes detrás de la cabeza:** «el ZORRO» y el logo.
  - Las letras suben con desenfoque y escala, una a una.
  - La etiqueta amarilla «el» se abre como caja.
  - La silueta de T1 se recortó solo hasta el cuello con `limpiar_cabeza.py` (detección de cara y elipse), porque rembg
    pegaba a la cabeza el escudo «I.E.P.» del cartel.
- **Medallas de número (3, 1, 2):**
  - Disco con el color de la marca y cifra blanca.
  - Órbita punteada que gira y 8 rayos con los 8 colores del logo.
  - La etiqueta amarilla «número» acompaña a la 1 y la 2.
  - «3 VENTAJAS» va como cabecera por encima de la cabeza; con el golpe de zoom la cabeza tapaba las letras.
- **Baldosas 3D con icono de línea que se dibuja:**

  | Palabra | Icono | Movimiento |
  | --- | --- | --- |
  | «física» | átomo | las órbitas giran |
  | «matricularte» | matrícula con check | — |
  | «Profesores» | birrete | — |
  | «alto nivel» | barras | las barras crecen |
- **Folletos reales en T3:**
  - Marcos de enfoque que los siguen fotograma a fotograma (`seguir_fichas.py`, correlación de plantilla).
  - En «actualizados», un sello amarillo con las flechas de actualizar, que gira.
- **Logo de High Academy** detrás de la cabeza en «High Academy», con confeti de estrellas de 8 puntas en los colores del logo.
- **Transiciones con razón:**
  - Golpe de zoom con destello: T1 → meme.
  - Franjas diagonales con los 8 colores del logo: meme → ventaja 1.
  - Barrido rápido con desenfoque: ventaja 1 → ventaja 2.
  - Iris con la estrella de 8 puntas, amarilla y blanca: → cierre.
- **Cámara:** en mano suave y golpes de zoom sobre la cara en «ventajas», «top» y «actualizados».

## Audio (mezcla_v001.py)

- Voz: +3 dB, con el tratamiento del vídeo 2.
- Música del usuario:
  - Suena desde el primer fotograma, a la voz −12 dB.
  - En silencio durante el meme.
  - En el cierre sube +6 dB y salta 22 compases, para que su final real caiga dentro del cierre.
- Efectos sintetizados `sfx_v001`: 31 efectos en los instantes de las animaciones (`momentos_v001.json`).
- Meme: solo su voz, igualada a la del profe.
- Medida: −13,7 LUFS integrados y pico −1,5 dBFS.
- Sonoridad por tramos: T1 −12,3 dB, meme −12,3 dB, ventajas −11,7 dB, cierre −14 dB.

## Control de calidad

- `npx hyperframes check`: 0 errores. Quedan 6 avisos aceptados:
  - meme y su fondo desenfocado: mismo vídeo dos veces, a propósito;
  - acercamiento del cierre: desborde intencionado;
  - dos tweens solapados del logo del cierre: cierre aprobado sin cambios;
  - «Yo, Miguel Ugarte» se lee 0,86 s: va al ritmo de la voz;
  - la última línea queda 1,56 s antes del cierre: el cierre de 8 s hace de final.
- Snapshots revisados en todos los momentos clave. Errores corregidos antes del render:
  - la estrella del iris se veía sobre la cara durante T3;
  - la medalla «2» no salía;
  - «VENTAJAS» quedaba tapada por la cabeza;
  - la cabeza tapaba «Academy» del logo;
  - la baldosa de la matrícula tapaba la última letra del subtítulo;
  - los marcos de los folletos estaban desplazados (ahora siguen los folletos fotograma a fotograma).
- Render: `--quality delivery --crf 12` → `04_versiones/v001.mp4`.
  - Vídeo: H.264, 1080×1920, 30 fps, 22,17 s, ~19,3 Mbps.
  - Sonido del render: −13,7 LUFS y pico −3,7 dBFS (AAC).
  - Revisado fotograma a fotograma en 16 momentos clave.
