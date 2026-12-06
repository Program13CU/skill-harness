---
name: conversion-rate-optimization
description: "Optimización de la tasa de conversión de páginas y embudos: ciclo de investigación, hipótesis, test e implementación; fuentes de datos cuantitativas y cualitativas; auditoría de los frenos de conversión; lectura de heatmaps y grabaciones de sesión; formularios con los campos mínimos; jerarquía de señales de confianza y patrones de prueba social. Úsala cuando pidas 'mejora la conversión de esta landing', 'por qué no convierten los visitantes', 'analiza los heatmaps', 'reduce el abandono del formulario' o 'qué probamos primero en el A/B test'."
category: marketing
tags: ["conversion", "cro", "landing", "heatmaps", "formularios", "prueba-social", "ab-testing", "embudo"]
---

# Optimización de la tasa de conversión

## Cuándo usar

- Mejorar la conversión de una página, un formulario o un embudo completo.
- Diagnosticar por qué el tráfico llega pero no convierte.
- Interpretar heatmaps y grabaciones de sesión y sacar acciones concretas.
- Decidir qué hipótesis probar primero.
- Frases que la activan: "mejora la conversión de esta landing", "por qué no convierten", "analiza los heatmaps", "reduce el abandono del formulario".

Si el problema es que no llega tráfico, pasa a `auditoria-seo` o `gestion-seo`; si es la interfaz y no el mensaje, pasa a `diseno-ux` o `diseno-ui`; si es la tienda completa, pasa a `negocio-ecommerce`.

## Ciclo de trabajo

```text
1. INVESTIGAR   - datos cuantitativos + cualitativos
2. ANALIZAR     - identificar friccion y oportunidad
3. HIPOTETIZAR  - hipotesis concreta y comprobable
4. PRIORIZAR    - puntuar y ordenar (ICE/PIE)
5. PROBAR       - A/B test o implementacion directa
6. APRENDER     - documentar resultado e insight
7. ITERAR       - alimentar la siguiente hipotesis
```

Una hipótesis sin métrica de éxito declarada antes del test no es una hipótesis, es un cambio de diseño.

## Fuentes de datos

| Fuente | Qué te dice |
|---|---|
| Analítica web | dónde abandona la gente y qué páginas rinden |
| Heatmaps | qué se pulsa y hasta dónde se hace scroll |
| Grabaciones de sesión | cómo navega realmente el usuario |
| Encuestas de salida | por qué no convirtió |
| Entrevistas con usuarios | qué piensa, siente y necesita |
| Tickets de soporte | qué confunde o frustra |
| Grabaciones de llamadas de ventas | objeciones, dudas y vocabulario real |

## Estructura de una landing que convierte

```text
[HERO] titular + subtitular + CTA principal + reductor de friccion + visual
[BARRA DE PRUEBA SOCIAL] logos o numero de resenas + valoracion
[PROBLEMA] descripcion del dolor reconocible
[SOLUCION] como lo resuelve el producto
[CARACTERISTICAS -> BENEFICIOS] 3-5 bloques (nombre + resultado + prueba)
[PRUEBA SOCIAL PROFUNDA] 2-3 testimonios con foto, empresa y cargo
[OBJECIONES] FAQ con las 5 principales de las llamadas de ventas
[CTA FINAL] repeticion del CTA + urgencia + reductor de friccion
[PIE] minimo: privacidad, terminos, nombre de la empresa
```

Checklist por encima del pliegue:

- Titular que comunica la propuesta de valor en 8 palabras o menos.
- Subtitular que explica qué es y para quién.
- CTA visible sin hacer scroll, con texto orientado a la acción.
- Imagen o vídeo principal que muestra el resultado, no solo la interfaz.
- Al menos un elemento de prueba social visible.
- Carga por debajo de 2,5 s de LCP.

## Auditoría de frenos y señales de confianza

Frenos que hay que eliminar:

- Velocidad de carga lenta (objetivo: LCP < 2,5 s).
- Titulares genéricos del tipo "bienvenido a nuestra plataforma".
- CTA débil ("enviar", "haz clic aquí").
- Demasiados campos en el formulario.
- Ausencia de prueba social.
- Precio poco claro.
- Varios CTA primarios compitiendo entre sí.
- Falta de señales de confianza: certificado, política de privacidad, reseñas.

Jerarquía de señales de confianza: seguridad (SSL, SOC 2, GDPR), prueba social (logos conocidos, valoraciones en G2 o Capterra), especificidad ("12.847 equipos" supera a "miles de equipos"), garantías (devolución a 30 días, cancelación libre), menciones en medios, premios del sector y caras del equipo fundador.

Tipos de prueba social, de mayor a menor fuerza: aval de un experto, caso de cliente, testimonio con foto, valoración de G2 o Capterra, logos de clientes, número de usuarios, mención en prensa y cita genérica.

