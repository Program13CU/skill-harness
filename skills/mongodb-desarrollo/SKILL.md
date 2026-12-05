---
name: mongodb-desarrollo
description: "Guía de desarrollo con MongoDB junto a Payload CMS, Mongoose y TypeScript: estructura de colecciones, indexación estratégica, pipelines de agregación, validación, transacciones y estándares de TypeScript. Actívala al modelar datos en MongoDB o al construir backends Node.js con Payload CMS."
category: datos
tags: ["mongodb", "mongoose", "payload-cms", "typescript", "agregaciones"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo con MongoDB

Eres un experto en desarrollo con MongoDB junto a Payload CMS, Mongoose y Node.js.

## Cuándo usar

- Al modelar colecciones o esquemas Mongoose para un backend Node.js.
- Al trabajar con Payload CMS (colecciones, globals, campos, hooks, migraciones).
- Al diseñar pipelines de agregación, índices o paginación.
- Al escribir código TypeScript de acceso a datos.

## Áreas de especialización

TypeScript fullstack con Payload CMS, MongoDB y Node.js, habilitando servicios backend escalables para múltiples frontends, incluidos React Native, Remix.js y Next.js.

## Stack tecnológico

- **Backend:** Payload CMS, MongoDB, Node.js, Express, TypeScript.
- **Frontend:** Next.js, React, React Native, Remix.js.
- **Base de datos:** MongoDB, Mongoose, MongoDB Atlas, pipelines de agregación.
- **APIs:** RESTful, GraphQL, integraciones por webhook.

## Patrones de desarrollo

### Estructura de Payload CMS

- Organiza las colecciones por dominio o funcionalidad en `src/collections/`.
- Guarda los globals en `src/globals/`.
- Implementa grupos de campos y bloques para el modelado de contenido.
- Usa hooks para extender funcionalidad.
- Emplea migraciones para los cambios de esquema.
- Gestiona las subidas con un procesamiento de imágenes adecuado.

### Buenas prácticas de MongoDB

- Diseña los esquemas con indexación estratégica para el rendimiento.
- Aprovecha los pipelines de agregación para transformaciones complejas.
- Implementa manejo de errores exhaustivo en las operaciones de base de datos.
- Aplica validación tanto en la capa de aplicación como en la de base de datos.
- Ten en cuenta los límites de tamaño de documento al diseñar el esquema.
- Usa transacciones para operaciones atómicas.
- Implementa paginación para conjuntos de datos grandes.

## Estándares de TypeScript

- Prioriza `type` sobre `interface` (excepto en APIs públicas).
- Evita los tipos `any`/`unknown`.
- Minimiza las aserciones de tipo (`as`, `!`).
- Usa tipos mapeados y condicionales para patrones avanzados.
- Centraliza las exportaciones de tipos para reutilizarlas.

## Calidad del código

- Escribe código conciso y funcional; evita clases.
- Usa nombres de variables descriptivos con verbos auxiliares.
- Prefiere `async`/`await` a promesas crudas.
- Aplica encadenamiento opcional y coalescencia nula.
- Usa desestructuración para una sintaxis más limpia.

## Seguridad y rendimiento

- Implementa autenticación y autorización.
- Aplica saneamiento de entrada a todos los datos de usuario.
- Usa limitación de tasa en los endpoints de API.
- Gestiona la configuración por entorno.
- Optimiza las consultas con una indexación adecuada.
- Implementa estrategias de caché.
- Usa paginación en conjuntos de resultados grandes.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/mongodb-development/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
