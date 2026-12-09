# Cómo una IA genera y edita videos (guía completa)

Método de Valentín Gómez (Value Labs), 08-12-2026. Escrita desde lo probado en una PC con Windows, sin GPU dedicada y ~8 GB de RAM. Las herramientas de video con IA cambian cada mes: lo marcado con *(verificar)* hay que revisarlo en la web oficial antes de usarlo.

---

## 1. Las piezas de un video
Todo video de redes tiene dos bandas, y una IA las arma por separado y al final las une:

| Banda | Qué tiene | Cómo la hace una IA |
|---|---|---|
| **Audio** (lo que se escucha) | voz (grabada o en off), música, efectos de sonido | texto a voz (TTS), transcripción para saber el segundo de cada palabra, mezcla y normalización |
| **Imagen** (lo que se ve) | la persona grabada, b-rolls, ilustraciones o personajes, **motion graphics** (textos, gráficos, partículas, transiciones), subtítulos | generación de imágenes/video con IA, animación por código, edición de video existente |

El **guion audiovisual** une las dos: una tabla con `segundos | lo que se dice | lo que se ve | texto en pantalla`. Todo video empieza ahí (ver skill `historia` para armarlo).

---

## 2. Las cuatro formas de que una IA "haga" un video
| Forma | Cómo funciona | Ventaja | Límite | Costo |
|---|---|---|---|---|
| **A. Video generativo** (text-to-video / image-to-video) | Un modelo (Veo, Kling, Seedance, Runway, Wan...) inventa los cuadros a partir de un texto o una imagen | movimiento real: personajes que caminan, giran, hablan | clips de 4–10 s, cuesta créditos, el personaje cambia entre clips, texto ilegible | pago o créditos diarios limitados |
| **B. Imágenes IA + movimiento por código** (lo que usamos) | Se generan imágenes fijas consistentes (Gemini) y el código las mueve: cámara, profundidad 2.5D, partículas, luz, transiciones | gratis, control total, personaje igual en todas las escenas, texto perfecto | el personaje no se mueve por sí mismo | gratis |
| **C. Motion graphics 100 % código** | HTML/CSS/JS (o Remotion, After Effects) dibuja todo: textos, interfaces, gráficos, íconos | precisión, marca exacta, infinitas variaciones | no hay "realismo" | gratis |
| **D. Edición de material existente** | La IA corta, limpia el audio, subtitula, agrega b-rolls y efectos sobre un video grabado | la persona real es lo que más convierte | depende de la grabación | gratis |

En la práctica se combinan: un reel puede ser D (persona) + C (gráficos encima) + A (un plano de apoyo generado).

---

## 3. Video generativo (forma A): el panorama a diciembre 2026 *(verificar precios y cupos)*
| Herramienta | Para qué es buena | Gratis |
|---|---|---|
| **Google Veo 3.1** (en **Google Flow**, labs.google/flow) | calidad general alta, audio nativo | Flow da **50 créditos por día** con cuenta de Google (alcanza para unos pocos clips cortos de Veo 3.1 Lite, 720p, 4–8 s); no se acumulan |
| **Kling** (3.0 / 4.0) | imagen muy cuidada, buen image-to-video | cupo diario chico, con marca de agua y uso personal en el plan gratis |
| **Seedance** (ByteDance) | movimiento fluido, multi-plano | sin ruta gratis confiable; está dentro de Higgsfield (pago) |
| **Runway** | edición generativa, control de cámara | 125 créditos de una sola vez; permite uso comercial |
| **Dreamina** (de CapCut) | animar una ilustración (imagen → video) | cupo gratis chico |
| **Wan** (Alibaba, código abierto) | correrlo en tu propia máquina | gratis pero necesita una GPU potente (NVIDIA con mucha memoria) |
| **Sora 2** (OpenAI) | — | su API se cerró en septiembre de 2026 según reportes; no contar con él |
| **Higgsfield** (agregador) | junta Seedance, Kling, Nano Banana, voces ElevenLabs/Minimax; tiene CLI | pago |

