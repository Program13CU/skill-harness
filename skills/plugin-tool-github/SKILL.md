---
name: plugin-tool-github
description: "Úsala antes de llamar a github_search o github_get: encuentra repositorios e issues de GitHub, lee metadatos de repositorios, cuerpos de issues y contenido de archivos; cubre formatos de argumentos, sintaxis de búsqueda, códigos de error y alternativas."
---

# Guía de uso del conjunto de herramientas de GitHub (plugin-tool-github)

Versión del plugin: 0.1.2. Plugins relacionados: plugin-web-github (servicio del host y credenciales) y plugin-tool-bilibili (herramientas equivalentes del lado de Bilibili, útiles para verificar información entre fuentes).

## Resumen

Este plugin aporta dos herramientas: `github_search`, que busca repositorios e issues de GitHub (con la sintaxis nativa de búsqueda de GitHub), y `github_get`, que según `kind` lee los metadatos de un repositorio, el cuerpo de un issue o de una pull request, o el texto decodificado de un archivo. **No puede**: crear issues, comentar, subir código ni ninguna otra escritura; tampoco buscar dentro del código (esa interfaz exige token y falla sin él).

## Cuándo usarla

- **Sí**: para investigar el ecosistema open source (si alguien ha hecho ya X), buscar referencias de implementación, leer el README o archivos de código de un repositorio, o leer la discusión de un issue para entender los problemas de un proyecto.
- **No**: para búsquedas web generales (usa `web_search`), para escribir, ni para descargar archivos grandes.
- **Errores habituales**: invertir `owner/repo` o dejar espacios; pasar un `kind` que no encaja con los argumentos (por ejemplo `kind=issue` sin `number`); usar `github_get` con archivos de más de 1 MB.

## Cuándo llamarlas

Si necesitas **encontrar** algo, empieza por `github_search`; cuando tengas el repositorio o el issue, usa `github_get` para leer el detalle o el archivo. Si ya tienes las coordenadas exactas (`owner/repo/path`), ve directo a `github_get`.

## Parámetros en detalle

### github_search

- `query`: obligatorio, cadena. Admite la sintaxis de búsqueda de GitHub, por ejemplo `repo:vercel/next.js is:issue`, `agent harness language:typescript`, `stars:>1000`.
- `kind`: opcional, `repositories` (por defecto) o `issues` (incluye pull requests).
- `page`: opcional, entero positivo, por defecto 1.
- `perPage`: opcional, entero positivo de 1 a 30, por defecto 10. Más de 30 produce error.

Devuelve `totalCount`, `hasMore` y el array `items`, donde cada elemento trae `kind`, `htmlUrl`, `title` (el nombre completo en repositorios, el título en issues), `description`, `author`, `state` (`open`/`closed` en issues, cadena vacía en repositorios), `stars` (solo repositorios), `comments` (solo issues) y `createdAt`.

### github_get

- `kind`: obligatorio, solo `repo`, `issue` o `file`.
- `owner`: obligatorio, propietario del repositorio; solo letras, números, punto, guion y guion bajo.
- `repo`: obligatorio, nombre del repositorio con las mismas reglas.
- `number`: obligatorio cuando `kind=issue`, entero positivo.
- `path`: obligatorio cuando `kind=file`, ruta del archivo, por ejemplo `README.md` o `src/index.ts`. Las rutas con espacios, caracteres chinos u otros símbolos se codifican automáticamente por segmentos y no fallan.
- `ref`: opcional, nombre de rama o etiqueta; por defecto, la rama por defecto. Si indicas `ref`, el `htmlUrl` devuelto apunta a esa rama o etiqueta, no a HEAD.

Lo que devuelve depende de `kind`: **repo** entrega `fullName`, `stars`, `forks`, `openIssues`, `language`, `license`, `topics`, `defaultBranch`, `archived`, `createdAt`, `pushedAt` y `description`; **issue** entrega `number`, `title`, `body`, `state`, `author`, `labels`, `comments`, `pullRequest`, `createdAt` y `updatedAt`; **file** entrega `path`, `size`, `content` y `truncated`. Hay dos límites para el contenido de archivos: la capa de herramientas trunca por encima de 200 000 caracteres y marca `truncated=true`; la capa del proveedor responde `GITHUB_FILE_TOO_LARGE` sin enviar contenido para archivos de más de 1 MB (en ese caso ni se llega a truncar).

## Ejemplos mínimos de llamada

- Investigar «¿alguien ha hecho un agent harness?»: `github_search` con `query` = `agent harness language:typescript` y `kind` = `repositories`.
- Leer el detalle de un repositorio: `github_get` con `kind` = `repo`, `owner` = `vercel`, `repo` = `next.js`.
- Leer el cuerpo de un issue: `github_get` con `kind` = `issue`, `owner` = `vercel`, `repo` = `next.js`, `number` = `86184`.
- Leer un archivo: `github_get` con `kind` = `file`, `owner` = `open-webui`, `repo` = `open-webui`, `path` = `README.md`.

Al citar, usa el campo `htmlUrl` que devuelve la herramienta.

## Errores frecuentes y cómo evitarlos

- `GITHUB_UNAUTHORIZED`: ese dato requiere token (típicamente la búsqueda de código); usa la búsqueda de repositorios o de issues, o avisa de que hace falta un token.
- `GITHUB_FORBIDDEN`: límite de peticiones (anónimo: 60 por IP y hora) o permisos insuficientes; reduce llamadas y agrupa consultas.
- `GITHUB_NOT_FOUND`: el repositorio, issue o ruta no existe; revisa la ortografía de `owner/repo` y la rama por defecto.
- `GITHUB_FILE_TOO_LARGE`: el archivo supera 1 MB y la API no envía contenido; lee un archivo o una subruta más pequeños.
- `GITHUB_API_ERROR` con 422: la sintaxis de búsqueda no es válida; simplifica la consulta.
- Si salen pocos resultados, prueba palabras clave más amplias o quita filtros como `stars:`.
- Las consultas exactas entre comillas o con frases muy largas suelen devolver 0 resultados: es una característica de la sintaxis, no un fallo de la herramienta; divídelas en 2 o 3 palabras clave amplias y reintenta.

## Excepciones y alternativas

- Fallo de red (`GITHUB_REQUEST_FAILED`): reintenta una vez; si sigue fallando, avisa de que se pruebe más tarde. Si el entorno tiene un intermediario TLS, el servidor debe ejecutarse con `NODE_OPTIONS=--use-system-ca`; ese tipo de error no lo puede arreglar esta herramienta, así que informa del problema del entorno.
- Límite anónimo agotado: aprovecha primero los fragmentos y `htmlUrl` de los resultados de búsqueda y reserva `github_get` para lo más importante.
- Si no puedes obtener el cuerpo, cita el `htmlUrl` para que la persona lo revise; no inventes el contenido del repositorio.