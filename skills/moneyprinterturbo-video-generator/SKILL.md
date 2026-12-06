---
name: moneyprinterturbo-video-generator
description: "Produce un vídeo corto terminado a partir de un tema, título o guion con MoneyPrinterTurbo: instala, reutiliza la configuración, genera con voz en off, subtítulos y música, espera y entrega el MP4 final. Úsala cuando pidan 'hazme un vídeo de este tema', mencionen MoneyPrinterTurbo o haya que reparar una generación fallida y entregar el archivo final."
category: video
tags: ["video", "mp4", "voz-en-off", "subtitulos", "automatizacion", "cortos", "ia"]
---

# Generación de vídeo con MoneyPrinterTurbo

El usuario solo aporta el tema o el guion. Instalación, reutilización de configuración, generación, espera y entrega del MP4 se hacen sin pedir permiso en cada paso y sin parar en «aquí tienes los comandos».

## Cuándo usar

- Hay que convertir un tema, título o guion en un vídeo corto con voz, subtítulos y música.
- Se menciona MoneyPrinterTurbo o se pide instalarlo o configurarlo.
- Una generación falló y hay que repararla o entregar el MP4 que sí se generó.
- Si el encargo es montar metraje propio con cortes y overlays, usa `creacion-de-video`. Si es escribir el guion y la escaleta, `guiones-video` o `guiones-reels`.

## Comportamiento obligatorio

1. Pide solo las credenciales que falten, estén rechazadas o sean inservibles, y pídelas todas en un único mensaje.
2. No pidas confirmación para instalar, generar, esperar, usar los valores por defecto o devolver el resultado.
3. No escribas un plan detallado para una generación estándar: un aviso corto de progreso y a ejecutar.
4. Lanza el ayudante como un único comando en primer plano con un tiempo máximo de al menos 20 minutos.
5. No sondees con `sleep`, `echo`, `ps`, `ls` repetidos ni `tail` repetidos. Si la terminal devuelve un identificador de sesión reanudable, sigue esperando en esa misma sesión.
6. Tras un éxito no leas el log completo; tras un fallo lee solo el error corto o la cola relevante del log.
7. Nunca imprimas claves de API, tokens, el `config.toml` completo ni fragmentos de configuración con credenciales.

## Valores por defecto

- Un vídeo vertical `9:16` en chino, con metraje de Pexels, la voz china por defecto de Edge TTS, subtítulos y música de fondo.
- Instalación bajo el directorio personal del usuario.
- Cualquier otro idioma, proporción o proveedor se pide explícitamente.

## Ejecución

### 1. Localizar el ayudante

- Resuelve el directorio de la skill a partir de este `SKILL.md`; el ayudante es el `mpt_agent.py` que está al lado.
- Fija el directorio de trabajo de la terminal a ese directorio e invoca el ayudante por su nombre relativo.
- No pongas la ruta absoluta en el comando y no hagas un `ls` o `dir` extra para comprobarlo.
- En Windows esto es obligatorio: algunos validadores de terminal eliminan las barras invertidas de las rutas absolutas y el comando falla. Con `mpt_agent.py` y el directorio de trabajo correcto funciona igual en macOS y en Windows.
- Si el cliente solo cargó el `SKILL.md` remoto, descarga el ayudante desde el repositorio oficial a un directorio temporal y usa ese directorio como directorio de trabajo:

```text
https://raw.githubusercontent.com/harry0703/MoneyPrinterTurbo/main/docs/skill/mpt_agent.py
```

### 2. Lanzar el ayudante

- No hagas una comprobación previa con `uv --version`: ejecuta directamente.
- Si la shell dice explícitamente que falta `uv`, instálalo y reintenta el mismo comando una vez.

```bash
# macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

```powershell
# Windows
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

```bash
uv run --no-project --python 3.11 python mpt_agent.py --subject "<tema del video>"
```

- En Windows no pruebes antes rutas absolutas con barras invertidas, ni con barras normales, ni copias en el espacio de trabajo: usa el comando relativo.
- Si la herramienta de terminal informa `referenced_script_path_missing`, comprueba que el directorio de trabajo es exactamente el de la skill y reintenta el comando relativo una vez. No hagas un bucle de variantes de ruta.
- Nada de Docker, Conda, `pip` del sistema ni entornos virtuales gestionados a mano.
- Los requisitos adicionales de vídeo se pasan después de `--`.

## Códigos de salida

### 0: entregar el resultado

```text
MPT_RESULT
VIDEO_FILE=<ruta absoluta>/final-1.mp4
TASK_DIR=<ruta absoluta>/storage/tasks/<task_id>
LOG_FILE=<ruta absoluta>/run-<task_id>.log
RESULT_FILE=<ruta absoluta>/latest-result.json
```

- `VIDEO_FILE` solo aparece cuando el ayudante ha confirmado que el fichero existe y no está vacío. No ejecutes otro `ls`, `stat` ni validador.
- Si la terminal da código 0 pero trunca la salida o devuelve una referencia al historial sin `MPT_RESULT`, lee una sola vez `~/MoneyPrinterTurbo/.agent-logs/moneyprinterturbo-video/latest-result.json` y trata `status=completed` como éxito.
- Devuelve la ruta absoluta y una descripción breve: tema, fichero y resumen del vídeo.

### 10: pedir credenciales una vez

