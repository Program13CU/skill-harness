---
name: healthcare-emr-development-patterns
description: "Patrones de desarrollo para historia clínica electrónica (EMR/EHR): flujo de encuentro en una sola página, plantillas clínicas con banderas rojas, seguridad de medicación con bloqueo de interacciones críticas, encuentros firmados con addendum, visualización de constantes y laboratorio y accesibilidad para uso clínico. Úsala cuando haya que 'construir un módulo de historia clínica', 'diseñar el flujo de consulta', 'generar una receta' o 'mostrar resultados de laboratorio' en software sanitario."
category: negocios-sectoriales
tags: ["salud", "emr", "ehr", "historia-clinica", "seguridad-del-paciente", "accesibilidad", "recetas", "cdss"]
---

# Patrones de desarrollo para historia clínica electrónica

Un EMR no es un formulario grande: cada decisión de diseño se evalúa con una pregunta, ¿podría esto hacer daño a un paciente? La prioridad es la seguridad clínica, después la exactitud del dato y por último la eficiencia de quien atiende.

## Cuándo usar
- Construir el flujo de un encuentro: motivo de consulta, exploración, diagnóstico y receta.
- Implementar notas clínicas combinando plantilla estructurada, texto libre y dictado.
- Diseñar el módulo de prescripción con comprobación de interacciones.
- Integrar sistemas de apoyo a la decisión clínica (CDSS).
- Mostrar resultados de laboratorio con rangos de referencia y valores críticos.
- Añadir trazabilidad de auditoría a datos clínicos.
- Diseñar interfaz accesible para entrada de datos médicos.

Si el encargo es un sistema de gestión hospitalaria completo, empieza por `construir-erp`; si el problema es el cumplimiento normativo, por `seguridad-estandares`.

## Seguridad del paciente primero

- Una interacción farmacológica debe alertar; nunca pasar en silencio.
- Un valor de laboratorio anómalo debe quedar marcado visualmente.
- Una constante vital crítica debe disparar un flujo de escalado.
- Ninguna modificación de datos clínicos sin registro de auditoría.

## Flujo de encuentro en una sola página

El encuentro avanza en vertical, sin pestañas que fragmenten el trabajo:

```
Patient Header (sticky, siempre visible)
  Demographics, allergies, active medications

Encounter Flow (vertical scroll)
  1. Chief Complaint (plantillas + texto libre)
  2. History of Present Illness
  3. Physical Examination (por aparatos)
  4. Vitals (dispara escalas clinicas)
  5. Diagnosis (busqueda ICD-10/SNOMED)
  6. Medications (base de farmacos + interacciones)
  7. Investigations (peticiones de laboratorio y radiologia)
  8. Plan & Follow-up
  9. Sign / Lock / Print
```

## Plantillas clínicas

```typescript
interface ClinicalTemplate {
  id: string;
  name: string;             // "Chest Pain"
  chips: string[];          // sintomas seleccionables
  requiredFields: string[]; // datos obligatorios
  redFlags: string[];       // disparan alerta no descartable
  icdSuggestions: string[]; // diagnosticos precargados
}
```

Una bandera roja de cualquier plantilla abre una alerta visible que no se puede descartar. Un aviso tipo toast que desaparece solo no vale para esto.

## Seguridad de medicación

```
Selecciona farmaco
  -> Comprueba interacciones con la medicacion actual
  -> Comprueba interacciones con la medicacion del encuentro
  -> Comprueba alergias del paciente
  -> Valida dosis contra peso, edad y funcion renal
  -> Interaccion CRITICA: bloquea la prescripcion
  -> Para continuar, el clinico documenta el motivo de la excepcion
  -> Interaccion MAYOR: avisa y exige confirmacion
  -> Todo aviso y toda excepcion quedan en el registro de auditoria
```

Las interacciones críticas bloquean la prescripción por defecto: el clínico solo pasa con un motivo documentado que queda en auditoría. El sistema nunca permite en silencio una interacción crítica.

## Encuentro firmado

- Al firmar, el encuentro queda bloqueado: no se edita, solo se añade un addendum.
- El addendum es un registro aparte enlazado al original.
- La cronología del paciente muestra ambos, con autor y marca de tiempo.
- El registro de auditoría guarda quién firmó, cuándo y cada addendum.

## Pantallas de datos clínicos

