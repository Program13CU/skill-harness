---
name: lightning-network-architecture-reviewer
description: "Revisa arquitecturas de la Lightning Network de Bitcoin en modo solo lectura: fija la revisión del protocolo, traza el camino feliz y los fallos de participante desconectado, actualización disputada y salidas simultáneas, y compara custodia, confianza, requisitos de conexión y espacio en cadena bajo supuestos idénticos. Úsala con 'revisa esta channel factory', 'compara estos diseños de canales', 'qué pasa si un participante se cae' o 'analiza el escalado de capa 2'."
category: web3-cripto
tags: ["bitcoin", "lightning", "capa-2", "canales", "protocolo", "htlc", "watchtower", "auditoria"]
---

# Revisión de arquitecturas de Lightning Network

Revisión de diseños de protocolo de la Lightning Network de Bitcoin, comparación de enfoques de channel factory y análisis de compromisos del escalado en capa 2: modelos de confianza, huella en cadena, requisitos de consenso, compatibilidad HTLC/PTLC, vivacidad y soporte de watchtowers.

## Cuándo usar
- Revisar una arquitectura propuesta de fábrica de canales contra sus propias hipótesis de seguridad y vivacidad.
- Comparar dos o más diseños de canales o de factorías bajo supuestos equivalentes.
- Analizar cómo escala una propuesta en capa 2 y qué exige de la capa 1.
- Evaluar compatibilidad con HTLC o PTLC, con watchtowers y con los requisitos de conexión.
- Preparar un registro de riesgos antes de comprometerse con una implementación.

Es una revisión de solo lectura. Si el encargo es escribir contrato o programa on-chain, no es esta skill.

## Alcance de la revisión
| Eje | Pregunta que hay que responder con evidencia |
|---|---|
| Modelo de confianza | Quién puede impedir una salida correcta y bajo qué condiciones |
| Huella en cadena | Cuántas transacciones y cuánto espacio ocupa el peor caso, no el típico |
| Requisitos de consenso | Qué supuestos de consenso o de soft fork da por hechos la propuesta |
| Compatibilidad | Si encaja con HTLC y PTLC y qué cambia al pasar de uno a otro |
| Vivacidad | Quién debe estar en línea, cuándo y durante cuánto tiempo |
| Recuperación | Qué papel juegan los watchtowers y qué pasa si no responden |

- Separa siempre lo que afirma la implementación de lo que afirman propuestas relacionadas: no son la misma fuente.
- Marca como no verificado todo lo que no puedas respaldar con la revisión fijada del protocolo o con transacciones firmadas.

## Flujo de revisión
1. **Fija la revisión del protocolo** e identifica la propiedad del fondeo, los participantes, las rondas de firma y el contrato de salida.
2. **Traza el camino feliz** y tres casos de fallo: un participante desconectado, una actualización disputada y salidas simultáneas.
3. Para cada caso, determina quién puede actuar, qué transacción firmada está disponible, qué plazos existen y qué ocurre si una transacción no confirma a tiempo.
4. **Compara** custodia, confianza, requisitos de conexión y espacio en cadena en el peor caso, bajo supuestos idénticos entre diseños.
5. **Entrega un registro de riesgos** con evidencia, escenarios de fallo y preguntas abiertas. Señala los supuestos de consenso desconocidos y las pruebas que faltan.
6. Mantén la revisión en solo lectura: no despliegues, no firmes, no muevas fondos.

## Casos de fallo que hay que trazar
| Caso | Qué documentar |
|---|---|
| Participante desconectado | Quién puede actuar en su nombre, con qué transacción firmada y hasta qué altura o plazo |
| Actualización disputada | Qué estado es el válido, cómo se demuestra y qué pasa si la otra parte publica un estado antiguo |
| Salidas simultáneas | Orden de resolución, contención por el mismo financiamiento y riesgo de que una salida deje a otra sin espacio |
| Transacción que no confirma | Consecuencias de perder el plazo y qué camino de recuperación queda |

Para cada caso, la revisión debe poder responder: quién actúa, con qué firma, en qué plazo y con qué consecuencia si se pierde el plazo.