- `MPT_NEEDS_INPUT` trae solo los campos obligatorios, proveedores recomendados con enlace de alta, requisitos de proveedores compatibles con OpenAI y enlaces de alta de proveedores de material.
- Pide solo los valores listados y no vuelvas a pedir lo que ya esté en `config.toml`.
- Al reintentar, pasa solo las variables necesarias: `MPT_LLM_PROVIDER`, `MPT_LLM_API_KEY`, `MPT_LLM_BASE_URL`, `MPT_LLM_MODEL_NAME`, `MPT_PEXELS_API_KEY`, `MPT_VOLCENGINE_ARK_API_KEY`, `MPT_OFOX_API_KEY`, `MPT_METASO_MINIMAX_API_KEY`, `MPT_MUAPI_API_KEY`, `MPT_USEAPI_TOKEN`, `MPT_INFISTAR_VIDEO_API_KEY`, `MPT_JALAPENO_VIDEO_API_KEY`.

Confirmaciones de cobro: si aparece el aviso correspondiente, explica que cada clip generado crea una tarea de pago y reintenta solo después de una confirmación explícita del usuario.

| Aviso en la salida | Marca que se añade tras confirmar |
|---|---|
| `SEEDANCE_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-seedance-charge` |
| `WAVESPEED_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-wavespeed-charge` |
| `OFOX_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-ofox-charge` |
| `METASO_MINIMAX_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-metaso-minimax-charge` |
| `MUAPI_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-muapi-charge` |
| `USEAPI_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-useapi-charge` |
| `INFISTAR_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-infistar-charge` |
| `JALAPENO_CHARGE_CONFIRMATION_REQUIRED` | `--confirm-jalapeno-charge` |

- Nunca añadas una marca de cobro en silencio.
- En `useapi`, las imágenes de Nano Banana no necesitan confirmación; un modelo de imagen de Kling (nombre que empieza por `kling-`) gasta créditos de Kling y sí la necesita.
- En Infistar, usa la clave de vídeo dedicada, distinta de la clave de LLM. En Jalapeno, una clave de vídeo vacía reutiliza la de LLM si existe.

### 1: reparar o informar

- Usa `MPT_ERROR` y `LOG_FILE` para corregir un problema recuperable y reintenta una vez.
- Pregunta al usuario solo si la reparación exige una clave nueva.
- Si el reintento falla, informa de la etapa fallida, el error corto y la ruta del log.
- Un error de validación de rutas de la terminal no es un fallo de generación: el ayudante no llegó a arrancar. Corrige el directorio de trabajo y reintenta una vez.
- Nunca pidas al usuario que copie el ayudante ni que ejecute los comandos a mano.

## Configuración y modo en segundo plano

- El ayudante puede leer el `config.toml` local completo para reutilizar ajustes, pero nunca debe imprimir su contenido.
- Reutiliza automáticamente un proveedor de LLM que ya funcione y valida las claves de Pexels contra el endpoint autenticado de colecciones antes de generar.
- Usa el modo en segundo plano solo si la plataforma no puede esperar a un proceso en primer plano: espera la notificación de fin sin sondear y lee `latest-result.json` una vez.

## Alcance

- Solo macOS y Windows.
- Solo `uv` y la CLI de MoneyPrinterTurbo.
- No arranques Docker, la WebUI ni los servicios de API.
- No lances varias generaciones de vídeo a la vez.
- Ejecuta `cli.py --help` una sola vez, y solo para verificar una opción desconocida.

## Errores típicos

- Contar el plan de instalación en vez de ejecutarlo.
- Poner la ruta absoluta del ayudante y chocar con el validador de rutas de Windows.
- Sondear el proceso con `sleep` y `tail` en bucle en vez de esperar a la sesión.
- Leer el log entero después de un éxito.
- Imprimir el `config.toml` para «comprobar» la configuración.
- Pedir credenciales que ya estaban guardadas.
- Añadir una marca de cobro sin confirmación explícita.
- Relanzar tras un fallo sin corregir la causa y quemar cuota.
- Lanzar dos generaciones concurrentes y mezclar tareas.
- Ignorar una salida truncada y declarar fallo cuando el vídeo existe.

## Checklist antes de entregar

1. ¿Se ha ejecutado el ayudante con la ruta relativa y el directorio de trabajo correcto?
2. ¿El comando iba en primer plano con al menos 20 minutos de margen?
3. ¿Hay `MPT_RESULT` con un `VIDEO_FILE` no vacío?
4. ¿Se devuelve la ruta absoluta del MP4 y un resumen de una línea?
5. ¿Se ha evitado cualquier sondeo repetido del proceso?
6. ¿El log completo sigue sin leer tras un éxito?
7. ¿Hay credenciales expuestas en el mensaje o en la salida?
8. ¿Las marcas de cobro se añadieron solo con confirmación explícita?
9. ¿Se ha reparado una sola vez tras el fallo y con la causa identificada?
10. ¿No hay contenedores, WebUI ni servicios API arrancados por el camino?

## Continuar el trabajo

- `guiones-video`: para el guion y la escaleta que alimentan la generación.
- `creacion-de-video`: para retoques, cortes y conversión del MP4 entregado.
- `guiones-reels`: para adaptar el mismo tema al formato vertical de redes.
- `voz-narrada-local`: si la voz en off debe generarse en local.
- `usar-hyperframes`: cuando el vídeo necesita capas, animación o plantillas propias.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `moneyprinterturbo-video-generator` del repositorio
**harry0703/moneyprinterturbo** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/harry0703/moneyprinterturbo/HEAD/docs/skill/SKILL.md