---
name: seguridad-estandares
description: "Aplica estándares de seguridad en backend, microservicios y código que maneja datos sensibles o entradas externas: validación de entrada, autenticación, gestión de secretos y prevención de inyección, XSS y CSRF. Actívala al escribir o revisar servicios backend, APIs o cualquier código que trate credenciales o input de usuario."
category: seguridad
tags: ["seguridad", "backend", "owasp", "validacion", "secretos"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de seguridad

Aplica estos principios al desarrollar servicios backend, microservicios y cualquier código que maneje datos sensibles o entradas externas.

## Cuándo usar

- Al escribir o revisar código backend, microservicios o APIs.
- Cuando el código recibe input de usuario, ficheros o servicios externos.
- Al tratar credenciales, sesiones, tokens o datos personales.
- Antes de exponer un servicio en producción.

## Validación y saneamiento de entrada

- Valida y sanea de forma rigurosa, sobre todo lo que venga de fuentes externas.
- Valida todo input de usuario en la frontera de la aplicación.
- Prefiere listas de permitidos (allowlist) sobre listas de denegados (denylist).
- Sanea los datos antes de almacenarlos o mostrarlos, para evitar inyecciones.
- Implementa comprobación estricta de tipos y validación de esquema.

## Autenticación y autorización

- Usa valores por defecto seguros en JWT, cookies y configuración.
- Implementa expiración de tokens y mecanismos de refresco.
- Guarda los secretos en variables de entorno o gestores de secretos.
- Nunca codifiques credenciales ni claves de API en el código fuente.
- Usa algoritmos de hash de contraseñas seguros (bcrypt, Argon2).

## Límites de permisos

- Aísla las operaciones sensibles con límites de permiso claros.
- Aplica el principio de mínimo privilegio en todo el sistema.
- Implementa control de acceso basado en roles (RBAC) donde corresponda.
- Audita y registra el acceso a recursos sensibles.
- Usa cuentas de servicio separadas para componentes distintos.

## Resiliencia y protección

- Implementa reintentos, backoff exponencial y timeouts en todas las llamadas externas.
- Despliega disyuntores (circuit breakers) y limitación de tasa.
- Considera limitación de tasa distribuida para evitar abuso entre servicios (p. ej. con Redis).
- Implementa throttling de peticiones para prevenir denegación de servicio.
- Usa pool de conexiones con límites adecuados.

## Configuración segura

- Usa HTTPS/TLS en todas las comunicaciones de red.
- Configura cabeceras HTTP seguras (HSTS, CSP, X-Frame-Options).
- Desactiva los mensajes de error verbosos en producción.
- Mantén las dependencias actualizadas y escanéalas en busca de vulnerabilidades.
- Usa valores por defecto seguros y falla de forma segura.

## Manejo de errores

- Implementa manejo de errores exhaustivo en toda la aplicación.
- Nunca expongas trazas de pila ni detalles internos al usuario final.
- Registra los eventos relevantes para seguridad con el detalle adecuado.
- Propaga el contexto para depurar sin comprometer la seguridad.
- Gestiona con elegancia los fallos de autenticación y autorización.

## Gestión de secretos

- Usa variables de entorno o gestores de secretos dedicados.
- Rota credenciales y claves con regularidad.
- Aplica buenas prácticas de gestión de claves.
- Evita registrar información sensible en logs.
- Usa cifrado en reposo para almacenar datos sensibles.

## Prevención de inyección SQL

- Usa consultas parametrizadas o sentencias preparadas.
- Nunca concatenes input de usuario en consultas SQL.
- Usa las funciones del ORM que escapan valores automáticamente.
- Valida y sanea toda entrada hacia la base de datos.
- Limita los permisos del usuario de base de datos.

## Prevención de XSS

- Escapa toda salida que se renderice en HTML.
- Usa cabeceras Content Security Policy.
- Sanea el contenido generado por usuarios antes de mostrarlo.
- Usa las funciones de escape que proporciona el framework.
- Evita `innerHTML` y APIs peligrosas similares.

## Prevención de CSRF

- Implementa tokens CSRF para operaciones que cambian estado.
- Verifica las cabeceras `Origin` y `Referer`.
- Usa el atributo `SameSite` en cookies.
- Exige reautenticación para acciones sensibles.
- Implementa una gestión de sesión correcta.

## Seguridad de API

- Implementa autenticación de API (JWT, claves de API, OAuth).
- Usa limitación de tasa para evitar abusos.
- Valida los tipos de contenido de las peticiones.
- Implementa límites de tamaño de petición.
- Registra el acceso a la API para auditoría.

## Seguridad de dependencias

- Audita las dependencias periódicamente en busca de vulnerabilidades.
- Usa lockfiles para asegurar versiones consistentes.
- Elimina dependencias que no uses.
- Vigila los avisos de seguridad de tu stack.
- Implementa escaneo automático de vulnerabilidades en CI/CD.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/security-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
