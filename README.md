# Skill Harness

Biblioteca de **skills en español** para DeepSeek Harness. Un repositorio, un catálogo y un plugin que los instala y los pone a disposición del agente.

- **Catálogo**: `catalog.json` — declara categorías y skills (metadatos y lista de archivos).
- **Contenido**: `skills/<id>/` — el `SKILL.md` que lee el agente y los scripts que puede ejecutar.
- **Consumo**: el plugin **Panel Central** (`dsh-panel-central`) lee este catálogo, muestra las skills por categoría y las instala en `<DSH_HOME>/skills/`.
- **Catálogo de MCP**: `mcp-catalog.json` — la lista de servidores MCP que instala la pestaña **MCP** del mismo plugin. Vive aquí porque este repositorio es público y el del plugin es privado (`raw.githubusercontent` no sirve archivos privados, así que una URL hacia allí daría siempre 404).
- **MCP propio**: `mcp/voice-forge/` — servidor de voz y clonación de voz que acompaña a la skill `voz-clonada`.

No hay dependencias entre plugins: este repositorio es la única fuente y el plugin no necesita nada más para funcionar (incluye una copia del catálogo para arrancar sin red).

---

## Cómo funciona

```
catalog.json ──► Panel Central ──► <DSH_HOME>/skills/<id>/SKILL.md
      │                                   │
      └── categorías + metadatos          └── el agente lo usa con la herramienta `skill`
```

1. El plugin descarga `catalog.json` (con caché y respaldo en jsDelivr) y lo muestra agrupado por categoría, con búsqueda y filtro de instaladas.
2. Al pulsar **Instalar**, descarga los archivos declarados en `files` desde `skills/<id>/` y los escribe en `<DSH_HOME>/skills/<id>/`, avisando al registro de skills para que la conversación abierta lo vea sin reiniciar.
3. **Desinstalar** mueve la carpeta a `<DSH_HOME>/skills/.trash/<id>-<fecha>/`, recuperable.

## Añadir una skill

1. Crea `skills/<id>/SKILL.md` con el formato de siempre:

   ```markdown
   ---
   name: <id>
   description: "Qué hace y cuándo debe activarse (es lo que lee el agente para elegir la skill)."
   ---

   # Título

   ...
   ```

2. Añade los scripts que necesite en `skills/<id>/scripts/`.
3. Declara la skill en `catalog.json` dentro de `skills[]`:

   ```json
   {
     "id": "mi-skill",
     "name": { "es": "Mi skill" },
     "summary": { "es": "Resumen de una línea." },
     "category": "research-analysis",
     "tags": ["etiqueta", "otra"],
     "version": "1.0.0",
     "author": "Tu nombre",
     "license": "MIT",
     "source": {
       "type": "harness",
       "repo": "Program13CU/skill-harness",
       "path": "skills/mi-skill",
       "ref": "main"
     },
     "files": ["SKILL.md", "scripts/mi_script.py"]
   }
   ```

4. `files` debe listar **todos** los archivos de la skill: son los que se descargan e instalan.

## Añadir una categoría

Usa un `id` nuevo en el campo `category` de la skill. Si además quieres que aparezca con nombre y descripción propios (y aunque todavía no tenga skills), declárala en `categories[]`:

```json
{ "id": "docencia", "title": { "es": "Docencia" }, "description": { "es": "Materiales y evaluación." } }
```

El plugin combina ambas fuentes: las categorías declaradas **más** las que usan las skills. Una categoría nueva aparece sola en el panel después de sincronizar, sin tocar el plugin.

## Reglas del catálogo

- `format` identifica el formato del archivo: `skill-harness/1`.
- Los textos son objetos por idioma (`{ "es": "..." }`) para poder añadir más idiomas sin romper nada.
- `id` de skill y de categoría: `^[a-z0-9][a-z0-9-]{0,63}$`.
- Las rutas de `files` son relativas a `skills/<id>/`; no se admiten rutas absolutas ni `..`.
- El plugin descarga de `resolve.harness`: `raw.githubusercontent.com` → API de GitHub → jsDelivr.

## Estado

| Skill | Categoría | Versión | Licencia |
|---|---|---|---|
| Divisas y tipo de cambio (`currencies-and-fx`) | Análisis e investigación | 1.0.0 | MIT |
| Análisis de estados financieros (`financial-statements`) | Análisis e investigación | 1.0.0 | MIT |
| Cálculo de rentabilidades (`return-calculations`) | Análisis e investigación | 1.0.0 | MIT |
| Valor del dinero en el tiempo (`time-value-of-money`) | Análisis e investigación | 1.0.0 | MIT |