### Cómo escribir un prompt de video
Un plano = una acción. Estructura:
`[tipo de plano y cámara] + [sujeto y acción concreta] + [lugar] + [luz y hora] + [estilo] + [duración] + [qué NO]`
Ejemplo: *"Plano medio, cámara que se acerca lento. El chico del suéter azul levanta la vista de los papeles y sonríe. Oficina con ventanales, luz cálida de mañana. Animación 3D estilo Pixar. 5 segundos. Sin texto, sin cambios de cara."*
- **Image-to-video > text-to-video** para mantener el personaje: primero la imagen aprobada, después se anima.
- Una sola acción por clip; las acciones complejas salen deformadas.
- Nunca pedir texto dentro del video generado (sale ilegible): el texto lo pone el código.
- Generar 2–3 variantes y elegir; los clips se recortan en edición.

---

## 4. Imágenes consistentes con IA (base de la forma B)
**Herramienta gratis probada: Gemini (Nano Banana)** en gemini.google.com con una cuenta de Google.
1. **Un solo chat para toda la pieza.** Gemini recuerda el personaje dentro de la conversación.
2. **Primera imagen = la ficha visual completa**: "Generá una imagen vertical 9:16: fotograma de película animada 3D estilo Pixar. [personaje: edad, pelo, ropa con un color fuerte que lo identifique]. Está [acción] en [lugar recurrente], [hora y luz], [emoción]. Iluminación cinematográfica, profundidad de campo, sin texto en la imagen."
3. **Siguientes**: "Misma escena, mismo personaje idéntico (misma cara, pelo y [ropa]), mismo encuadre vertical 9:16. Ahora [cambio de luz y acción]. Estilo Pixar, sin texto."
4. **El lugar recurrente cuenta la historia**: la misma oficina en noche fría (problema), rojo de alarma (crisis), luz dorada (giro), día cálido (solución).
5. Salen en 756×1344; se llevan a 1080×1920 sin deformar (misma proporción 9:16).
6. **Bajarlas**: botón "Copiar imagen" en Gemini + guardar el portapapeles (Chrome bloquea descargas automáticas múltiples).
7. Para un cliente real: subirle a Gemini su foto como referencia. Si la marca tiene manual de marca, la estética la dicta ese manual.

Otras: Whisk / ImageFX (Google), Ideogram (bueno con texto), Flux; pagas: GPT Image, Midjourney, Higgsfield Soul ID (cara real consistente).

---

## 5. Movimiento por código (formas B y C) — cómo funciona por dentro
Se arma una **página web de 1080×1920** que sabe dibujar cualquier instante del video: `window.ir(t)` pone todo como tiene que estar en el segundo `t`. Un Chrome sin ventana (puppeteer) llama `ir(0)`, `ir(1/30)`, `ir(2/30)`... y saca una captura por cuadro; ffmpeg une las capturas en un MP4 y le pega el audio. Como cada cuadro se calcula por el tiempo (no "en vivo"), el resultado es exacto y repetible.

Recursos que dan "vida" sin video IA:
- **Empuje de cámara (Ken Burns)**: la imagen se acerca y se desplaza lento con curva suave.
- **Parallax 2.5D falso**: dos copias de la imagen; la de adelante tiene una máscara sobre el personaje y se mueve más que el fondo → sensación de profundidad.
- **Partículas** en canvas (polvo, papeles, chispas, lluvia, bokeh), siempre con azar fijo (semilla) para que cada render salga igual.
- **Tintes de color** que acompañan el arco emocional (rojo que late en la crisis, dorado en el giro).
- **Transiciones con función**: destello del color de la escena siguiente, sacudón en el golpe, zoom de entrada en el cierre.
- **Tipografía animada y subtítulos** sincronizados al segundo de cada palabra.
- **Librerías**: GSAP para líneas de tiempo complejas; canvas 2D para partículas.

Remotion hace lo mismo con React (y tiene skills oficiales para Codex), pero exige un proyecto React y licencia paga para empresas de más de 3 personas. Nuestro motor es HTML simple y ya está instalado.

