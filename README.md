# Skill Harness

Biblioteca de **skills en español** para DeepSeek Harness. Un repositorio, un catálogo y un plugin que los instala y los pone a disposición del agente.

- **Catálogo**: `catalog.json` — declara categorías y skills (metadatos y lista de archivos).
- **Contenido**: `skills/<id>/` — el `SKILL.md` que lee el agente y los scripts que puede ejecutar.
- **Consumo**: el plugin **Panel Central** (`dsh-panel-central`) lee este catálogo, muestra las skills por categoría y las instala en `<DSH_HOME>/skills/`.
- **Catálogo de MCP**: `mcp-catalog.json` — la lista de servidores MCP que instala la pestaña **MCP** del mismo plugin. Vive aquí porque este repositorio es público y el del plugin es privado (`raw.githubusercontent` no sirve archivos privados, así que una URL hacia allí daría siempre 404).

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

Además del catálogo financiero, el repositorio incluye **108 skills propias** que cubren oficios técnicos completos. Están escritas en español, pensadas para el entorno de este equipo (Windows, con Node y Python locales en `C:\laragon\bin`) y **ninguna depende de Docker**.

| Categoría | Skills | Contenido |
|---|---|---|
| `programacion` | 18 | C, C++, Python, PHP, Java, .NET, Go, Rust, C#, TypeScript, SQL, migración entre lenguajes y estándares por lenguaje |
| `web` | 11 | React, Next.js, Vue, Svelte, Tailwind, CSS, HTML, Django REST, accesibilidad y desarrollo web moderno |
| `ia` | 10 | Machine learning, deep learning, LLM, LangChain, Transformers, PyTorch, TensorFlow, NLP, visión por computador y AutoML |
| `seguridad` | 21 | APK, Frida, Ghidra, IDA, radare2, malware, forense, threat hunting, Active Directory, seguridad de APIs, auditoría de código, antivirus y auditoría web |
| `diseno` | 12 | GUI de escritorio, UI/UX, sistemas de diseño, Figma, responsivo, iconos, Lottie, After Effects y vídeo |
| `datos` | 9 | MySQL, PostgreSQL, Redis, MongoDB, modelado, APIs y automatización |
| `infraestructura` | 4 | VPS con Ubuntu, ESP32, Kubernetes y Terraform |
| `negocios` | 4 | Economía y gestión, construir un ERP, pasarelas de pago, compras en tiendas online |
| `video` | 5 | Guiones de vídeo horizontal y vertical, uso y diagnóstico de HyperFrames, **webtoon o manga en PDF a vídeo narrado** y **voz narrada local** |
| `creatividad` | 3 | **Historias creativas** (de un contexto simple a una historia completa), **escritura por beats** (anclaje y construcción incremental) y **creación de cómic y manga** |
| `desarrollo-movil` | 2 | App Inventor offline y B4A |
| `web3-cripto` | 2 | Criptomonedas, web3 y tokens |
| `marketing` | 7 | Redes sociales, automatización, APIs no oficiales, SEO técnico, gestión SEO, redacción técnica |

### Origen del contenido

| Origen | Licencia | Cómo llegó |
|---|---|---|
| Finanzas (Joel Lewis, `JoelLewis/finance_skills`) | MIT | Traducidas del catálogo original |
| Oficios propios (`Program13CU`) | MIT | Redactadas para este repositorio |
| `Mindrally/skills` (50 skills) | Apache-2.0 | Traducidas y condensadas con `tools/market-harvest.mjs` |
| `zhaoxuya520/reverse-skill` (10 skills) | MIT | Traducidas y condensadas con `tools/market-harvest.mjs` |
| `mattpocock/skills` (1 skill: `escritura-por-beats`) | MIT | Traducida y condensada |
| `JimLiu/baoyu-skills` (1 skill: `comic-manga-creacion`) | MIT | Traducida y condensada |

`voz-narrada-local` es original de este repositorio; la idea parte de la entrada **Sherpa ONNX Local Text-to-Speech** del top de habilidades de mcpmarket.com y del motor libre `k2-fsa/sherpa-onnx` (Apache-2.0).

Cada skill traducida conserva la autoría y la licencia originales en el `frontmatter` y cierra con una sección **Origen y licencia** que apunta a la URL cruda del archivo del que salió.

### Refrescar el catálogo desde mcpmarket.com

`tools/market-harvest.mjs` explota que el leaderboard y las páginas de categoría del mercado llegan **renderizados en el servidor** (el buscador no: es JavaScript, y la API interna responde 403). Escribe en `work/market/`:

```
node tools/market-harvest.mjs cards     # tarjetas de 15 categorías + leaderboard
node tools/market-harvest.mjs enrich    # ficha de cada skill: repo, commit y ruta de origen
node tools/market-harvest.mjs fetch     # descarga el SKILL.md de las que tengan repo público
```

Es reanudable y respeta el ritmo del sitio (`MARKET_PACE_MS`, por defecto 1500 ms; ante un 403 espera y reintenta). Añadir una remesa nueva es: `fetch` → traducir → `work/make-fragments.mjs` → `tools/merge-catalog.mjs`.

Cada skill sigue el mismo contrato que las financieras: `skills/<id>/SKILL.md` con frontmatter (`name`, `description`, `category`, `tags`) y su entrada en `catalog.json`.

## Licencia

MIT — ver [LICENSE](LICENSE). Las skills conservan la licencia y la autoría de su autor original, indicadas en el catálogo.