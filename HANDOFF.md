# Continuidad de trabajo (para retomar en otra cuenta o sesión)

Rama: `claude/serene-gates-s9izef` · Repositorio: `sankarea270/Edicion-videos-`
Lee primero `CLAUDE.md` (reglas permanentes) y `COMO-TRABAJAR.md` (cómo trabajar y estado de los proyectos).

## Estado de los vídeos

| Vídeo | Proyecto | Entregado en `entregas/` | Notas |
| --- | --- | --- | --- |
| 2 · Reel Habita.pe | `proyectos/video-002_reel-habita/` | `reel-habita_v008.mp4` | Aprobado. `reel-habita_v005.mp4` sigue como anterior. |
| 3 · Plan de referidos | `proyectos/video-003_material-v3/` | `video-03_habita-plan-referidos_v011.mp4` | **TERMINADO** (el usuario lo da por entregado y acabado, 18-12-2026). v011 entregada; v012 quedó en revisión (voz +15 %). v011: 0:03.4 y 0:03.8 sonidos cambiados; v009 también en entregas. Antes: **Aprobado v009** (referencia 6, tipografía ref. 1 en verde, tomas Mixkit, tarjeta de cierre del cliente, música y efectos del usuario + carpeta Drive «SFX 1», efectos a «40 de 60»). Generador `construir_v009.py`, audio `02_recursos/audio/mezcla_v010.py`. Pendiente: T1 con color (el arranque usa T1 sin color). |
| 1 · Vídeo 1 (montaje final del usuario) | `proyectos/video-001_montaje-final/` | — | **v010 en revisión** (19-12-2026; carrusel en cilindro recto y sincronizado como la referencia 9, tarjetas 9:16 separadas, números 1-2-3 simétricos, «usamos IA» rehecho con contorno suave; carrusel en cilindro según ref. 9, 7 tarjetas sin borde, sonido nuevo en «tres errores»; interior latino en 0:08, carrusel en órbita con borde verde y sin piscinas; casa a pantalla completa en 0:07, transición nueva en 0:21, métricas rediseñadas, voz +2,5 dB). Vídeo COMPLETO hasta 0:59 (pedido del usuario) + imagen de cierre en 0:59: casa en 0:07, marketing en 0:19, transición nueva en 0:21, métricas en 0:27, música Mixkit y 85 efectos. Ver su `LEEME.md`. |
| 1b · Vídeo 1 material V1 | `proyectos/video-001_material-v1/` | — | **v005 en revisión** (termina en 0:29 con la tarjeta final; casa en 0:07, marketing en 0:19, logo nuevo, métricas animadas ilustrativas, música Mixkit «Motivating Mornings», efectos +3,5 dB; generador `construir_v005.py`, audio `mezcla_v004.py`). Antes: v004 (3 sin tocar la cara, efectos y música −2 dB; música del usuario, efectos igualados, cierre con imagen del usuario, tomas de apoyo Mixkit). Generador `03_escenas/reel/construir_v005.py`, audio `02_recursos/audio/mezcla_v003.py`. Notas `05_revision/NOTAS_v002.md`. |
| 2b · Vídeo 2 material V2 | `proyectos/video-002_material-v2/` | — | **ENTREGADO v005** (`entregas/video-02_habita-material-v2_v005.mp4`, aprobado 19-12-2026) (sin estrellas decorativas; correcciones 18-12: «agente» sin tapar rostro, CRM en portátil, chat cliente→Habita, 3 imágenes del usuario, isotipo centrado al ombligo, efectos/música −2 dB, voz +2 dB). Generador `03_escenas/reel/construir_v005.py`, audio `02_recursos/audio/mezcla_v003.py`. Notas `05_revision/NOTAS.md`. |
| 4 · Encuentra tu propiedad | `proyectos/video-004_material-v4/` | `reel-encuentra-tu-propiedad_v002.mp4` | Aprobado. Historial en `NOTAS.md`. |

Imagen de cierre oficial de Habita desde el 22-12-2026: `MARCA-HABITA/cierre/cierre-habita.png` (ver `MARCA-HABITA/LEEME.md`). Vídeo 1: correcciones v011 recibidas el 22-12-2026 (ver `proyectos/video-001_montaje-final/LEEME.md`).
**Vídeo 1 NUEVO (sustituye las correcciones v011):** `proyectos/video-005_video01-tomas-color/`, v003 **APROBADO** (23-12-2026) → `entregas/video-01_habita-tomas-color_v003.mp4` (188 MB, no cabe en GitHub; en git va `…_v003_ligero.mp4`, 1080×1920, 85 MB). Hecho desde cero con las tomas colorizadas, música «Funky», fotos, anuncios y cierre del usuario; del trabajo anterior solo tomas de apoyo y tipografía. Notas en su `NOTAS.md`. Vídeo 2: **v006 en revisión** (23-12-2026) con el mismo sistema visual y niveles de audio; notas `proyectos/video-002_material-v2/05_revision/NOTAS_v006.md`.