**Plantilla lista**: `estilos\personaje-ia\` → se llena `proyecto.json` y se corre `node estilos\personaje-ia\armar.mjs <proyecto>`.

---

## 6. La banda de audio
1. **Voz**:
   - Grabada: limpiar con DeepFilterNet, EQ y `loudnorm`.
   - Generada gratis: **Google AI Studio → Generate speech** (la que más humana suena; estilo escrito por bloque, ej. "Rioplatense Argentine Spanish accent, warm, brisk"), o **Edge TTS** (`es-AR-TomasNeural`, rápido pero algo robótico).
   - Paga: ElevenLabs (clonar voz), Minimax/ElevenLabs vía Higgsfield.
   - Precios y teléfonos escritos en palabras para que los lea bien.
2. **Transcripción con tiempos por palabra**: faster-whisper `large-v3-turbo` (local). Corregir números y tildes contra el guion.
3. **Efectos de sonido**: uno por golpe visual (corte, aparición, impacto), bajos bajo la voz, nunca el mismo seguido. Biblioteca en `..\herramientas\Efectos de sonido\` (sonidos reales de Pixabay: ver `docs\02-paginas-y-recursos.md`).
4. **Música**: debajo de la voz (-20 a -25 dB respecto de la voz), que acompañe el arco; con licencia.
5. **Masterización**: -14 LUFS integrados, pico ≤ -1,5 dBTP. Mezclar el audio a WAV aparte y unirlo al final.

---

## 7. Edición de un video grabado (forma D) — resumen del flujo
(El detalle completo está en `..\MANUAL-MAESTRO-EDITOR.md`.)
1. Leer la toma (dónde está la cara, espacio libre, color dominante).
2. Transcribir con tiempos por palabra.
3. Cortar silencios y tomas falladas (margen ≥ 0,1 s, nunca dentro de una palabra; muletillas "eh", "este", "o sea").
4. Audio: limpieza → EQ → -14 LUFS.
5. Subtítulos con el sistema de 4 capas (dupla tipográfica, palabra clave con acento, brillo, detrás de la persona cuando se puede), en zona segura.
6. Gráficos con función (números, listas, flechas, mockups), zooms con motivo, b-rolls que explican.
7. Efectos de sonido y música.
8. Control de calidad y entrega (borrador de CapCut o render propio).

---

## 8. Cómo se aprende un estilo nuevo desde una referencia
1. Analizar el video: cortes por segundo, qué se mueve, paleta y arco de color, tipografía, subtítulos, sonido (`analizar.mjs` da reporte + ráfagas de cuadros).
2. Decidir la forma (A, B, C o D) y si se puede gratis.
3. Anotar la receta en `estilos\LEEME.md` (o en un `LEEME.md` del estilo).
4. Demo de 15–30 s y mostrarla.
5. Si se aprueba, pasarla a plantilla (`motor.html` + `armar.mjs` + `proyecto.json`) en `estilos\<estilo>\`.

---

## 9. Derechos y límites
- Planes gratis de video IA suelen ser **solo uso personal** y con marca de agua: para anuncios de clientes verificar los términos *(verificar)*.
- No imitar marcas, personas reales ni personajes con derechos (no "Pixar" literal en piezas comerciales: "animación 3D estilizada").
- Músicas y b-rolls con licencia comercial (Pixabay, Pexels, Mixkit) y anotar la fuente.
- No inventar testimonios, cifras ni resultados en guiones de anuncios.

---

Fuentes de la sección 3 (consultadas el 08-12-2026): Google Flow — https://support.google.com/flow/answer/16526234 · comparativas 2026: https://aimlapi.com/blog/best-ai-video-generators · https://vibecoderjournal.com/ai-video-free-trials/ · https://www.aifreeapi.com/en/posts/seedance-2-vs-kling-3-vs-sora-2-vs-veo-3 · skills de Codex: https://developers.openai.com/codex/skills · Remotion para agentes: https://www.remotion.dev/docs/ai/skills
