# SPEC — Reel Habita.pe «Plan de referidos» (video-003, v001)

GOAL:    En 32 s, quien conoce a alguien que vende una casa o un terreno entiende que puede referirlo a Habita.pe y ganar una comisión.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, vertical 9:16 (reel; el material está grabado en vertical y el plan sigue el del vídeo 2).
TIME:    29,10 s de voz (T1–T6) + 3,0 s de cierre = 32,1 s.
SOURCE:  00_fuente_1080/T1–T6, cortados por la transcripción (01_transcripcion/palabras_montaje.json, EDL en ../../edl.json).
         Tomas de apoyo reales de la plataforma (b_listados, b_crm, b_dashboard) y foto de casa publicada en habita.pe.
REFERENCIA: REFERENCIAS/pinterest, referencia 4 (pinterest_650066527509930192). **Solo se conserva su tipografía**:
         - Titular: palabra grande en mayúsculas, condensada y muy gruesa → **Anton** (OFL), blanca, a veces detrás de la persona
           (recorte con rembg) o rellena con una foto.
         - Conectores y subtítulos: serif cursiva elegante → **Cormorant Garamond Italic 600** (OFL), blanca, minúsculas.
         - Tarjeta: serif recta en versalitas espaciadas → **Cormorant Garamond 600**.

LOOK:    Exterior natural de Cusco, luz nublada. Blanco tipográfico sobre la imagen; verde Habita #23A74F solo como acento
         (palabra «GANAMOS», tarjeta y cierre). Tarjeta menta #E3F2E8 con banda #CDE8D6 y tinta verde profundo #0E3B22.
         Sombra de texto suave (0 10px 40px rgba(0,0,0,.25)), sin contornos ni cajas.
MOTION:  Titular Anton: entra con escala 1.15→1 + desenfoque 10→0 px en 0,35 s (expo.out) en la palabra exacta; sale en 0,2 s.
         Cursiva: fundido + 12 px en 0,3 s. Cámara: zoom lento 1.0→1.06 por toma; punch-in en las palabras clave.
SAFE:    Texto en x 120–960 por encima de y 840; x 120–780 por debajo (iconos de Reels/TikTok). Nada tapa ojos ni boca.

SHOTS (segundos del montaje):
 S1 0.00–4.57   T1 de pie. «¿Sabías que puedes» (cursiva) + GANAR / DINERO detrás de ella. «vender su PROPIEDAD?» sobre b_listados.
 S2 4.57–10.84  T2. AMIGO, → VECINO → o FAMILIAR (una palabra cada vez, a la altura del pecho). CASA rellena con la foto,
                «o TERRENO». OPORTUNIDAD detrás de ella.
 S3 10.84–14.15 T3 sentada. Logo Habita.pe en tarjeta blanca en «Habita.pe». «nuestro» + PLAN DE / REFERIDOS detrás de ella.
 S4 14.15–19.49 T4. Tarjeta «PLAN DE REFERIDOS» con dos pasos tal como los dice: 01 conéctanos con el propietario interesado
                en vender · 02 nosotros nos encargamos de todo el proceso (sobre b_crm, la plataforma real).
 S5 19.49–24.32 T5. «concretamos la VENTA» sobre b_dashboard. «una» + COMISIÓN detrás de ella. Sin cifras: no se dan importes.
 S6 24.32–29.10 T6 de pie. tú nos CONECTAS / nosotros nos ENCARGAMOS / y todos GANAMOS (verde). «¡Escríbenos aquí!».
 S7 29.10–32.10 Cierre en verde Habita: logo blanco, «Escríbenos», PLAN DE REFERIDOS, habita.pe.

BANNED:  cifras, porcentajes o importes de comisión (no los da la voz); clientes, ventas o casas presentadas como reales del vídeo;
         stock presentado como instalaciones de Habita.pe; contornos, emojis, karaoke; texto sobre la cara.
SOUND:   Voz limpia (paso alto 85 Hz, reducción de ruido suave, compresión 2.5:1, −14 LUFS). Efectos sintetizados
         (02_recursos/audio/sfx/generar_sfx.py) al nivel de la v008 del vídeo 2. Sin música (no se ha proporcionado).