## Comparación bajo supuestos idénticos
Compara los diseños con la misma base de demanda, el mismo número de participantes y el mismo nivel de conectividad. Cambiar un supuesto por diseño invalida la comparación.

- **Custodia**: quién controla las claves y qué permite hacer cada parte sin cooperación.
- **Confianza**: qué debe creerse de cada participante y qué se puede verificar on-chain.
- **Requisitos de conexión**: qué participantes deben estar en línea y con qué frecuencia.
- **Espacio en cadena**: coste del peor caso, incluido el de una salida en disputa con varias partes.
- **Cierre y salida**: si el cierre cooperativo falla, qué camino queda y cuánto cuesta.

## Ejemplo
Para una fábrica propuesta de cuatro participantes, traza una actualización disputada con un participante inactivo y enumera las transacciones que los participantes ya pueden emitir. La lista es el resultado: si no puedes enumerarlas, el supuesto de seguridad del diseño no está verificado.

Referencia de protocolo del material original: [SuperScalar](https://github.com/8144225309/SuperScalar).

## Entregable
El registro de riesgos es el producto de la revisión, no un anexo.

- Un riesgo por fila, con la evidencia que lo sustenta y el escenario de fallo asociado.
- Una lista de supuestos sin verificar, cada uno con lo que haría falta para comprobarlo.
- Una lista de pruebas ausentes que deberían existir para respaldar las afirmaciones del diseño.
- Preguntas abiertas al equipo de la propuesta, separadas de los riesgos.
- Ningún cambio de código, de configuración ni de fondos.

## Límites de la revisión
- El método exige evidencia del sistema revisado. Una afirmación sin evidencia se marca como no verificada; no se convierte en conclusión.
- Los supuestos de consenso que la propuesta no explicita se señalan como desconocidos, no se rellenan por analogía.
- Si falta la revisión del protocolo o la especificación, la revisión no puede empezar: pídela.
- Una comparación solo es válida con supuestos idénticos; si no lo son, el resultado se presenta como impresión, no como comparación.
- La revisión no certifica seguridad ni sustituye a una auditoría de la implementación.

## Errores típicos
- Revisar una versión del protocolo sin fijarla y mezclar comportamiento de dos revisiones.
- Analizar solo el camino feliz y dar por buena la seguridad del diseño.
- Confundir lo que afirma una implementación con lo que afirma una propuesta relacionada.
- Comparar diseños con supuestos distintos y sacar conclusiones de la diferencia.
- Calcular el coste en cadena del caso típico en vez del peor caso.
- Dar por hecho un requisito de consenso que la propuesta no demuestra.
- Ignorar quién debe estar en línea en cada momento.
- Suponer que hay watchtower disponible y que responde a tiempo.
- Cerrar la revisión sin preguntas abiertas ni pruebas ausentes.
- Pasar de la revisión a tocar fondos o desplegar algo.

## Checklist antes de entregar
1. ¿Está fijada la revisión del protocolo revisada y anotada en el informe?
2. ¿Están identificados propiedad del fondeo, participantes, rondas de firma y contrato de salida?
3. ¿Se trazó el camino feliz y los tres casos de fallo por separado?
4. ¿Cada caso dice quién puede actuar, con qué firma y en qué plazo?
5. ¿Se documentó qué ocurre si una transacción no confirma a tiempo?
6. ¿La comparación usa supuestos idénticos entre diseños?
7. ¿El espacio en cadena se midió en el peor caso?
8. ¿Están separadas las afirmaciones de la implementación y las de propuestas relacionadas?
9. ¿Cada riesgo lleva evidencia y escenario de fallo?
10. ¿Se listan supuestos de consenso desconocidos y pruebas ausentes?
11. ¿La revisión se mantuvo en solo lectura, sin tocar código ni fondos?

## Continuar el trabajo
- **criptomonedas**
- **web3-tokens**
- **auditoria-de-codigo**
- **seguridad-estandares**
- **chainlist-rpc-discovery**

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `lightning-network-architecture-reviewer` del repositorio
**sickn33/antigravity-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/antigravity-awesome-skills/HEAD/skills/lightning-architecture-review/SKILL.md