---
name: game-design-principles-gdd-architect
description: "Diseña y documenta videojuegos con criterio: bucle central, documento de diseño, psicología del jugador, curva de dificultad, progresión y verificación en hardware real. Úsala cuando pidan 'define el bucle central', 'escribe el GDD', 'equilibra la dificultad', 'revisa mi progresión' o 'prepara la prueba de juego'. Sirve igual para arrancar un prototipo que para ordenar un proyecto a medio hacer antes de invertir en producción."
category: creatividad
tags: ["videojuegos", "diseno-de-juego", "gdd", "bucle-central", "balanceo", "progresion", "prototipado", "psicologia-del-jugador"]
---

# Diseño de juego y documento de diseño (GDD)

## Cuándo usar

- Hay que definir o reparar el bucle central de un juego.
- Toca escribir, reescribir u ordenar el GDD de un proyecto.
- Piden equilibrar dificultad, ajustar recompensas o revisar la progresión.
- Hay que decidir qué se prototipa primero y qué se recorta del alcance.
- Se prepara una sesión de prueba de juego y faltan métricas y preguntas.

Si el encargo es narrativa pura, ve a historias-creativas; si es interfaz o pantallas, a diseno-ux y diseno-ui; si termina en pieza audiovisual, a creacion-de-video.

## Bucle central: la prueba de los 30 segundos

El bucle es la unidad de juego que se repite. Si no se puede jugar y explicar en menos de un minuto, todavía no existe.

```
ACCION     -> el jugador hace algo
RESPUESTA  -> el juego reacciona de forma legible
RECOMPENSA -> el jugador siente que avanzo
REPETIR
```

Los 30 segundos son una heurística de trabajo, no una regla universal: un puzle puede tener bucles de 10 segundos y un RPG de 20 minutos. Lo que se mide es si el ciclo cierra.

| Género | Bucle central |
|---|---|
| Plataformas | Correr, saltar, aterrizar, recoger |
| Disparos | Apuntar, disparar, abatir, saquear |
| Puzles | Observar, pensar, resolver, avanzar |
| RPG | Explorar, combatir, subir nivel, equipar |

## Documento de diseño (GDD) mínimo

| Apartado | Contenido |
|---|---|
| Pitch | Qué es el juego en una frase |
| Bucle central | Acciones, respuesta y resultados con consecuencia |
| Mecánicas | Cómo funcionan los sistemas, con reglas explícitas |
| Progresión | Cómo avanza el jugador y qué desbloquea |
| Estilo artístico | Dirección visual y referencias |
| Audio | Dirección sonora y musical |

Tres principios que evitan el documento muerto:

- Mantenerlo vivo: se actualiza con cada decisión, no se archiva.
- Apoyarse en visuales: un esquema o un GIF comunica más que un párrafo.
- Menos es más: empezar por el bloque pequeño que se puede jugar.

## Psicología del jugador

Los cuatro tipos clásicos son una heurística histórica, no una taxonomía cerrada ni una etiqueta válida para una persona concreta. Se confirman con pruebas de juego voluntarias, nunca por intuición.

| Tipo | Qué lo mueve |
|---|---|
| Triunfador | Metas y completar |
| Explorador | Descubrimiento y secretos |
| Socializador | Interacción y comunidad |
| Competidor | Rivalidad y dominio |

| Recompensa | Efecto | Uso razonable |
|---|---|---|
| Fija | Predecible | Hitos y cierres de nivel |
| Variable | Resultado impredecible | Recompensas opcionales con probabilidades transparentes |
| Por razón | Tras un número de respuestas | Puede ser fija o variable: es otra dimensión, no la de predecibilidad |

## Dificultad y estado de flujo

```
Demasiado dificil -> frustracion -> abandono
Demasiado facil    -> aburrimiento -> abandono
Ajustado           -> flujo -> enganche
```

| Estrategia | Cómo se aplica |
|---|---|
| Dinámica | El juego ajusta la exigencia a la habilidad observada |
| Selección | El jugador elige el nivel antes o durante |
| Accesibilidad | Opciones para perfiles distintos sin cambiar el diseño base |

## Progresión y ritmo

| Tipo de progresión | Ejemplo |
|---|---|
| Habilidad | El jugador mejora por práctica |
| Poder | El personaje se hace más fuerte |
| Contenido | Se abren zonas o modos nuevos |
| Historia | La narrativa avanza |

Pautas de ritmo: victorias tempranas para enganchar, subida gradual de la exigencia, descansos entre picos de intensidad y decisiones que cambien la partida de verdad.

## Verificación de un sistema

Las tablas anteriores son puntos de partida de diseño, no garantías. Antes de dar por bueno un sistema:

1. Prototipa la mecánica concreta y juégala; no la valides en una hoja de cálculo.
2. Prueba las rutas de recuperación: qué pasa si el jugador falla, se pierde o se queda atascado.
3. Comprueba accesibilidad real (texto, color, mando, ritmo) con personas fuera del equipo.
4. Mide tiempos de fotograma, memoria y comportamiento en el hardware objetivo, no solo en el equipo de desarrollo.
5. Revisa los requisitos de publicación y licencias contra la documentación oficial vigente de cada plataforma.

## Errores típicos

- Diseñar en solitario y no poner el prototipo delante de nadie.
- Pulir arte o interfaz antes de comprobar si la mecánica es divertida.
- Forzar una única forma de jugar y ahogar la expresión del jugador.
- Castigar en exceso: el jugador no aprende, se va.
- Tratar los tipos de jugador como etiquetas fijas de una persona.
- Meter recompensa variable sin explicar las probabilidades.
- Copiar el bucle de un éxito ajeno sin comprobar que encaja con tu público.
- Escribir un GDD de ochenta páginas que nadie actualiza.
- Medir rendimiento en el equipo de desarrollo y sorprenderse en el hardware objetivo.
- Dejar accesibilidad y rutas de recuperación para el final.
- Escalar contenido antes de validar el bucle básico.
- Confundir dificultad con castigo o con relleno de horas.

## Checklist antes de entregar

1. ¿El bucle central se explica en una frase y se juega en menos de un minuto?
2. ¿Existe un prototipo jugable que demuestre ese bucle?
3. ¿Cada acción del bucle tiene respuesta visible y consecuencia real?
4. ¿El GDD cubre pitch, bucle, mecánicas, progresión, arte y audio?
5. ¿Las primeras victorias llegan pronto y la exigencia sube de forma gradual?
6. ¿Hay descansos entre picos de intensidad?
7. ¿Las decisiones del jugador cambian algo o son decorativas?
8. ¿Se probaron las rutas de fallo, abandono y recuperación?
9. ¿Se midió rendimiento y memoria en el hardware objetivo?
10. ¿Hay opciones de accesibilidad sin degradar el diseño base?
11. ¿La recompensa variable comunica sus probabilidades?
12. ¿Se revisaron los requisitos de publicación y licencias de la plataforma?

## Continuar el trabajo

- historias-creativas: cuando el peso del proyecto esté en la narrativa y los personajes.
- diseno-ux: para flujos de menús, onboarding y experiencia de juego.
- diseno-ui: para HUD, tipografía e interfaz dentro de la partida.
- guiones-video: si hay que producir tráiler, cinemáticas o diario de desarrollo.
- creacion-de-video: para montar la pieza audiovisual derivada del juego.
- lottie-pro: si la interfaz necesita animaciones ligeras y reutilizables.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `game-design-principles-gdd-architect` del repositorio
**sickn33/antigravity-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/antigravity-awesome-skills/HEAD/skills/game-development/game-design/SKILL.md
