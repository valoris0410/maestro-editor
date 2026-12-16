---
name: aprender-estilo
description: Aprende un estilo de edición o animación nuevo a partir de un video de referencia - lo analiza (cortes, movimiento, color, tipografía, sonido), anota la receta, hace una demo de prueba y, si se aprueba, lo convierte en plantilla reutilizable (motor.html + armar.mjs + proyecto.json). Usar cuando manden un video de ejemplo para copiar su estilo o pidan "aprendé a hacer esto".
---

# Aprender un estilo nuevo desde una referencia

Ejemplo de estilo ya aprendido de punta a punta: `estilos\personaje-ia\` (referencia → receta → demo → plantilla). Índice: `estilos\LEEME.md`.

## Pasos
1. **Guardar la referencia** en `proyectos\referencias\`.
2. **Analizar**: `node "..\herramientas\Analisis de video\analizar.mjs" "<video>" --rafagas=12` y mirar las hojas de cuadros. Anotá:
   - ritmo: cortes por segundo y largo de cada plano;
   - qué se mueve (cámara, personaje, gráficos) y qué es fijo;
   - si es video generado con IA, animación por código o grabación editada;
   - paleta y arco de color, tipografía, subtítulos (posición, color, palabras destacadas);
   - sonido: voz, música, efectos y en qué momentos.
3. **Receta**: escribila en `estilos\<estilo>\LEEME.md` con "cómo replicarlo" (gratis primero) y lo que no se puede lograr sin pagar.
4. **Demo** de 15–30 s con un guion propio (skill `historia`). Mostrala diciendo qué logra y qué no frente a la referencia.
5. **Si se aprueba**, plantilla en `estilos\<estilo>\`:
   - `motor.html` con `window.preparar(words, dur, cfg, base)` y `window.ir(t)` deterministas (devolver `true`, nunca objetos de GSAP);
   - `armar.mjs` (voz → palabras → cuadros → MP4 → sonido → hoja), tomando `estilos\personaje-ia\armar.mjs` como base;
   - todo lo variable en `proyecto.json`; `ejemplo\`.
   - Probarla con un guion distinto al de la demo antes de darla por lista.
6. **Registrar**: fila en `estilos\LEEME.md` y una línea en la sección 4 de `AGENTS.md`.

## Reglas
- Copiar la técnica, nunca la marca, los personajes ni los textos de la referencia.
- Colores y tipografía: los de la marca para la que se hace.
- Si la referencia es video IA y no hay créditos, decir qué parte se logra gratis con código y qué no.