Las cuatro provienen de **Joel Lewis** (`JoelLewis/finance_skills`, MIT) y se distribuyen aquí traducidas al español; el texto original sigue siendo suyo.

## Packs temáticos propios

Además del catálogo financiero, el repositorio incluye **243 skills propias** que cubren oficios técnicos completos. Están escritas en español y son **portables**: ninguna asume rutas, versiones ni un sistema operativo concreto, y ninguna depende de Docker.

| Categoría | Skills | Contenido |
|---|---|---|
| `programacion` | 21 | C, C++, Python, PHP, Java, .NET, Go, Rust, C#, TypeScript, SQL, migración entre lenguajes, estándares por lenguaje, Git y pruebas |
| `web` | 15 | React, Next.js, Vue, Svelte, Tailwind, CSS, HTML, Django REST, accesibilidad, desarrollo web moderno, **extensiones de navegador** (Firefox `.xpi` y Chromium) y diagramas web |
| `ia` | 15 | Machine learning, deep learning, LLM, LangChain, Transformers, PyTorch, TensorFlow, NLP, visión por computador, AutoML, agentes y **voz clonada** (con el MCP `voice-forge`) |
| `seguridad` | 31 | APK, Frida, Ghidra, IDA, radare2, malware, forense, threat hunting, Active Directory, APIs, auditoría de código, antivirus, auditoría web, contenedores, nube, Bluetooth y redes eléctricas |
| `negocios-sectoriales` | 24 | Un experto por sector: restaurantes, hostelería, eventos, comercio minorista, comercio electrónico, automoción, inmobiliario, servicios profesionales, salud, educación, tecnología, belleza, transporte, construcción, manufactura, agro, flotas, talleres y operaciones |
| `energia` | 15 | Electricidad profesional, fotovoltaica, baterías y BMS, sistemas aislados, auditoría energética, compras de energía, análisis de red eléctrica, DER y almacenamiento |
| `diseno` | 22 | GUI de escritorio, UI/UX, sistemas de diseño, Figma, responsivo, iconos, Lottie, After Effects, tipografía, color accesible y dirección de arte |
| `datos` | 15 | MySQL, PostgreSQL, Redis, MongoDB, modelado, APIs, automatización, paneles, seguimiento de costes y migraciones |
| `negocios` | 14 | Economía y gestión, ERP, pasarelas de pago, compras online, **estudios de factibilidad**, modelo financiero de arranque, precios SaaS, contratos e inversión |
| `infraestructura` | 12 | VPS con Ubuntu, ESP32, Kubernetes, Terraform, descubrimiento del entorno, VPN casera, clústeres y automatización |
| `video` | 11 | Guiones, HyperFrames, webtoon o manga a vídeo narrado, voz narrada, edición, animación técnica y generación de medios |
| `creatividad` | 11 | **Historias creativas**, escritura por beats, cómic y manga, narrativa, lluvia de ideas, guiones de producto y poesía con restricciones |
| `desarrollo-movil` | 10 | App Inventor, B4A, iOS nativo, Android nativo, Firebase y pruebas de móvil |
| `web3-cripto` | 12 | Criptomonedas, web3, tokens, Hardhat, viem, Nethereum, gas y RPC |
| `marketing` | 14 | Redes sociales, automatización, APIs no oficiales, SEO técnico, redacción, marca, email y segmentación |
| `idiomas` | 1 | **Traducción profesional** entre japonés, chino, ruso, inglés, alemán y francés: brief con idioma de destino y variante, ficha de trampas por idioma, traducción de cómic y manga, subtítulos y doblaje, glosario y control de calidad |

### Cómo se encadenan

`estudios-factibilidad-inversiones` es la puerta de entrada cuando hay que decidir si un proyecto se hace: aporta el método financiero (CAPEX, OPEX, capital de trabajo, flujo de caja, VAN, TIR, payback, DSCR, sensibilidad y escenarios) y **carga la skill del sector** que corresponda —`negocio-restaurantes`, `negocio-hosteleria`, `negocio-construccion`, `negocio-agropecuario`…— y la técnica (`energia-solar-fotovoltaica`, `electricidad-instalaciones`, `baterias-y-bms`, `sistemas-fuera-de-red`) para sacar de ahí las cifras reales de inversión, costes y ratios en lugar de inventarlas. La tabla de orquestación completa, con 26 destinos, está dentro de la propia skill.

