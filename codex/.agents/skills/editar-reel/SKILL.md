---
name: editar-reel
description: Edita un video vertical grabado de una persona hablando a cámara - corta silencios y tomas falladas, limpia el audio, pone subtítulos con el sistema de 4 capas, gráficos con función, b-rolls, efectos de sonido y entrega a -14 LUFS con control de calidad. Usar cuando pasen un video grabado para editar, subtitular, mejorar audio o clipear.
---

# Editar un reel grabado

**Antes de tocar nada leé** `..\MANUAL-MAESTRO-EDITOR.md` (secciones 2, 3, 4, 8, 9, 15, 16 y 19) y el perfil del creador en `..\perfiles\`. Si no tiene perfil, copiá `_PLANTILLA.md` y preguntá lo mínimo.

## Pasos
1. **Copiá el original** a `proyectos\<nombre>\` y trabajá sobre la copia. El original no se toca.
2. **Leer la toma** (plano, dónde está la cara, espacio libre): hoja de 8 cuadros con ffmpeg y miralos; si está instalado el Maestro Editor completo, `..\herramientas\Tipografia\leer_toma.py`.
3. **Transcribir**: `ffmpeg -i video.mp4 -ac 1 -ar 16000 audio.wav` y `herramientas\whisper\venv\Scripts\python.exe herramientas\whisper\transcribir.py audio.wav` → palabras con tiempo.
4. **Plan editorial** en lenguaje simple (formato, ritmo, subtítulos, gráficos, b-rolls, sonido) y mostralo antes del render largo.
5. **Cortes**: silencios > 0,35 s y tomas repetidas (queda la última completa); margen ≥ 0,1 s; nunca dentro de una palabra. Verificá con la transcripción del resultado.
6. **Audio**: `..\herramientas\DeepFilterNet\deep-filter.exe -D`, EQ de voz, `loudnorm=I=-14:TP=-1.5`. Ofrecé 2 versiones (suave/fuerte): vos no podés escuchar.
7. **Subtítulos**: sistema de 4 capas del manual (sección 4) — grupos de 2–3 palabras, palabra clave con color de acento, hook con golpe, nunca sobre la cara, zona segura x 60–940 / y 260–1480. **Nunca un subtítulo plano de ffmpeg/ASS.** Motor: `..\herramientas\Subtitulos\`.
8. **Gráficos y efectos**: uno a la vez, con función (número, lista, flecha, zoom de énfasis). Efectos propios: `..\herramientas\Efectos propios\LEEME.md`.
9. **Sonido**: `mezclar-sfx.mjs` (ver AGENTS.md); pocos y bajos. Música opcional, debajo de la voz.
10. **Render**: página HTML por cuadros sobre el video (cuadros del video a JPG + una página que compone subtítulos y gráficos según el tiempo) → ffmpeg. **El audio se mezcla aparte a WAV** y se une al final.
11. **Control de calidad** (AGENTS.md sección 7) + transcribir el MP4 final y comparar con los subtítulos.

## Sin filtros
El video de la persona va como vino: sin contraste, saturación, viñeta ni desenfoque. Solo blanco y negro cuando el momento lo pide.
