# Skill Harness

Biblioteca de **skills en español** para DeepSeek Harness. Un repositorio, un catálogo y un plugin que los instala y los pone a disposición del agente.

- **Catálogo**: `catalog.json` — declara categorías y skills (metadatos y lista de archivos).
- **Contenido**: `skills/<id>/` — el `SKILL.md` que lee el agente y los scripts que puede ejecutar.
- **Consumo**: el plugin **Panel Central** (`dsh-panel-central`) lee este catálogo, muestra las skills por categoría y las instala en `<DSH_HOME>/skills/`.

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

Además del catálogo financiero, el repositorio incluye **38 skills propias** (autoría `Program13CU`, MIT) que cubren oficios técnicos completos. Están escritas en español, pensadas para el entorno de este equipo (Windows, con Node y Python locales en `C:\laragon\bin`) y **ninguna depende de Docker**.

| Categoría | Skills | Contenido |
|---|---|---|
| `programacion` | 7 | C, C++, Python, PHP, Java, .NET y migración entre lenguajes |
| `diseno` | 6 | GUI de escritorio, UI/UX web, iconos e imágenes, Lottie, After Effects, vídeo |
| `seguridad` | 7 | APK con apktool, Frida, ingeniería inversa, ciberseguridad, auditoría y comparación de antivirus, auditoría web |
| `datos` | 5 | Bases de datos, integración de APIs, automatización de navegadores, automatización de procesos, entrenamiento de modelos |
| `infraestructura` | 2 | VPS con Ubuntu, ESP32 |
| `negocios` | 4 | Economía y gestión, construir un ERP, pasarelas de pago, compras en tiendas online |
| `web3-cripto` | 2 | Criptomonedas, web3 y tokens |
| `marketing` | 5 | Redes sociales, automatización de publicación, APIs no oficiales, auditoría SEO, gestión SEO |

Cada skill sigue el mismo contrato que las financieras: `skills/<id>/SKILL.md` con frontmatter (`name`, `description`, `category`, `tags`) y su entrada en `catalog.json`.

## Licencia

MIT — ver [LICENSE](LICENSE). Las skills conservan la licencia y la autoría de su autor original, indicadas en el catálogo.