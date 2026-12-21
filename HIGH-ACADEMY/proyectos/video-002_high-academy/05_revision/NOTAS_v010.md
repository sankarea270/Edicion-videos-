# Vídeo 2 · v010 (28,2 s · −12,5 LUFS · pico −2,3 dBFS)

Pedido: «fragmenta cada escena; efectos más modernos (ref04) mezclados con el estilo del vídeo 1, moderno y llamativo; usa mi
música de fondo; efectos de sonido; los memes, acordes al caso».

- **Recopilación de memes** (YouTube phCOiNEjvQY): cortada en 187 escenas y transcrita palabra por palabra
  (`02_recursos/memes_recopilacion/`). Se descartaron las escenas con groserías.
- **Memes elegidos** (`montar_v010.py`, `edl_v010.json`), con la frase completa y los labios sincronizados:
  - tras «…la academia más exclusiva del Cusco»: Derbez, «¡Ah, caray! Eso sí me interesa.» (escena 79);
  - tras «…tu ingreso a la UNSAAC»: Megamente, «¡Lo logró, señor! ¿Lo logré?» (escena 80; «No me tiras…» queda fuera).
  - Suenan solo con sus voces (`separar_voz.py`), sin música debajo.
- **Imagen** (`construir_v010.py`): se mantiene el estilo del vídeo 1. De ref04 se añadió:
  - subtítulos cinéticos palabra a palabra con pesos mezclados;
  - «exclusiva», «UNSAAC» y EXCLUSIVOS en rojo, con un glitch RGB;
  - el logo junto a «academia»;
  - los memes en tarjetas 3D con brillo, sobre un fondo oscuro con grano, con su frase debajo;
  - transiciones con franjas de los colores de la marca.
- **Audio** (`mezcla_v010.py`):
  - la música del usuario arranca en el segundo 3,45 para que su final natural coincida con el final del vídeo;
  - 26 efectos modernos sintetizados (`sintetizar_sfx_v010.py`), sincronizados con cada animación y transición.
- **Comprobaciones:** `hyperframes check` sin errores. Quedan avisos ya conocidos de v009: zonas seguras de los titulares
  detrás de la cabeza, el contraste de «para que asegures» y el tiempo de «el».