Formato: vertical 1080×1920 (reel). `CLAUDE.md` pide horizontal por defecto; el usuario pidió reels, así que se mantiene vertical.

## Espacio Prestaclick (cliente nuevo)
Carpeta `PRESTACLICK/` separada de Habita: `CLAUDE.md` propio, `MARCA/` (logos, paleta #021242 #002BE8 #DEF989 #CAD2F8 #F8F7F4,
tipografía Rubik, imagen de cierre que va al final de cada vídeo), `REFERENCIAS/ref01` y `ref02`, `brutos/`, `proyectos/`, `entregas/`.
Vídeo 1 (`PRESTACLICK/proyectos/video-001_prestaclick/`): **v007 en revisión** (sin subtítulos, rótulos secundarios a la altura del ombligo). Historial en su `NOTAS.md`.
Vídeo 2 (`PRESTACLICK/proyectos/video-002_prestaclick/`): **v003 en revisión** (21-12-2026; consola en lugar de audífonos, arco de iconos simétrico, música del usuario «The Mountain – Beach Vibes», render en alta calidad CRF 12). Antes v002 APROBADO → `PRESTACLICK/entregas/prestaclick_video-002_v002.mp4`. Notas en su `NOTAS.md`.
Vídeo 3 (`PRESTACLICK/proyectos/video-003_prestaclick/`): **v002 en revisión** (21-12-2026; consola en lugar de audífonos en la cinta, música del usuario «Dance Upbeat Pop» de Kulakovka, voz +4 dB con EQ y compresión, render en alta calidad CRF 12). Antes v001 (mismo estilo de marca, animaciones y efectos nuevos sintetizados, música Mixkit 140). Notas en su `NOTAS.md`.
Vídeo 4 (`PRESTACLICK/proyectos/video-004_prestaclick/`, «¿Tienes una cuota por pagar?»): **v002 en revisión** (22-12-2026; música del usuario «Summer Fever» de Twisterium, voz +4 dB con EQ y compresión como el vídeo 3 v002, imagen igual, render en alta calidad CRF 12). Antes v001 (mismo estilo de marca, animaciones y transiciones nuevas, música pro Mixkit 726 y 39 efectos Mixkit que no se habían usado). Notas en su `NOTAS.md`. Pedido del cliente: efectos de sonido distintos en cada vídeo.
Vídeo 5 (`PRESTACLICK/proyectos/video-005_prestaclick/`, «¿Necesitas un poco de dinero extra?»): **v002 en revisión** (22-12-2026; sin la animación de la «P» del isotipo en 0:24 —fundido crema al cierre—, música del usuario «Pop Pop Music» de Gr0za, voz +4 dB con EQ y compresión, render en alta calidad CRF 12). Antes v001 APROBADO (20-12-2026) → `PRESTACLICK/entregas/prestaclick_video-005_v001.mp4`. Música Mixkit 33 y 46 efectos Mixkit que no se habían usado en los vídeos 1–4. Notas en su `NOTAS.md`.
Vídeo 6 (`PRESTACLICK/proyectos/video-006_prestaclick/`, «Préstamo rápido y con tranquilidad»): **v002 en revisión** (22-12-2026; música del usuario «Upbeat Pop Music» de Ikoliks_aj, voz +4 dB con EQ y compresión, imagen igual, render en alta calidad CRF 12). Antes v001 (20-12-2026) → `PRESTACLICK/proyectos/video-006_prestaclick/04_versiones/v001.mp4`. Música Mixkit 173 «Better Times are Coming» y 50 efectos Mixkit nuevos (ninguno de los vídeos 1–5); animaciones y transiciones nuevas (tijera, reloj, diafragma, ondas, bóveda, franjas). T5V6 no se usa: duplicado exacto de T4V6. Detalle en su `NOTAS.md`.