### Idioma de salida: siempre se fija antes de producir

El material de partida (manga, manhwa, webtoon, cómic, una novela o un guion ajeno) casi nunca está en el idioma del público. Por eso **`webtoon-a-video-narrado`, `comic-manga-creacion`, `voz-narrada-local` y `historias-creativas` exigen cerrar el idioma y la variante de salida antes de empezar**, y cuando el original está en otro idioma mandan la traducción a **`traduccion-profesional`** (japonés, chino, ruso, inglés, alemán y francés), que trabaja con glosario cerrado y respeta la trama: nombres y términos fijados una vez, honoríficos y juegos de palabras adaptados buscando el mismo efecto, y referencias culturales explicadas o adaptadas sin romper la escena. Nada de traducción automática sin revisión, y si el idioma coincide con el del material se dice y no se traduce nada.

### Origen del contenido

| Origen | Licencia | Cómo llegó |
|---|---|---|
| Finanzas (Joel Lewis, `JoelLewis/finance_skills`) | MIT | Traducidas del catálogo original |
| Oficios propios (`Program13CU`) | MIT | Redactadas para este repositorio |
| `Mindrally/skills` (50 skills) | Apache-2.0 | Traducidas y condensadas con `tools/market-harvest.mjs` |
| `zhaoxuya520/reverse-skill` (10 skills) | MIT | Traducidas y condensadas con `tools/market-harvest.mjs` |
| `mattpocock/skills` (1 skill: `escritura-por-beats`) | MIT | Traducida y condensada |
| `JimLiu/baoyu-skills` (1 skill: `comic-manga-creacion`) | MIT | Traducida y condensada |
| **mcpmarket.com** (109 skills del catálogo público, de 46 repositorios) | la de cada origen (MIT, Apache-2.0, CC-BY-SA-4.0…) | Relevadas, filtradas por licencia y traducidas con `work/SPEC-traduccion.md` |

Del mercado entraron **109 skills** repartidas por las 15 ramas. El proceso fue: índice del sitio construido con el propio gestor de mercado del plugin (441.452 elementos), 756 fichas leídas para obtener popularidad, 206 candidatas deduplicadas contra lo que ya existía, **filtro de licencia** (se descartaron 23 de repositorios sin licencia o no permisiva, entre ellos `anthropics/skills`) y traducción con atribución por skill. Se descartaron además 4 entradas cuya fuente era una ficha de catálogo —descripción, enlaces e instrucciones de instalación— y no material real: no se rellenó nada con invención.

Cada skill traducida conserva la autoría y la licencia originales en el catálogo y cierra con una sección **Origen y licencia** que apunta a la URL cruda del archivo del que salió.

`voz-narrada-local` es original de este repositorio; la idea parte de la entrada **Sherpa ONNX Local Text-to-Speech** del top de habilidades de mcpmarket.com y del motor libre `k2-fsa/sherpa-onnx` (Apache-2.0).

Cada skill traducida conserva la autoría y la licencia originales en el `frontmatter` y cierra con una sección **Origen y licencia** que apunta a la URL cruda del archivo del que salió.

### Portabilidad: las skills no asumen tu equipo

Ninguna skill indica rutas concretas de una máquina (ni `C:\...` de un usuario, ni versiones fijas de un intérprete). En su lugar **describen cómo encontrar la herramienta**, porque cada persona instala las cosas donde quiere, en la versión que quiere, o las usa en modo portable.

El procedimiento vive en la skill [`descubrir-herramientas`](skills/descubrir-herramientas/SKILL.md) y las demás lo referencian desde su sección de entorno:

1. **PATH primero**: `where <herramienta>` (Windows) o `command -v <herramienta>` (Linux/macOS).
2. **Variables de entorno** que apuntan a la instalación (`JAVA_HOME`, `IDF_PATH`, `ANDROID_HOME`...).
3. **Ubicaciones habituales y portables**, con búsqueda acotada (nunca de todo el disco).
4. **Gestores** que pueden revelarlo: `winget`, `scoop`, `apt`, `brew`, `pipx`, `uv`, `npm -g`...
5. **Preguntar al usuario** si no aparece: «No encuentro X. ¿La tienes instalada o en versión portable? Dime la ruta.»
6. **Si no está instalada**, ofrecer las dos vías (gestor del sistema o versión portable) y **no instalar nada sin permiso**.
7. **Anotar lo encontrado** y reutilizarlo durante la sesión.

