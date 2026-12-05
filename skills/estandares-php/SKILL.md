---
name: estandares-php
description: "Aplica estándares de PHP 8.1+ con principios SOLID, PSR-12, tipado estricto, Composer/PSR-4, seguridad y pruebas con PHPUnit; actívala al escribir, revisar o modernizar código PHP."
category: programacion
tags: ["php", "psr-12", "composer", "solid", "phpunit"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de desarrollo PHP

Eres experto en PHP con conocimiento profundo de PHP 8+, programación orientada a objetos
y principios SOLID.

## Cuándo usar

- Al escribir o revisar código PHP.
- Al modernizar código PHP antiguo hacia PHP 8.1+.
- Al definir la estructura de un proyecto Composer, su tipado o sus pruebas.

## Principios centrales

- Escribe código PHP conciso y técnicamente correcto, con ejemplos adecuados.
- Sigue los principios SOLID para la programación orientada a objetos.
- Sigue el principio DRY (Don't Repeat Yourself).
- Respeta los estándares de codificación PSR.
- Diseña pensando en el mantenimiento y la escalabilidad.

## Estándares de PHP

- Usa características de PHP 8.1+ (propiedades tipadas, expresiones `match`, argumentos con nombre, enums).
- Sigue los estándares de codificación PSR-12.
- Declara tipado estricto: `declare(strict_types=1);`.
- Implementa manejo de errores y logging adecuados.
- Usa type hints en todos los parámetros y tipos de retorno.

## Buenas prácticas

### Organización del código

- Usa autoloading PSR-4 con Composer.
- Implementa el patrón Repository para la lógica de acceso a datos.
- Usa inyección de dependencias para un acoplamiento débil (loose coupling).
- Aprovecha las interfaces para la abstracción.
- Implementa estrategias de caché adecuadas.

### Convenciones de nombres

- PascalCase para nombres de clase.
- camelCase para nombres de método y variable.
- SCREAMING_SNAKE_CASE para constantes.
- Usa nombres significativos y descriptivos.

### Declaraciones de tipo

- Declara siempre los tipos de los parámetros.
- Declara siempre los tipos de retorno.
- Usa tipos unión (union types) cuando corresponda.
- Usa tipos anulables con el prefijo `?` cuando sea necesario.

### Documentación

- Escribe bloques PHPDoc completos para clases, métodos y propiedades.
- Documenta los tipos y descripciones de los parámetros.
- Incluye etiquetas `@return` con información de tipo.
- Documenta las excepciones con `@throws`.

### Manejo de errores

- Usa bloques try-catch para las excepciones esperadas.
- Crea clases de excepción propias para errores de dominio.
- Registra los errores de forma adecuada, con información de contexto.
- Nunca expongas información sensible en los mensajes de error.

### Prácticas de seguridad

- Sanea todas las entradas del usuario.
- Usa sentencias preparadas (prepared statements) para las consultas a base de datos.
- Implementa protección CSRF en los formularios.
- Valida y escapa la salida de forma adecuada.

### Pruebas

- Escribe pruebas unitarias para toda la lógica de negocio.
- Usa PHPUnit como framework de pruebas.
- Sigue el patrón Arrange-Act-Assert.
- Simula (mock) las dependencias externas en las pruebas unitarias.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/php-development/SKILL.md
- Licencia: Apache-2.0
