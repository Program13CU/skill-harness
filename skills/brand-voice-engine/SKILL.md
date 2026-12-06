---
name: brand-voice-engine
description: "Construye un perfil de voz reutilizable a partir de material real del autor (publicaciones, ensayos, notas de lanzamiento, correos que funcionaron, documentación y copy de la web) y lo aplica después a contenido, prospección y redes para mantener la coherencia sin caer en los tics de la escritura genérica de IA. Actívala cuando pidas 'escribe con mi voz', 'perfil de voz de marca', 'que suene a nosotros' o 'adapta el tono a otro canal'."
category: marketing
tags: ["voz-de-marca", "tono", "estilo", "redaccion", "contenido", "copywriting", "prospeccion"]
---

# Motor de voz de marca

Extrae un perfil de estilo duradero desde fuentes reales y reutilízalo en todas las tareas. El objetivo no es la crítica literaria: es la reutilización operativa, para no rederivar el estilo cada vez ni caer en el copy genérico.

## Cuándo usar
- El usuario quiere contenido o prospección con una voz concreta.
- Hay que escribir para redes, correo, notas de lanzamiento, hilos o novedades de producto.
- Se traslada el tono de un autor conocido a otro canal.
- La línea editorial necesita un sistema de estilo reutilizable, no una imitación puntual.

Si lo que hace falta es un manual de identidad visual con logotipo, tipografía y usos, esto no lo cubre.

## Prioridad de fuentes
Usa el conjunto de fuentes reales más fuerte disponible, en este orden:

1. Publicaciones e hilos recientes y originales en redes.
2. Artículos, ensayos, memos, notas de lanzamiento o boletines.
3. Correos o mensajes directos de prospección que funcionaron de verdad.
4. Documentación de producto, registros de cambios, encuadre del README y copy del sitio.

No uses ejemplos genéricos de plataforma como material de origen: contaminan el perfil con la voz media de internet.

## Recogida de muestras
1. Reúne entre 5 y 20 muestras representativas cuando existan.
2. Prioriza material reciente salvo que el usuario diga que lo antiguo es más canónico.
3. Separa la voz pública de lanzamiento de la voz privada de trabajo si el material se divide con claridad.
4. Si hay acceso en vivo a la red social, tira de publicaciones originales recientes antes de redactar.
5. Si el copy del sitio importa, incluye la página de inicio actual y el encuadre del repositorio o del producto.

## Qué extraer
- Ritmo y longitud de frase.
- Compresión frente a explicación: cuánto se condensa y cuánto se desarrolla.
- Normas de mayúsculas.
- Uso de paréntesis.
- Frecuencia de preguntas y para qué sirven.
- Con qué dureza se afirman las cosas.
- Cada cuánto aparecen números, mecanismos o pruebas concretas.
- Cómo funcionan las transiciones.
- Qué no hace nunca el autor. Esta lista suele ser la más discriminante.

## Contrato de salida
Produce un bloque `VOICE PROFILE` reutilizable que las tareas posteriores puedan consumir directamente. Estructura mínima:

| Campo | Contenido |
|---|---|
| Fuentes | Qué muestras se usaron y de cuándo |
| Ritmo | Longitud media de frase y variación |
| Densidad | Compresión frente a explicación |
| Marcas | Mayúsculas, paréntesis, preguntas, transiciones |
| Evidencia | Cómo entran números y mecanismos |
| Vetos | Lo que esta voz no hace nunca |
| Muestras | Dos o tres fragmentos cortos de referencia |

Mantén el perfil estructurado y lo bastante corto para reutilizarlo dentro del contexto de la sesión. Un perfil de veinte páginas no se usa.

## Voz por defecto
Si se pide la voz de referencia del repositorio de origen y las fuentes vivas son escasas, parte de aquí salvo que material más nuevo lo sustituya:

- Directa, comprimida, concreta.
- Datos, mecanismos, pruebas y cifras ganan a los adjetivos.
- Los paréntesis sirven para matizar, acotar o aclarar de más; nunca para decorar.
- Mayúsculas convencionales salvo motivo real para romperlas.
- Preguntas escasas y nunca como anzuelo.
- El tono puede ser afilado, seco, escéptico o rotundo.
- Las transiciones deben sentirse ganadas, no alisadas.

## Prohibiciones duras
Borra y reescribe cualquiera de estos:

- Ganchos de curiosidad falsos.
- La construcción «no es X, es Y».
- «Sin relleno» como reclamo.
- Minúsculas forzadas.
- Cadencia de gurú de red profesional.
- Preguntas anzuelo.
- «Encantado de compartir».
- Relleno genérico de viaje del fundador.
- Paréntesis cursis.

## Persistencia y uso posterior
- Reutiliza el último `VOICE PROFILE` confirmado en todas las tareas relacionadas de la misma sesión.
- Si el usuario pide un artefacto duradero, guarda el perfil donde haya pedido.
- No crees archivos versionados que almacenen huellas de voz personal salvo petición explícita.
- Si otra tarea ya tiene una captura parcial de voz, este perfil manda.

## Errores típicos
- Perfilar a partir de ejemplos genéricos en vez de material real del autor.
- Mezclar la voz pública de lanzamiento con la privada y sacar un híbrido que no es ninguna.
- Describir el estilo con adjetivos («cercano y profesional») en vez de con rasgos medibles.
- Hacer un perfil tan largo que no cabe en contexto y no se reutiliza.
- Copiar el contenido de las muestras en lugar de su forma.
- Ignorar la lista de lo que el autor nunca hace.
- Aplicar la voz sin revisar los vetos al final del borrador.
- Dejar el perfil en un archivo del repositorio con datos personales sin que lo pidan.
- Rededucir el estilo en cada tarea en vez de reutilizar el perfil confirmado.
- Suavizar el tono por defecto hasta que suene a cualquier cosa.

## Checklist antes de entregar
1. ¿Las fuentes son material real del autor y no ejemplos de plataforma?
2. ¿Hay entre 5 y 20 muestras y son recientes salvo indicación contraria?
3. ¿Se separó voz pública de voz privada cuando procedía?
4. ¿El perfil cubre ritmo, densidad, marcas, evidencia y vetos?
5. ¿Incluye dos o tres fragmentos de referencia?
6. ¿Cabe en contexto y es reutilizable tal cual?
7. ¿El borrador final respeta la lista de vetos?
8. ¿Se eliminaron todas las frases de la lista de prohibiciones?
9. ¿No se copió contenido de las muestras, solo su forma?
10. ¿Se guardó solo donde el usuario pidió y sin datos sensibles versionados?
11. ¿Se reutilizó el perfil confirmado en vez de rederivarlo?
12. ¿El resultado suena a la fuente y no a la media de internet?

## Continuar el trabajo
- `redes-sociales`: para publicar con la voz fijada en cada red.
- `redaccion-tecnica`: si el perfil se aplica a documentación o guías.
- `guiones-reels`: cuando la voz pasa a guion hablado y vídeo corto.
- `escritura-por-beats`: para estructurar piezas largas manteniendo el ritmo.
- `historias-creativas`: si el encargo deriva en narrativa de marca.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `brand-voice-engine-4` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/brand-voice/SKILL.md