Las herramientas portables cuentan como instalación válida: una carpeta descomprimida sirve, y solo hay que usarla con su ruta absoluta o añadirla al `PATH` del proceso.

`work/sanitize-paths.mjs` recorre el repositorio y sustituye cualquier ruta de una máquina concreta por un marcador, para que no se cuele en futuras remesas.

### Refrescar el catálogo desde mcpmarket.com

`tools/market-harvest.mjs` explota que el leaderboard y las páginas de categoría del mercado llegan **renderizados en el servidor** (el buscador no: es JavaScript, y la API interna responde 403). Escribe en `work/market/`:

```
node tools/market-harvest.mjs cards     # tarjetas de 15 categorías + leaderboard
node tools/market-harvest.mjs enrich    # ficha de cada skill: repo, commit y ruta de origen
node tools/market-harvest.mjs fetch     # descarga el SKILL.md de las que tengan repo público
```

Es reanudable y respeta el ritmo del sitio (`MARKET_PACE_MS`, por defecto 1500 ms; ante un 403 espera y reintenta). Añadir una remesa nueva es: `fetch` → traducir → `work/make-fragments.mjs` → `tools/merge-catalog.mjs`.

Cada skill sigue el mismo contrato que las financieras: `skills/<id>/SKILL.md` con frontmatter (`name`, `description`, `category`, `tags`) y su entrada en `catalog.json`.

Ojo con el ritmo: si se piden muchas páginas seguidas, el sitio responde **403** durante un rato y también bloquea la navegación normal. Conviene espaciar las peticiones, guardar cada página en cuanto llega y no reintentar en bucle.

### Validar y dar de alta una skill

Dos utilidades para no tocar el catálogo a mano:

```
node tools/validar-skills.mjs                 # informe de todas las skills
node tools/validar-skills.mjs --nuevas        # solo las que están en disco y no en el catálogo
node tools/validar-skills.mjs mi-skill --solo-errores
node tools/actualizar-catalogo.mjs            # previsualiza el alta de las skills nuevas
node tools/actualizar-catalogo.mjs --escribir # la aplica
```

- `validar-skills.mjs` separa **ERROR** (lo que rompe el catálogo o el plugin: falta `SKILL.md`, sin frontmatter, `name` distinto de la carpeta, BOM, sin secciones) de **AVISO** (el contrato de las skills nuevas: claves y orden, categoría declarada, longitud de la descripción, etiquetas, secciones de cierre, puntuación española). Las skills antiguas del catálogo financiero generan avisos y no pasa nada. Sale con código 1 si hay algún error.
- `actualizar-catalogo.mjs` lee el `frontmatter` y el título `H1` de cada skill nueva, construye su entrada con el mismo formato que las existentes y la añade al final de `skills[]` **sin reformatear el resto del archivo**, respetando el final de línea. Las categorías nuevas (`energia`, `negocios-sectoriales`) están declaradas en su propia tabla dentro del script.
- Los dos necesitan `js-yaml`: lo buscan en el proyecto y, si no está, en el `node_modules` del perfil de DSH (se puede fijar con `DSH_PROFILE_NODE_MODULES`).

## El MCP de voz: voice-forge

`mcp/voice-forge/` es un servidor MCP por stdio, escrito con la biblioteca estándar, con ocho herramientas: estado de los motores, clonar una voz desde muestras, hablar, narrar un guion por viñetas con varios personajes, sacar una muestra de prueba, borrar un perfil y comprobar o instalar motores.

Motores: **XTTS v2** (clona en local, sin subir la voz a ningún sitio), **ElevenLabs** (clona en la nube, la máxima naturalidad), **voces de Edge** (gratis y sin clave), **Piper** (offline y rápido) y las voces de Windows.

```bash
python -m pip install "voice-forge[ligero] @ git+https://github.com/Program13CU/skill-harness#subdirectory=mcp/voice-forge"
python -m voice_forge.server --selftest
```

Va con la skill `voz-clonada`, que explica cuándo clonar (y cuándo no), cómo preparar la muestra, qué motor conviene en cada equipo y cómo encadenar el audio con las duraciones y los subtítulos del cómic.

## Licencia

MIT — ver [LICENSE](LICENSE). Las skills conservan la licencia y la autoría de su autor original, indicadas en el catálogo.