## Espacio High Academy (cliente nuevo, 18-12-2026)
Carpeta `HIGH-ACADEMY/` separada: `CLAUDE.md` propio, `MARCA/` (logo transparente y con disco blanco, paleta medida del logo,
imagen de cierre `cierre/cierre-high-academy.png` que va al final de cada vídeo), `brutos/video-001/` (T1–T4, 720p vertical).
Vídeo 1 (`HIGH-ACADEMY/proyectos/video-001_high-academy/`): **v005 APROBADO** → `HIGH-ACADEMY/entregas/high-academy_video-001_v005.mp4` (no se sube a git).
Vídeo 2 (`HIGH-ACADEMY/proyectos/video-002_high-academy/`, profe Miguel Monroy, historia): **v016 en revisión** (21-12-2026; = v015 con el meme 1 sin imagen congelada —final ralentizado— y render en alta calidad CRF 12; notas `05_revision/NOTAS_v016.md`). Antes v015 (21-12-2026; = v014 sin el meme 2 «El futuro es hoy», pedido del cliente; T2 pasa directo a T3; notas `05_revision/NOTAS_v015.md`). Antes v014 (21-12-2026; = v013 aprobada + cierre de 8 s con acercamiento y logo animado; notas `05_revision/NOTAS_v014.md`). Antes v013, aprobada por el cliente («perfecto») (21-12-2026; vuelta al estilo del vídeo 1 tal cual —funciones copiadas de su construir_v005.py—, memes a lo ancho sobre su fondo desenfocado, música del usuario desde el primer fotograma y +3 dB; notas `05_revision/NOTAS_v013.md`). Antes v012 (21-12-2026; los dos memes a pantalla completa vertical, con cámara en mano y subtítulos arriba; notas `05_revision/NOTAS_v012.md`). Antes v011 (21-12-2026; meme 2 cambiado a «El futuro es hoy, ¿oíste, viejo?», meme 1 sin la toma ajena del final, cámara en mano, whip pan / zoom / franjas, fugas de luz, 43 efectos; notas `05_revision/NOTAS_v011.md`). Antes v010 (21-12-2026; memes de la recopilación de YouTube del usuario —187 escenas transcritas en `02_recursos/memes_recopilacion/`—: Derbez «¡Ah, caray! Eso sí me interesa.» y Megamente «¡Lo logró, señor! ¿Lo logré?»; efectos modernos de ref04 sobre el estilo del vídeo 1; música del usuario y efectos sintetizados; notas `05_revision/NOTAS_v010.md`; el modelo de voces Kim_Vocal_2.onnx no está en git). Antes v009 (20-12-2026; memes peruanos nuevos de Pinterest, sin groserías: policía «¿Usted cree que esto es una payasada?» y *Al fondo hay sitio* «¡Señor Peter, a bailar!»; movimiento de la referencia `HIGH-ACADEMY/REFERENCIAS/ref03` —palabras que se completan letra a letra, barridos con desenfoque— con el aspecto del vídeo 1 tal cual). Notas `05_revision/NOTAS_v009.md`. Antes: v008 (memes niño «¿Qué pasa, causa? ¡Gaaa!» y «¡Papi! ¿Qué haces aquí?»). Regla del cliente: los memes se cortan en frases completas. Reglas del cliente: el estilo de High Academy es el del vídeo 1 tal cual; para legibilidad solo cambiar el color (sin resplandor, sin fondos, sin bordes); memes distintos a los de vídeos anteriores. Regla: el estilo de High Academy es el del vídeo 1; no usar el de Prestaclick.
Vídeo 3 (`HIGH-ACADEMY/proyectos/video-003_high-academy/`, profe Miguel Ugarte, «el zorro de física»): **v005 en revisión** (22-12-2026; v004 «perfecto, solo esto»: meme de Luisito «¡Ahora sí viene lo chido!» —archivo de TikTok enviado por el usuario— tras «y un ambiente motivador» (seg 8 en 20,64 s, mismo formato que el meme de Patacláun) y música 2,5 dB más baja; `montar_v005.py`, `edl_v005.json`, `construir_v005.py`, `mezcla_v005.py`; notas `05_revision/NOTAS_v005.md`). Antes v004 (22-12-2026; pedido: «cambia los iconos que acompañan a los textos —los números 1, 2 y 3 están bien—, otros tipos más dinámicos y profesionales, el 35 con otro formato, guíate de las referencias de Habita; baja un poquito la música y sube la voz». Cada apoyo con su propio formato: átomo de línea con luz, ficha de interfaz con check, birrete de línea, gráfico de barras, corchetes que se cierran en GRUPOS REDUCIDOS, cifra 35 con volumen que cuenta 0→35 junto a 35 figuras de alumno, destello, pin con trazo punteado y ondas en Cusco; voz +1,5 dB, música −1 dB; `construir_v004.py`, `mezcla_v004.py`; notas `05_revision/NOTAS_v004.md`). Antes v003 (21-12-2026; pedido sobre la v002 con captura de Pinterest «Numbers Moving Up – Smooth»: «cambia los números, un mejor marco dinámico, nada robótico, muy profesional todo» y «los iconos y animaciones de números y letras deben ser modernos como en las referencias»). Números en rombo rojo de la marca (verde para el 35) con marco que se dibuja y cifra que sube en una ventana difuminada (1→2→3 en «tres», vacío→1, 1→2, 2→3; tira 0…35); un solo sistema de curvas suaves (expo.out con desenfoque, sin rebotes, temblores ni giros lineales), palabras que se asientan como en la ref04, iconos como botones 3D de cristal (ref03 Prestaclick). Montaje, voz, música y cierre de la v002 (T1V3 → meme → «Número 1» → «Número 2» → «Número 3» → «No lo olvides…» → cierre 8 s). `construir_v003.py`, `mezcla_v003.py`; notas `05_revision/NOTAS_v003.md`. v002 superada por este pedido.