Plantilla de testimonio: "[resultado concreto] en [plazo]. Antes de [producto], [situacion previa]. Ahora [situacion actual con metrica]" - [nombre], [cargo], [empresa].

## Heatmaps y grabaciones de sesión

| Patrón | Significado | Arreglo |
|---|---|---|
| Clics en elementos que no son enlaces | el usuario espera que sean clicables | hacerlos clicables o rediseñar |
| Ningún clic en el CTA | el CTA no se ve o no convence | subirlo, aumentar contraste, reescribir |
| Clics de rabia | elemento roto o frustración | arreglar el elemento |
| Mucho scroll y poca conversión | el contenido engancha pero el CTA está mal situado | mover el CTA al punto donde se detiene |
| Poco scroll | el inicio no engancha | rediseñar el hero |

- Si más del 70 % no pasa del pliegue, rediseña el hero.
- Coloca el CTA donde la profundidad de scroll cae de golpe: ahí es donde decide el usuario.
- Si el mapa de scroll difiere entre móvil y escritorio, optimiza por separado.

En las grabaciones, busca: dónde duda antes de hacer clic, si vuelve atrás a releer, si empieza el formulario y lo abandona, si intenta pulsar algo que no es clicable y qué busca en el buscador interno. Revisa un mínimo de 20 grabaciones por semana, etiqueta cada una (convierte, rebota, clic de rabia, confusión), anota las tres observaciones principales y agrega patrones antes de actuar sobre una sola sesión.

## Formularios

1. Una sola columna rinde mejor que varias.
2. Etiqueta encima del campo, no solo placeholder.
3. Validación en línea en lugar de error al enviar.
4. Indicador de progreso en formularios de varios pasos.
5. Atributos de autocompletado correctos.

| Campo | ¿Necesario? | ¿Se puede pedir después? | Decisión |
|---|---|---|---|
| Nombre | sí | no | mantener |
| Apellidos | quizá | sí | quitar |
| Teléfono | quizá | sí | quitar salvo que sea imprescindible |
| Empresa (B2B) | sí | no | mantener |
| Tamaño de empresa | deseable | sí | quitar |
| Cómo nos conociste | deseable | sí | quitar |

```html
<input type="text" name="firstname" autocomplete="given-name">
<input type="text" name="lastname" autocomplete="family-name">
<input type="email" name="email" autocomplete="email">
<input type="tel" name="phone" autocomplete="tel">
<input type="text" name="company" autocomplete="organization">
```

## Victorias rápidas

Aplica esto antes de montar ningún test A/B:

- Titular claro y orientado al beneficio.
- Contraste del botón frente al fondo, medido, no por superstición del color.
- Quitar la navegación de las landings.
- Tres o más señales de confianza sobre el pliegue.
- Formulario reducido a los campos imprescindibles.
- Reductor de fricción bajo el CTA.

## Errores típicos

- Lanzar un A/B test antes de arreglar los frenos evidentes.
- Cambiar varias cosas a la vez y no poder atribuir el resultado.
- Decidir con una muestra que no llega a significación.
- Copiar la landing de un competidor sin su tráfico ni su propuesta.
- Confundir más clics con más conversiones.
- Añadir urgencia falsa y quemar la confianza.
- Ignorar el móvil, donde suele estar la mayoría del tráfico.
- Cerrar el test sin documentar el aprendizaje.

## Checklist antes de entregar

1. ¿Está definida la métrica de conversión y su valor actual?
2. ¿Se combinaron datos cuantitativos y cualitativos?
3. ¿La hipótesis es concreta y comprobable?
4. ¿Está declarado el criterio de priorización (ICE o PIE)?
5. ¿Se revisó la página por encima del pliegue punto por punto?
6. ¿Se eliminaron los frenos conocidos antes de proponer tests?
7. ¿El formulario pide solo lo imprescindible y lleva autocompletado?
8. ¿Hay prueba social suficiente y verificable?
9. ¿El test tiene tamaño de muestra y duración calculados de antemano?
10. ¿Queda documentado qué se aprendió y qué se prueba después?

## Continuar el trabajo

- `auditoria-seo` y `gestion-seo` para la captación de tráfico.
- `diseno-ux` para la fricción de interacción y la arquitectura de la página.
- `negocio-ecommerce` para el embudo de compra completo.
- `redaccion-tecnica` para el copy y los mensajes.
- `automatizacion-procesos` para instrumentar la medición y los informes.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `conversion-rate-optimization-1` del repositorio
**mattakushi432/claude-code-skills-custom-devtools-pack** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mattakushi432/claude-code-skills-custom-devtools-pack/HEAD/plugins/devtools-pack/skills/conversion-optimization/SKILL.md
