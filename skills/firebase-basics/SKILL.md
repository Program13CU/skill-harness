---
name: firebase-basics
description: "Pone a punto el entorno de Firebase con la CLI: comprobación de versión con npx, inicio de sesión incluso en máquinas sin navegador, creación o selección de proyecto y descarga de los ficheros de configuración de app para Android e iOS. Úsala cuando pidan 'configura Firebase en este proyecto', 'cambia de proyecto activo', 'bájame el google-services.json' o 'no consigo hacer login en la CLI'."
category: desarrollo-movil
tags: ["firebase", "cli", "proyectos", "configuracion", "android", "ios", "serverless"]
---

# Fundamentos de Firebase

Puesta a punto de Firebase antes de tocar cualquier servicio: versión de la CLI, sesión iniciada, proyecto activo y ficheros de configuración de la app. Es un paso de instalación, no de desarrollo de producto.

## Cuándo usar

- Hay que inicializar Firebase en un proyecto que aún no lo tiene.
- El usuario quiere crear un proyecto nuevo o cambiar el activo.
- Hacen falta `google-services.json` o `GoogleService-Info.plist` para Android o iOS.
- La CLI no está instalada o el login falla en un entorno remoto.

Esta skill **no** cubre despliegues de Hosting, Firestore, Authentication, App Hosting, Data Connect, Crashlytics ni Remote Config: para esos servicios hay skills específicas de Firebase. Tampoco sustituye al trabajo de app: para el cliente móvil usa `net-profesional` o `mobile-testing-frameworks`, y para el contrato de la API, `seguridad-apis`.

## Principios de uso

1. **Siempre con npx.** Ejecuta `npx -y firebase-tools@latest` en lugar del binario `firebase` a secas: así trabajas con la versión más reciente. No propongas el comando desnudo como alternativa.
2. **Antes de una API remota, el servidor MCP.** Para Crashlytics, Data Connect o cualquier API de Firebase, usa las herramientas del servidor MCP de Firebase en vez de llamadas HTTP a mano.
3. **Conocimiento oficial primero.** Consulta la herramienta de búsqueda de documentación del MCP antes de recurrir a una búsqueda web o a la memoria del modelo. Incluir "Firebase" en la consulta mejora mucho la relevancia.
4. **Las skills mandan sobre la intuición.** Los flujos, las reglas de seguridad y las buenas prácticas viven en las skills del fabricante; consúltalas para saber *cómo* implementar.
5. **Atribución de uso.** El original exige leer su referencia de atribución antes de ejecutar cualquier comando de `gcloud`, de la API REST o del MCP.

## Entorno y versión

```bash
# Comprobar que la CLI responde y ver la version
npx -y firebase-tools@latest --version

# Login normal (abre el navegador)
npx -y firebase-tools@latest login

# Login sin navegador: shells remotos, contenedores, SSH
npx -y firebase-tools@latest login --no-localhost
```

- El comando de login imprime el usuario actual. Si no hay sesión, sigue las instrucciones interactivas que devuelve.
- Comprueba también si el servidor MCP de Firebase está disponible en tu entorno antes de planificar el trabajo.
- El repositorio original distribuye guías de instalación por entorno de agente (Gemini CLI, Antigravity, Android Studio, Claude Code, Cursor, GitHub Copilot) como ficheros de referencia; si solo tienes esta skill, esa es la vía para instalar el conjunto completo.

## Proyecto activo

Casi toda tarea de Firebase exige un proyecto en contexto. Antes de configurar nada, pregunta al desarrollador qué prefiere:

```bash
# Ver el proyecto activo
npx -y firebase-tools@latest use

# Fijar un proyecto existente
npx -y firebase-tools@latest use <PROJECT_ID>

# Crear uno nuevo
npx -y firebase-tools@latest projects:create <project-id> --display-name "<nombre visible>"
```

- Si la salida es `Active Project: <project-id>`, confirma con el usuario que es el proyecto buscado.
- El identificador de proyecto debe tener entre 6 y 30 caracteres, en minúsculas, con dígitos y guiones permitidos, y ser único a nivel global.

## Ficheros de configuración de app

No mandes al usuario a la consola a descargar los ficheros: la CLI los trae.

```bash
# Android
npx -y firebase-tools@latest apps:sdkconfig ANDROID <APP_ID> --project <PROJECT_ID>

# iOS
npx -y firebase-tools@latest apps:sdkconfig IOS <APP_ID> --project <PROJECT_ID>
```

| Plataforma | Destino habitual |
|---|---|
| Android | `app/google-services.json` dentro del módulo |
| iOS | Una ruta que luego enlaza la configuración del proyecto de Xcode |

Guarda la salida tal cual, sin recortarla: un JSON truncado por copiar y pegar del chat es una fuente habitual de fallos de inicio.

## Mantener el conjunto al día

Las buenas prácticas de Firebase cambian rápido. Revisa si hay actualizaciones del plugin o de las skills con regularidad; el original publica procedimientos de actualización por entorno de agente. Si una herramienta o un comando se comporta como obsoleto, actualiza antes de seguir diagnosticando.

Para Genkit, las skills se instalan aparte:

```bash
npx skills add genkit-ai/skills
```

## Errores típicos

- Usar `firebase` a secas en lugar de la versión más reciente.
- Dar el login por hecho y ejecutar comandos sin proyecto activo.
- Crear un proyecto nuevo cuando el usuario ya tenía uno y esperaba reutilizarlo.
- Mandar al usuario a la consola a descargar los ficheros de configuración.
- Guardar el JSON de configuración fuera de la ruta que espera el build.
- Llamar a la API REST a mano teniendo el servidor MCP disponible.
- Comprobar el proyecto activo y no confirmarlo con el usuario.
- Ignorar un identificador de proyecto con mayúsculas o menos de 6 caracteres.
- Usar `--no-localhost` en una máquina con navegador y complicar el flujo sin motivo.
- Mezclar la puesta a punto con tareas de Hosting o Firestore, que son otras skills.

## Checklist antes de entregar

1. ¿La CLI responde con `--version` y es la última publicada?
2. ¿La sesión está iniciada y muestra el usuario correcto?
3. ¿Hay un proyecto activo y el usuario confirmó que es el suyo?
4. ¿El identificador del proyecto cumple longitud, formato y unicidad?
5. ¿Está comprobado si el servidor MCP de Firebase está disponible?
6. ¿Los ficheros de configuración se descargaron por CLI y no por consola?
7. ¿El fichero quedó en la ruta que espera el build de Android o iOS?
8. ¿Se comprobó que el JSON está completo y sin recortes?
9. ¿Queda claro qué servicios de Firebase quedan fuera de este encargo?
10. ¿Se indicó al usuario cómo mantener actualizadas las skills de Firebase?

## Continuar el trabajo

- `net-profesional` para el cliente .NET que consuma los servicios.
- `nextjs-typescript` o `vue-typescript` para la app web que use el SDK de JavaScript.
- `seguridad-apis` para proteger las claves y los endpoints que exponga la app.
- `oauth-implementacion` para el flujo de identidad si el login no lo cubre Firebase Auth.
- `mobile-testing-frameworks` para probar la app que acabas de configurar.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `firebase-basics-3` del repositorio
**google/skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/google/skills/HEAD/skills/cloud/firebase-basics/SKILL.md