## Espacio AtuqCode (estudio del propio usuario, 23-12-2026)
Carpeta `ATUQCODE/` separada: `CLAUDE.md` propio con la marca sacada de la web (`atuqcode-web`): negro `#020307`, azul `#3d6cf0`, Hanken Grotesk, gato con `</>`.
Vídeo 1 (`ATUQCODE/proyectos/video-001_promo-servicios/`, promo de servicios, 35,8 s): v001 le gustó al usuario; **v002 navideña enviada el 23-12-2026, en revisión** (gorro, nieve, luces, «feliz navidad», cierre sin teléfono: solo web, Instagram, Facebook y Cusco). Al aprobarla, copiar `04_versiones/v002.mp4` a `entregas/`. Objetos 3D propios (Blender) en blanco y negro con acento azul,
según 4 referencias de Pinterest; voz de hombre sintética, música Mixkit 623 «Deep Urban». Generador `03_escenas/reel_v001/construir_v001.py`, audio `02_recursos/audio/mezcla_v001.py`,
3D en `02_recursos/3d/` (los fotogramas no están en git: se regeneran, ≈1 h 30). Notas en su `NOTAS.md`. Ladera y Forge son demos de portafolio, no clientes.

## Decisiones del usuario que hay que respetar
- Tipografía: la del vídeo 2 (Poppins 700/800, palabra clave en degradado verde con halo, subtítulos blancos sin caja). Para el vídeo 3 se usó la referencia 4 de Pinterest, solo en tipografía.
- Efectos de sonido: marcados, tipo reel. Volumen alto. Sonidos modernos (golpes graves, glitch, barridos, pitidos).
- Música: el usuario la pidió para el vídeo 3 v002 (Mixkit, licencia libre). Pixabay y Pexels bloquean la descarga automática; se usa Mixkit.
- No tocar el color de las tomas: el usuario las sube ya etalonadas.
- Brutos (`brutos/`, `MATERIAL-GRABADO/`) nunca se modifican. Los 4K no se suben a GitHub.
- Sin stock presentado como propio. Tomas de apoyo: las del usuario (web de Habita.pe y panel).
- Cada edición genera una versión nueva (vNNN); nunca se sobrescribe.

## Cómo retomar (comandos)
```bash
NODE_USE_ENV_PROXY=1 npx -y hyperframes@0.10.43 check       # dentro de .../03_escenas/reel
NODE_USE_ENV_PROXY=1 npx -y hyperframes@0.10.43 snapshot --at 1,5,10 -o ../../05_revision/snapshots/vNNN
NODE_USE_ENV_PROXY=1 npx -y hyperframes@0.10.43 render -o ../../04_versiones/vNNN.mp4
python3 construir.py          # regenera compositions/ e index.html desde edl.json
python3 ../../02_recursos/audio/sfx/generar_sfx.py ../../02_recursos/audio/sfx/sfx.wav
```
Las compositions se generan con `construir.py` en cada proyecto; si cambias el HTML a mano se pierde al regenerar.
Mezcla de audio (vídeo 4): voz `assets/audio/voz.wav` + `sfx.wav` con `volume=9dB` en el bus de efectos y limitador.

## Limitaciones del entorno (para la nueva cuenta)
- Node necesita `NODE_USE_ENV_PROXY=1`.
- El entorno debe permitir: `huggingface.co` (y CDNs de HF) para transcribir; `es.pinterest.com`, `i.pinimg.com`, `v1.pinimg.com` para descargar referencias.
- `cdn.jsdelivr.net` está bloqueado: GSAP va en `assets/vendor/gsap.min.js`.
- `birefnet-portrait` se queda sin memoria en este entorno; para recortes se usa `u2net_human_seg` o `isnet-general-use`.

## Pendiente
- Vídeo 4: si se quiere más volumen de efectos, subir otro paso (el bus está en +9 dB, la voz en 0 dB).
- Zonas seguras: quedan avisos menores en el borde superior/derecho (YouTube Shorts y TikTok).
- Música: pendiente de pista con licencia del usuario.
- Referencias de Pinterest: 1–5 y 6–8 en `REFERENCIAS/pinterest/partes/`.