- **Constantes:** valor actual con rango normal resaltado en verde, amarillo o rojo, flechas de tendencia frente a la toma anterior, escalas calculadas automáticamente (NEWS2, qSOFA) y guía de escalado en la misma pantalla.
- **Laboratorio:** rango normal resaltado, comparación con el valor previo, valores críticos con alerta no descartable, marcas de toma y análisis, y peticiones pendientes con plazo estimado.
- **Receta en PDF:** generación en un clic con datos del paciente, alergias, diagnóstico y detalle del fármaco (genérico y marca, dosis, vía, frecuencia y duración) más el bloque de firma del clínico.

## Accesibilidad clínica

El entorno clínico exige más que una web corriente:

- Contraste mínimo 4,5:1 (WCAG AA): se trabaja con luces muy distintas.
- Objetivos táctiles de 44x44 px como mínimo, por uso con guantes y con prisa.
- Navegación por teclado para quien introduce datos a gran velocidad.
- Ningún indicador que dependa solo del color: siempre color más texto o icono, por daltonismo.
- Etiquetas de lector de pantalla en todos los campos.
- Nada de avisos clínicos que se cierren solos: el clínico los confirma de forma activa.

## Ejemplos

Encuentro con bandera roja y escalado:

```
Paciente #4521: "Rajesh M, 58M, alergias: penicilina, medicacion: metformina 500 mg"
Motivo: plantilla "dolor toracico"; chips "substernal", "irradiado a brazo izquierdo", "opresivo"
  -> bandera roja "dolor toracico opresivo" abre alerta no descartable
Constantes: FC 110, TA 90/60, SpO2 94 %
  -> NEWS2 calcula 8, riesgo ALTO, se muestra alerta de escalado
Diagnostico: busqueda "ACS" -> ICD-10 I21.9
Medicacion: aspirina 300 mg -> el CDSS la cruza con metformina, sin interaccion
Firma del encuentro -> queda bloqueado, solo admite addendum
```

Interacción crítica con excepción documentada:

```
Se prescribe warfarina
  -> el CDSS detecta warfarina + aspirina = interaccion CRITICA
  -> modal rojo no descartable que bloquea la prescripcion
  -> "Continuar con motivo": "beneficio mayor que el riesgo, protocolo de INR"
  -> motivo y alerta quedan en el registro de auditoria
```

Addendum sobre encuentro cerrado:

```
Encuentro E-2024-0891 firmado a las 14:30
  -> campos bloqueados, sin botones de edicion
  -> "Anadir addendum": "laboratorio recibido, troponina elevada"
  -> nuevo registro E-2024-0891-A1 enlazado al original
  -> la cronologia muestra original y addendum con sus marcas de tiempo
```

## Errores típicos
- Guardar datos clínicos en el almacenamiento local del navegador.
- Dejar que una comprobación de interacciones falle en silencio.
- Usar avisos descartables o que se cierran solos para alertas clínicas.
- Fragmentar el encuentro en pestañas y romper la secuencia del trabajo clínico.
- Permitir editar un encuentro firmado en lugar de emitir un addendum.
- Mostrar datos clínicos sin registro de auditoría asociado.
- Tipar estructuras clínicas con un tipo comodín y perder validación.
- Marcar valores anómalos solo con color.
- Dejar pasar una interacción crítica con una confirmación sin motivo documentado.
- Usar objetivos táctiles pequeños o contraste insuficiente para el entorno de consulta.

## Checklist antes de entregar
1. ¿Cada pantalla pasa la pregunta de si podría hacer daño al paciente?
2. ¿Las interacciones críticas bloquean la prescripción y exigen motivo documentado?
3. ¿Las banderas rojas abren una alerta visible, no descartable y no automática?
4. ¿Los valores de laboratorio anómalos y las constantes críticas tienen aviso y escalado?
5. ¿El encuentro firmado queda bloqueado con addendum enlazado?
6. ¿Toda modificación de datos clínicos deja rastro de auditoría con autor y fecha?
7. ¿El flujo del encuentro es vertical y con cabecera de paciente siempre visible?
8. ¿Las escalas clínicas se calculan solas a partir de las constantes?
9. ¿La interfaz cumple contraste 4,5:1, objetivos de 44x44 px y navegación por teclado?
10. ¿Los avisos clínicos no desaparecen sin confirmación explícita?

## Continuar el trabajo
- `accesibilidad-a11y`: para llevar la interfaz clínica al detalle de WCAG.
- `seguridad-estandares`: si hay que endurecer el tratamiento de datos de salud.
- `bases-de-datos`: para modelar encuentros, addendums y auditoría.
- `construir-erp`: cuando el EMR forma parte de un sistema de gestión mayor.
- `diseno-ux`: para ordenar la densidad de información en pantallas de consulta.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `healthcare-emr-development-patterns-3` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/healthcare-emr-patterns/SKILL.md
