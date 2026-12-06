---
name: remofirst-global-payroll-management
description: "Prepara el alta de un contratista internacional y su primer pago en RemoFirst: elección entre contratista y EOR, términos comerciales, acuerdo, formularios fiscales, verificación de identidad, datos bancarios, partes de tiempo, factura y conciliación con el Payment Request ID. Actívala con 'da de alta a este contratista', '¿puede cobrar ya?' o 'cuadra la factura del contratista'."
category: negocios
tags: ["nomina", "contratistas", "remofirst", "pagos", "cumplimiento", "recursos-humanos"]
---

# Alta de contratistas y primer pago con RemoFirst

Preparar un expediente de contratación internacional y su primer pago. La idea
central: cada requisito es una compuerta independiente y ninguna se puede dar
por cumplida por otra.

## Cuándo usar

- Alta de un contratista en un país distinto al de la empresa.
- Preparar un primer pago y comprobar si el contratista está listo para cobrar.
- Reconciliar partes de tiempo, factura y solicitud de pago.
- Discutir si la relación debe ser de contratista o de empleado (EOR).

Si lo que hace falta es contratar personal en plantilla, usa
`recruiting-pipeline-management`; si es revisar el contrato desde el punto de
vista legal, `contract-reviewer`; si es el ciclo del cliente,
`crm-client-lifecycle`.

## Contratista o EOR: la primera decisión

Son decisiones distintas de clasificación, beneficios, control y
cumplimiento, no una variante de lo mismo. Documenta por qué se aprueba la vía
de contratista y no la de EOR antes de seguir con nada más.

- Si la clasificación no está clara, para y escala a revisión legal o al
  proveedor. No es una conclusión que deba tomar quien prepara el alta.
- El alta de contratista por la vía documentada se opera desde el panel y
  exige acuerdo, fiscalidad, identidad, banco, factura y pago.
- Convertir a un contratista en empleado es un flujo aparte, con su propia
  aprobación.

## Términos comerciales que hay que fijar

| Campo | Valores o notas |
|---|---|
| Modelo de tarifa | Mensual, diaria, por hora o por hito. |
| Importe y divisa | Los disponibles dependen del contexto real del alta. |
| Frecuencia de pago | Ligada al contexto del alta; no se asume. |
| Vigencia | Fecha de inicio y fin del encargo. |
| Alcance | Entregables y límites del trabajo. |
| Responsables | Firmante autorizado, responsable de línea y dueño del pago. |

Sin estos campos cerrados no se envía ninguna invitación. Los cambios de
tarifa, divisa o frecuencia se aprueban, no se ajustan sobre la marcha.

## Las seis compuertas de pago

Ninguna se deduce de otra. El pago se marca como listo solo cuando todas están
cerradas.

1. Acuerdo firmado.
2. Formulario fiscal entregado.
3. Verificación de identidad completada.
4. Datos bancarios registrados.
5. Parte de tiempo aprobado, si el trabajo es por horas.
6. Factura emitida y conciliada con la solicitud de pago.

Que la plataforma muestre un estado no significa que el banco haya liquidado
el dinero. El estado es interno; la liquidación es otra cosa y no se promete.

## Acuerdo: generado o prefirmado

- El acuerdo se puede generar dentro de RemoFirst o subir ya firmado.
- Si el cliente sube un acuerdo prefirmado, la plataforma no asume
  responsabilidad legal sobre ese documento: queda constancia explícita.
- Antes de invitar, reconcilia los campos de contratista, puesto,
  compensación, propiedad intelectual, confidencialidad y firmante.
- Los movimientos de dinero exigen revisión de dos personas.
- Un acuerdo sin firmar bloquea el parte de tiempo y el pago.

## Partes de tiempo, factura y pago

- El parte de tiempo se habilita cuando el acuerdo está firmado.
- La aprobación bloquea el registro para pago; un rechazo debe llevar el motivo
  de corrección por escrito.
- El periodo y las horas aprobadas se cruzan con la factura y con el Payment
  Request ID correcto.
- El pago se procesa solo después de que el cliente haya financiado el importe
  requerido.
- Si el importe o el identificador de solicitud no cuadran, no se paga: se usa
  el flujo de corrección y escalado.
- Los datos bancarios no se copian en ningún artefacto de trabajo.

## Límites de aprobación y disciplina de herramientas

Requieren aprobación expresa: clasificación del encargo, vía del acuerdo,
invitación, tarifa, divisa y frecuencia, decisión sobre el parte de tiempo,
pago de la factura, devoluciones, pago directo, conversión a empleado y baja.

- Lectura y búsqueda para alcance aprobado, clasificación y registros de pago.
- Escritura solo para listas de verificación y conciliaciones con datos
  redactados.
- Esta skill no invita, no firma, no aprueba, no rechaza, no financia ni da de
  baja registros reales.
- No se emiten conclusiones legales ni se inventan endpoints de API.

## Salida esperada

Devuelve la decisión de encargo, los términos comerciales, la matriz de
compuertas con su estado, la conciliación de parte de tiempo y factura, el
estado de verificación del identificador de pago, quién financia, los bloqueos,
las aprobaciones obtenidas y la siguiente acción humana exacta.

## Errores típicos

- Marcar el pago como listo con una sola compuerta cerrada.
- Aprobar el alta sin haber documentado por qué no es EOR.
- Invitar al contratista con campos de compensación sin reconciliar.
- Dar por bueno un acuerdo prefirmado subido por el cliente como si fuera
  responsabilidad de la plataforma.
- Saltarse la verificación de identidad porque el contrato ya está firmado.
- Pagar con horas aprobadas que no coinciden con la factura.
- Ignorar el desajuste del identificador de solicitud de pago.
- Anotar datos bancarios en el expediente o en el chat.
- Confundir el estado mostrado con la liquidación bancaria.
- Aprobar el parte de tiempo sin motivo escrito cuando se rechaza.
- Que la misma persona apruebe el gasto y lo pague.
- Prometer una fecha de cobro que depende de la financiación del cliente.

## Checklist antes de entregar

1. ¿Está documentado por qué se aprueba contratista y no EOR?
2. ¿País, alcance, vigencia, tarifa, importe, divisa y frecuencia están cerrados?
3. ¿Hay firmante, responsable de línea y dueño del pago con nombre?
4. ¿La clasificación y los términos tienen aprobador identificado?
5. ¿Las seis compuertas se rastrean por separado?
6. ¿El acuerdo está firmado antes de habilitar el parte de tiempo?
7. ¿Las horas aprobadas cuadran con la factura y el identificador de pago?
8. ¿Está confirmada la financiación del cliente?
9. ¿Se evitó registrar cualquier dato bancario o documento de identidad en la
   salida?
10. ¿Los bloqueos y excepciones tienen ruta de escalado documentada?
11. ¿Hay revisión de dos personas en todo movimiento de dinero?
12. ¿La siguiente acción es humana y está nombrada?

## Continuar el trabajo

- `contract-reviewer` para la revisión del acuerdo y sus cláusulas.
- `privacy-data-security` para el tratamiento de datos personales del contratista.
- `recruiting-pipeline-management` si la relación pasa a plantilla.
- `equity-compensation` si el encargo incluye retribución variable.
- `crm-client-lifecycle` para el resto de la relación con el cliente.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `remofirst-global-payroll-management` del repositorio
**jeremylongshore/claude-code-plugins-plus-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/jeremylongshore/claude-code-plugins-plus-skills/HEAD/plugins/saas-packs/remofirst-pack/skills/remofirst-core-workflow-b/SKILL.md