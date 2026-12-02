---
name: plugin-web-github
description: "Úsala al configurar o diagnosticar el servicio de host ctx.github que hay detrás de las herramientas de GitHub: elección de proveedor, credencial GITHUB_TOKEN, límites de peticiones, la advertencia sobre interceptación TLS y la tabla completa de códigos GithubError."
---

# Servicio de host de GitHub y resolución de problemas (plugin-web-github)

Versión del plugin: 0.1.2. Plugin relacionado: plugin-tool-github (uso de las herramientas del lado del modelo; en uso normal, empieza por esa skill).

## Resumen

Este plugin es el servicio del lado del host `ctx.github` y el proveedor REST `github-api`: se encarga de la búsqueda de repositorios e issues, del detalle de repositorios e issues, de la decodificación base64 de archivos, del mapeo de estados HTTP y de los tiempos de espera. **No es una herramienta del modelo y no se puede llamar directamente**; el modelo lo usa indirectamente a través de las dos herramientas de plugin-tool-github.

## Cuándo usarla

- **Sí**: para averiguar por qué falla una herramienta, entender los códigos de error, o configurar el token o el endpoint.
- **No**: para tratarla como una herramienta invocable; tampoco para operaciones de escritura (este servicio solo implementa lectura).
- **Errores habituales**: confundir el límite anónimo de 60 peticiones por hora con una avería; arrancar el servidor sin `--use-system-ca` en entornos con un intermediario TLS.

## Comportamiento clave

- Por defecto el acceso es anónimo: 60 peticiones por IP y hora. Al configurar un token sube a 5000 y se habilita la búsqueda de código.
- Orden de resolución del token: valor literal en la configuración, después el *seam* de credenciales y por último la variable de entorno `GITHUB_TOKEN` (se envía como cabecera Bearer).
- Todas las peticiones rechazan redirecciones; el token solo se envía al host de API configurado.
- Las rutas de archivo se codifican segmento a segmento (los nombres con espacios, caracteres chinos, `#` o `?` no fallan); el `htmlUrl` devuelto incluye la `ref` solicitada (HEAD si no se indica), para que el enlace apunte a la versión correcta.
- Los archivos de más de 1 MB no se devuelven y producen `GITHUB_FILE_TOO_LARGE`; los de menos de 1 MB los trunca la capa de herramientas a 200 000 caracteres (ver la descripción de `truncated` en plugin-tool-github). Los dos límites son independientes.

## Claves de configuración (capa de despliegue)

`provider` (por defecto, la variable de entorno `DSH_GITHUB_PROVIDER`), `baseUrl` (por defecto, `api.github.com`), `token` (valor literal, secreto), `tokenEnv` (por defecto, `GITHUB_TOKEN`), `userAgent` (por defecto, `dsh-web-github`) y `requestTimeoutMs` (por defecto, 30000).

## Tabla de códigos de error

- `GITHUB_UNAUTHORIZED`: 401, hace falta un token (típicamente para la búsqueda de código).
- `GITHUB_FORBIDDEN`: 403, límite de peticiones o permisos insuficientes.
- `GITHUB_NOT_FOUND`: 404, el recurso no existe.
- `GITHUB_API_ERROR`: 422 si la sintaxis de búsqueda no es válida, u otro código distinto de 2xx.
- `GITHUB_BAD_RESPONSE`: la respuesta no es JSON.
- `GITHUB_REDIRECT_REFUSED`: apareció una redirección; la protección de credenciales actuó.
- `GITHUB_REQUEST_FAILED`: fallo de red; si la máquina tiene un intermediario TLS, el servidor debe ejecutarse con `NODE_OPTIONS=--use-system-ca`.
- `GITHUB_FILE_TOO_LARGE`: el archivo supera 1 MB.
- `GITHUB_PROVIDER_*`: error de selección de proveedor, es un problema de configuración del despliegue.

## Excepciones y alternativas

Cuando una herramienta falla, clasifica por código de error antes de decidir si reintentar o cambiar de camino (detalle en plugin-tool-github). Si el problema es de credenciales, revisa `GITHUB_TOKEN` en el archivo `.env` de `DSH_HOME` en el despliegue; este plugin no crea ni renueva tokens (los tokens fine-grained de GitHub duran como máximo un año y hay que reemplazarlos a mano).