# Herramientas de revisión

Programas pequeños que se usan en todos los vídeos. Están aquí para que sirvan en cualquier sesión, cuenta u ordenador.

| Archivo | Para qué | Uso |
| --- | --- | --- |
| `cuadros_sueltos.py` | Busca fotogramas dañados sueltos. Debe dar `sospechosos: []` | `python3 herramientas/cuadros_sueltos.py video.mp4 hoja.jpg` |
| `saltos.py` | Más fino: destellos de un solo fotograma por zonas. También salen movimientos rápidos normales, así que hay que mirar la hoja | `python3 herramientas/saltos.py video.mp4 hoja.jpg` |
| `hoja_video.py` | Hoja de contactos de un vídeo | `python3 herramientas/hoja_video.py hoja.jpg 12 video.mp4 210 6 34 62 …` (columnas, vídeo, ancho, fotogramas) |
| `hoja_capturas.py` | Hoja con la última tanda de `hyperframes snapshot`. Se ejecuta dentro de `03_escenas/reel` | `python3 ../../../../herramientas/hoja_capturas.py hoja.jpg 6` |
| `transcribir_parakeet.js` | Transcribe con tiempos por palabra; también sirve para comprobar que la mezcla final se entiende | ver abajo |
| `medir_voz.py` | Nota de calidad de la voz (DNSMOS). Necesita `pip install speechmos onnxruntime librosa` | `python3 herramientas/medir_voz.py voz.wav@0+9` (desde el segundo 0, 9 s) |

Los de Python necesitan `numpy`, `opencv-python` y `Pillow`, y FFmpeg.

```bash
# Parakeet: antes hay que haber usado una vez `npx hyperframes transcribe`, que descarga el modelo
ffmpeg -i toma.mp4 -ac 1 -ar 16000 toma.wav
LD_LIBRARY_PATH=/root/.cache/hyperframes/optional/sherpa-onnx-node@1.13.8-linux-x64/node_modules/sherpa-onnx-linux-x64 \
  node herramientas/transcribir_parakeet.js carpeta_salida toma.wav
```

Si Whisper no compila en la nube (fallo de AMX), se compila aparte con `-DGGML_NATIVE=OFF -DGGML_AVX=ON -DGGML_AVX2=ON -DGGML_AMX_TILE=OFF -DGGML_AMX_INT8=OFF -DGGML_AMX_BF16=OFF` desde `/root/.cache/hyperframes/whisper/whisper.cpp`.
