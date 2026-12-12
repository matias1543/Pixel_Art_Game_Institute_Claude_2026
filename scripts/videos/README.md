# Generador de los videos de las clases

Código con el que se hicieron los [videos](../../videos/README.md): dibujo a 320×180 ampliado ×6, voz sintética, subtítulos y música chiptune generada.

* `motor.py`: lienzo, mascota Pixi, subtítulos, voz y render con ffmpeg
* `plantilla.py`: escenas genéricas (portada, imagen o GIF del repositorio, tarjetas, cierre)
* `guiones_pa.py`: los guiones de PA01 y PA03 a PA17 · `pa02.py`: el video de PA02, hecho a mano
* `render_todos.py`: renderiza los que falten

Requisitos: Python 3 con `pillow`, `numpy`, `opencv-python`, `soundfile`, `num2words` y `kokoro-onnx` (con los archivos `kokoro-v1.0.int8.onnx` y `voices-v1.0.bin` de su repositorio en GitHub), `ffmpeg`, y las fuentes libres Nunito y Pixelify Sans (Google Fonts, licencia OFL) en una carpeta `fonts/`. Las rutas de los archivos están al principio de `motor.py` y `plantilla.py`.
