/**
 * Definición del servidor MCP `appinventor-offline`.
 *
 * Principios de diseño:
 *  - Solo lectura por defecto; la escritura exige `AI2_ALLOW_WRITE=1`.
 *  - Nunca se sobrescribe el `.aia` de entrada: las herramientas de escritura
 *    generan un fichero nuevo (parámetro `output`).
 *  - Todas las rutas se validan contra `AI2_PROJECTS_DIR`.
 *  - Los errores se devuelven como `isError: true` con texto accionable, no como
 *    excepción de protocolo.
 */
import { McpServer, ResourceTemplate } from '@modelcontextprotocol/server';
import { existsSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import { basename, dirname, extname, join, relative } from 'node:path';
import JSZip from 'jszip';
import * as z from 'zod/v4';
import { PROJECT_PROPERTIES_PATH, AiaFormatError, findComponent, findScreens, getFormProperties, isValidComponentName, jsonToScm, loadAia, parseProjectProperties, readEntryText, readExtensions, scmToJson, serializeProjectProperties, validateAia, walkComponents, } from './aia.js';
import { clearBlocks, emptyBky, insertBlocks, summarizeBlocks } from './bky.js';
import { ToolError, requireWrite, resolveInside } from './config.js';
const VERSION = '0.1.0';
const text = (value) => ({ type: 'text', text: value });
const ok = (value) => ({ content: [text(value)] });
const fail = (error) => {
    if (error instanceof ToolError) {
        return {
            content: [text(`**${error.message}**${error.hint ? `\n\n_${error.hint}_` : ''}`)],
            isError: true,
        };
    }
    if (error instanceof AiaFormatError) {
        return {
            content: [text(`**${error.message}**${error.detail ? `\n\nDetalle: ${error.detail}` : ''}`)],
            isError: true,
        };
    }
    return {
        content: [text(`**Error inesperado:** ${error instanceof Error ? error.message : String(error)}`)],
        isError: true,
    };
};
/** Escapa un valor para meterlo en una celda Markdown. */
const cell = (value) => String(value ?? '').replace(/\|/g, '\\|');
function formatBytes(bytes) {
    if (bytes < 1024)
        return `${bytes} B`;
    if (bytes < 1024 * 1024)
        return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}
export function createServer(config) {
    const server = new McpServer({
        name: 'appinventor-offline',
        version: VERSION,
    });
    const projectPath = (project) => {
        const candidate = extname(project).toLowerCase() === '.aia' ? project : `${project}.aia`;
        return resolveInside(config, candidate, { mustExist: true });
    };
    const openProject = async (project) => {
        const path = projectPath(project);
        const stat = statSync(path);
        if (!stat.isFile())
            throw new ToolError(`No es un fichero: ${path}`);
        if (stat.size > 512 * 1024 * 1024) {
            throw new ToolError(`El .aia es demasiado grande (${formatBytes(stat.size)}); el límite es 512 MB.`);
        }
        return { path, aia: await loadAia(readFileSync(path)) };
    };
    /** Ruta de salida de una escritura: nunca igual a la de entrada. */
    const outputPath = (inputPath, output) => {
        if (!output) {
            const dir = dirname(inputPath);
            const name = basename(inputPath, extname(inputPath));
            return resolveInside(config, join(dir, `${name}.edit.aia`));
        }
        const candidate = extname(output).toLowerCase() === '.aia' ? output : `${output}.aia`;
        const resolved = resolveInside(config, candidate);
        if (resolved === inputPath) {
            throw new ToolError('La ruta de salida coincide con el .aia de entrada.', 'Usa otro nombre para no destruir el original; App Inventor no valida el fichero al abrirlo y un error se descubriría tarde.');
        }
        return resolved;
    };
    const saveAia = async (aia, path) => {
        const buffer = await aia.zip.generateAsync({
            type: 'nodebuffer',
            compression: 'DEFLATE',
            compressionOptions: { level: 6 },
        });
        writeFileSync(path, buffer);
        return buffer.length;
    };
    const loadScreen = async (aia, screen) => {
        const screens = findScreens(aia.entries);
        const wanted = screen.toLowerCase();
        const found = screens.find((entry) => entry.screen.toLowerCase() === wanted) ?? screens.find((entry) => entry.screen.toLowerCase() === `screen1`) ?? null;
        if (!found) {
            throw new ToolError(`La pantalla "${screen}" no existe en el proyecto.`, `Pantallas disponibles: ${screens.map((entry) => entry.screen).join(', ') || '(ninguna)'}.`);
        }
        return found;
    };
    // ---------------------------------------------------------------------------
    // Lectura
    // ---------------------------------------------------------------------------
    server.registerTool('ai2_list_projects', {
        title: 'Listar proyectos .aia',
        description: 'Lista los ficheros .aia de una carpeta dentro del directorio de proyectos configurado. Úsala primero para saber con qué proyectos puede trabajar el agente. Devuelve nombre, tamaño y fecha de modificación.',
        inputSchema: z.object({
            directory: z
                .string()
                .optional()
                .describe('Subcarpeta relativa a AI2_PROJECTS_DIR. Por defecto, la raíz del directorio de proyectos.'),
            recursive: z.boolean().default(false).describe('Si es true, busca .aia también en subcarpetas.'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ directory, recursive }) => {
        try {
            const base = directory ? resolveInside(config, directory, { mustExist: true }) : config.projectsDir;
            if (!statSync(base).isDirectory())
                throw new ToolError(`No es una carpeta: ${base}`);
            const found = [];
            const scan = (dir, depth) => {
                for (const entry of readdirSync(dir, { withFileTypes: true })) {
                    const full = join(dir, entry.name);
                    if (entry.isDirectory()) {
                        if (recursive && depth < 6)
                            scan(full, depth + 1);
                        continue;
                    }
                    if (!entry.name.toLowerCase().endsWith('.aia'))
                        continue;
                    const stat = statSync(full);
                    found.push({ path: full, size: stat.size, mtime: stat.mtime });
                }
            };
            scan(base, 0);
            if (found.length === 0) {
                return ok(`No hay ningún .aia en ${relative(config.projectsDir, base) || '.'}.\n\n` +
                    'Exporta un proyecto desde AI2Offline (Proyectos → Exportar .aia) a esta carpeta, o crea uno con `ai2_create_project`.');
            }
            found.sort((a, b) => b.mtime.getTime() - a.mtime.getTime());
            const rows = found.map((item) => {
                const rel = relative(config.projectsDir, item.path) || item.path;
                return `| ${cell(rel)} | ${formatBytes(item.size)} | ${item.mtime.toISOString().slice(0, 16).replace('T', ' ')} |`;
            });
            return ok(`**${found.length} proyecto(s) en ${relative(config.projectsDir, base) || '.'}**\n\n` +
                '| Fichero | Tamaño | Modificado |\n|---|---|---|\n' +
                rows.join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_project_info', {
        title: 'Inspeccionar un proyecto .aia',
        description: 'Resume un .aia: nombre, paquete Java, paquete Android (pkgName), punto de entrada, versión, número de pantallas, componentes por pantalla, extensiones y recursos. Es la primera llamada antes de leer o editar nada.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR (con o sin extensión .aia).'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project }) => {
        try {
            const { path, aia } = await openProject(project);
            const rawProperties = (await readEntryText(aia, PROJECT_PROPERTIES_PATH)) ?? '';
            const properties = parseProjectProperties(rawProperties);
            const screens = findScreens(aia.entries);
            const extensions = await readExtensions(aia);
            const assets = aia.entries.filter((entry) => entry.startsWith('assets/') && !entry.startsWith('assets/external_comps/'));
            const perScreen = [];
            let totalComponents = 0;
            for (const screen of screens) {
                const raw = await readEntryText(aia, screen.scmPath);
                if (!raw) {
                    perScreen.push(`| ${cell(screen.screen)} | (no se pudo leer) | - | - |`);
                    continue;
                }
                try {
                    const form = walkComponents(getFormProperties(scmToJson(raw)));
                    totalComponents += form.componentCount;
                    const bkyRaw = screen.bkyPath ? await readEntryText(aia, screen.bkyPath) : null;
                    const blockCount = bkyRaw ? String(summarizeBlocks(bkyRaw).total) : '0';
                    perScreen.push(`| ${cell(screen.screen)} | ${form.componentCount} | ${blockCount} | ${screen.bkyPath ? 'sí' : 'no'} |`);
                }
                catch {
                    perScreen.push(`| ${cell(screen.screen)} | (ilegible) | - | sí |`);
                }
            }
            const pick = (key) => properties.values[key] ?? '_(no definido)_';
            const lines = [
                `# ${pick('name')}`,
                '',
                `**Fichero:** \`${relative(config.projectsDir, path)}\``,
                '',
                '| Clave | Valor |',
                '|---|---|',
                `| Paquete Java (main) | \`${cell(pick('main'))}\` |`,
                `| Paquete Android (pkgName) | \`${cell(pick('pkgName'))}\` |`,
                `| Nombre visible (aname) | ${cell(pick('aname'))} |`,
                `| Versión | ${cell(pick('versionname'))} (code ${cell(pick('versioncode'))}) |`,
                `| Tema | \`${cell(pick('theme'))}\` |`,
                `| sizing | \`${cell(pick('sizing'))}\` |`,
                `| Editar manifest | ${cell(pick('editManifest'))} |`,
                `| Tráfico en claro | ${cell(pick('cleartextTrafficPermitted'))} |`,
                '',
                `**Pantallas (${screens.length}) · componentes totales: ${totalComponents} · extensiones: ${extensions.length} · recursos: ${assets.length}**`,
                '',
                '| Pantalla | Componentes | Bloques | .bky |',
                '|---|---|---|---|',
                ...perScreen,
            ];
            if (Object.keys(properties.values).length === 0) {
                lines.push('', '> Aviso: no se pudo leer `youngandroidproject/project.properties`. El .aia podría estar incompleto.');
            }
            return ok(lines.join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_read_screen', {
        title: 'Leer una pantalla (.scm + .bky)',
        description: 'Devuelve el diseño de una pantalla: árbol de componentes con tipo, versión y padre; propiedades de la Screen; y un resumen de los bloques del .bky (tipos, eventos, variables globales). Úsala antes de editar para conocer los nombres reales de los componentes.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR.'),
            screen: z.string().default('Screen1').describe('Nombre de la pantalla, p. ej. "Screen1".'),
            includeRawJson: z.boolean().default(false).describe('Si es true, añade el JSON completo del .scm (puede ser largo).'),
            includeComponentProperties: z
                .boolean()
                .default(true)
                .describe('Si es true, lista las propiedades de cada componente (HomeUrl, Text, Width…).'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project, screen, includeRawJson, includeComponentProperties }) => {
        try {
            const { aia } = await openProject(project);
            const target = await loadScreen(aia, screen);
            const scmRaw = await readEntryText(aia, target.scmPath);
            if (scmRaw === null)
                throw new ToolError(`No se pudo leer ${target.scmPath}`);
            const scmJson = scmToJson(scmRaw);
            const formProperties = getFormProperties(scmJson);
            const form = walkComponents(formProperties);
            const lines = [`# Pantalla ${target.screen}`, ''];
            const screenProps = Object.entries(formProperties)
                .filter(([key]) => key !== '$Components')
                .map(([key, value]) => `| \`${cell(key)}\` | \`${cell(value)}\` |`);
            lines.push('## Propiedades de la pantalla', '', '| Propiedad | Valor |', '|---|---|', ...screenProps, '');
            lines.push(`## Componentes (${form.componentCount})`, '');
            if (form.componentCount === 0) {
                lines.push('_La pantalla no tiene componentes todavía._');
            }
            else {
                lines.push('| Nombre | Tipo | Versión | Padre | Hijos |', '|---|---|---|---|---|');
                for (const component of form.components) {
                    lines.push(`| \`${cell(component.name)}\` | ${cell(component.type)} | ${cell(component.version)} | ${cell(component.parent)} | ${component.children} |`);
                }
            }
            lines.push('');
            if (includeComponentProperties && form.componentCount > 0) {
                lines.push('## Propiedades de los componentes', '');
                for (const component of form.components) {
                    const props = Object.entries(component.node)
                        .filter(([key]) => !key.startsWith('$') && key !== 'Uuid')
                        .map(([key, value]) => `\`${key}\` = \`${cell(value)}\``);
                    lines.push(`- **\`${component.name}\`** (${component.type})${props.length > 0 ? `: ${props.join(', ')}` : ': _(sin propiedades explícitas)_'}`);
                }
                lines.push('');
            }
            if (target.bkyPath) {
                const bkyRaw = await readEntryText(aia, target.bkyPath);
                if (bkyRaw) {
                    const summary = summarizeBlocks(bkyRaw);
                    lines.push(`## Bloques (${summary.total} en ${summary.topLevel} raíz/raíces)`, '');
                    if (summary.events.length > 0) {
                        lines.push('**Manejadores de eventos:**', '');
                        for (const event of summary.events) {
                            lines.push(`- \`${event.component}.${event.event}\`${event.instance ? ` (instancia \`${event.instance}\`)` : ''}`);
                        }
                        lines.push('');
                    }
                    if (summary.globalVariables.length > 0) {
                        lines.push(`**Variables globales:** ${summary.globalVariables.map((name) => `\`${name}\``).join(', ')}`, '');
                    }
                    lines.push('**Tipos de bloque más usados:**', '');
                    for (const entry of summary.byType.slice(0, 20)) {
                        lines.push(`- \`${entry.type}\`: ${entry.count}`);
                    }
                    lines.push('');
                }
            }
            else {
                lines.push('## Bloques', '', '_La pantalla no tiene fichero .bky: no hay bloques._', '');
            }
            if (includeRawJson) {
                lines.push('## JSON del .scm', '', '```json', JSON.stringify(scmJson, null, 2), '```');
            }
            return ok(lines.join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_list_extensions', {
        title: 'Listar extensiones del proyecto',
        description: 'Lista las extensiones importadas en el .aia (assets/external_comps) con su identificador, versión, si son visibles y cuántos métodos, eventos y propiedades exponen. Sirve para conocer la API real de una extensión sin conexión a internet.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR.'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project }) => {
        try {
            const { aia } = await openProject(project);
            const extensions = await readExtensions(aia);
            if (extensions.length === 0) {
                return ok('El proyecto no tiene extensiones importadas (`assets/external_comps/` está vacío o no existe).');
            }
            const rows = [];
            for (const extension of extensions) {
                if (extension.components.length === 0) {
                    rows.push(`| \`${cell(extension.id)}\` | _(sin components.json)_ | - | - | - | - |`);
                    continue;
                }
                for (const component of extension.components) {
                    rows.push(`| \`${cell(extension.id)}\` | \`${cell(component.type)}\` | ${cell(component.version)} | ${component.nonVisible ? 'invisible' : 'visible'} | ${component.methods} | ${component.events}/${component.properties} |`);
                }
            }
            return ok(`**${extensions.length} extensión(es) importada(s)**\n\n` +
                '| Id | Tipo | Versión | Tipo de componente | Métodos | Eventos/Propiedades |\n|---|---|---|---|---|---|\n' +
                rows.join('\n') +
                '\n\n> El `.aix` original no viaja en el `.aia`: lo que se guarda es la extensión ya descomprimida en `assets/external_comps/<id>/`. ' +
                'Para ver la firma exacta de un método, lee `assets/external_comps/<id>/components.json` con `ai2_read_asset`.');
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_list_assets', {
        title: 'Listar recursos del proyecto',
        description: 'Lista los ficheros de `assets/` (imágenes, HTML, CSS, JS, sonidos) con su tamaño. Incluye las extensiones si `includeExtensions` es true. Útil para comprobar que el HTML de un WebViewer viaja dentro del APK.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR.'),
            prefix: z.string().optional().describe('Filtra por prefijo de ruta, p. ej. "assets/js".'),
            includeExtensions: z.boolean().default(false).describe('Incluye los ficheros de assets/external_comps/.'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project, prefix, includeExtensions }) => {
        try {
            const { aia } = await openProject(project);
            const filter = prefix?.replace(/^\/+/, '');
            const entries = aia.entries
                .filter((entry) => entry.startsWith('assets/'))
                .filter((entry) => includeExtensions || !entry.startsWith('assets/external_comps/'))
                .filter((entry) => (filter ? entry.startsWith(filter) : true))
                .sort();
            if (entries.length === 0)
                return ok('No hay recursos que coincidan con el filtro.');
            const rows = entries.map((entry) => {
                const file = aia.zip.file(entry);
                const size = file?._data?.uncompressedSize;
                return `| \`${cell(entry)}\` | ${typeof size === 'number' ? formatBytes(size) : '?'} |`;
            });
            return ok(`**${entries.length} recurso(s)**\n\n| Ruta | Tamaño |\n|---|---|\n${rows.join('\n')}`);
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_read_asset', {
        title: 'Leer un recurso de texto',
        description: 'Devuelve el contenido de un recurso de texto del proyecto (HTML, CSS, JS, JSON, TXT). Rechaza binarios y trunca a `maxBytes`. Con esto se puede editar la interfaz web de un WebViewer sin salir del agente, o leer el components.json de una extensión.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR.'),
            path: z.string().describe('Ruta interna del recurso, p. ej. "assets/index.html".'),
            maxBytes: z.number().int().positive().max(2_000_000).optional().describe('Límite de bytes a devolver.'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project, path, maxBytes }) => {
        try {
            const { aia } = await openProject(project);
            const normalized = path.replace(/^\/+/, '');
            const entry = aia.zip.file(normalized);
            if (!entry) {
                const similar = aia.entries.filter((name) => name.includes(basename(normalized))).slice(0, 10);
                throw new ToolError(`El recurso "${normalized}" no existe en el .aia.`, similar.length > 0 ? `Rutas parecidas: ${similar.map((name) => `\`${name}\``).join(', ')}.` : undefined);
            }
            if (/\.(png|jpe?g|gif|webp|ttf|otf|woff2?|mp3|wav|ogg|jar|aar|aix|so|apk|zip)$/i.test(normalized)) {
                throw new ToolError(`"${normalized}" parece un binario; esta herramienta solo devuelve texto.`, 'Para binarios, extrae el .aia y trabaja con el fichero en disco.');
            }
            const data = await entry.async('nodebuffer');
            const limit = Math.min(maxBytes ?? config.maxTextBytes, config.maxTextBytes);
            const truncated = data.length > limit;
            const body = data.subarray(0, limit).toString('utf8');
            return ok(`**${normalized}** (${formatBytes(data.length)}${truncated ? `, mostrando ${formatBytes(limit)}` : ''})\n\n` +
                '```\n' +
                body +
                '\n```' +
                (truncated ? '\n\n> Contenido truncado: aumenta `maxBytes` o lee el fichero extraído.' : ''));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_validate_aia', {
        title: 'Validar la estructura de un .aia',
        description: 'Comprueba que el .aia es un ZIP válido, que tiene project.properties con las claves necesarias, que hay pantallas, que los .scm son JSON parseable, que no hay componentes duplicados sin nombre y que los .bky están bien formados. Devuelve una lista de problemas con severidad. Ejecútala siempre después de escribir.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia relativa a AI2_PROJECTS_DIR.'),
        }),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project }) => {
        try {
            const { path, aia } = await openProject(project);
            const issues = await validateAia(aia);
            const errors = issues.filter((issue) => issue.severity === 'error');
            const warnings = issues.filter((issue) => issue.severity === 'warning');
            const infos = issues.filter((issue) => issue.severity === 'info');
            const render = (severity, list) => list.length === 0
                ? []
                : [
                    `### ${severity} (${list.length})`,
                    '',
                    ...list.map((issue) => `- **${issue.code}** — ${issue.message}${issue.hint ? `\n  - _${issue.hint}_` : ''}`),
                    '',
                ];
            const header = errors.length === 0
                ? `✅ \`${relative(config.projectsDir, path)}\` es un .aia estructuralmente válido.`
                : `❌ \`${relative(config.projectsDir, path)}\` tiene ${errors.length} error(es) que impedirán importarlo.`;
            return {
                content: [
                    text([
                        header,
                        '',
                        `ZIP válido · ${aia.entries.length} entradas · ${(errors.length + warnings.length) > 0 ? `${warnings.length} aviso(s)` : 'sin avisos'}`,
                        '',
                        ...render('Errores', errors),
                        ...render('Avisos', warnings),
                        ...render('Información', infos),
                    ].join('\n')),
                ],
                ...(errors.length > 0 ? { isError: true } : {}),
            };
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_server_status', {
        title: 'Estado del AI2Offline local',
        description: 'Comprueba si el servidor de App Inventor de AI2Offline responde en http://127.0.0.1:8888 y si aiStarter responde en http://127.0.0.1:8004/ping/. También indica si existe el almacén de proyectos del servidor (war/WEB-INF/appengine-generated). Solo hace peticiones a localhost; no genera tráfico a internet.',
        inputSchema: z.object({}),
        annotations: { readOnlyHint: true, idempotentHint: true, openWorldHint: false },
    }, async () => {
        const probe = async (url) => {
            try {
                const response = await fetch(url, { signal: AbortSignal.timeout(2500) });
                const body = await response.text();
                const short = body.length > 300 ? `${body.slice(0, 300)}…` : body;
                return `HTTP ${response.status} · ${short.replace(/\s+/g, ' ').trim()}`;
            }
            catch (error) {
                return `sin respuesta (${error instanceof Error ? error.message : String(error)})`;
            }
        };
        const serverUrl = `${config.serverUrl.replace(/\/$/, '')}/`;
        const starterUrl = `${config.starterUrl.replace(/\/$/, '')}/ping/`;
        const [serverResult, starterResult] = await Promise.all([probe(serverUrl), probe(starterUrl)]);
        const generatedPath = config.installDir ? join(config.installDir, 'war', 'WEB-INF', 'appengine-generated') : null;
        const datastore = generatedPath ? join(generatedPath, 'local_db.bin') : null;
        const lines = [
            '# Estado de AI2Offline',
            '',
            '| Comprobación | Resultado |',
            '|---|---|',
            `| Servidor App Inventor (\`${serverUrl}\`) | ${cell(serverResult)} |`,
            `| aiStarter (\`${starterUrl}\`) | ${cell(starterResult)} |`,
            `| AI2_INSTALL_DIR | ${config.installDir ? `\`${config.installDir}\`` : '_(no configurado)_'} |`,
            `| Almacén de proyectos del servidor | ${datastore && existsSync(datastore)
                ? `\`${relative(config.installDir ?? '', datastore)}\` (${formatBytes(statSync(datastore).size)})`
                : '_(no encontrado)_'} |`,
            '',
            '> Los proyectos que se editan en el navegador **no** se guardan como carpetas ni como .aia sueltos: ' +
                'viven dentro del almacén del servidor App Engine que trae AI2Offline. ' +
                'Para que un agente los manipule hay que exportarlos como `.aia`.',
        ];
        return ok(lines.join('\n'));
    });
    // ---------------------------------------------------------------------------
    // Escritura
    // ---------------------------------------------------------------------------
    server.registerTool('ai2_create_project', {
        title: 'Crear un proyecto .aia desde cero',
        description: 'Genera un .aia mínimo pero válido (project.properties + Screen1.scm + Screen1.bky) listo para importar en AI2Offline. Requiere AI2_ALLOW_WRITE=1. No sobrescribe: falla si el destino existe.',
        inputSchema: z.object({
            projectName: z.string().regex(/^[A-Za-z][A-Za-z0-9_]{0,62}$/).describe('Nombre del proyecto (sin .aia).'),
            androidPackage: z
                .string()
                .regex(/^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$/)
                .optional()
                .describe('Paquete Android de la app (pkgName). Por defecto "<paquete ai2>.<proyecto en minúsculas>".'),
            aiPackage: z
                .string()
                .regex(/^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$/)
                .optional()
                .describe('Paquete Java de App Inventor. Por defecto AI2_DEFAULT_PACKAGE (com.ai2offline.test).'),
            appName: z.string().optional().describe('Nombre visible de la app. Por defecto, el nombre del proyecto.'),
            directory: z.string().optional().describe('Subcarpeta destino relativa a AI2_PROJECTS_DIR.'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false },
    }, async ({ projectName, androidPackage, aiPackage, appName, directory }) => {
        try {
            requireWrite(config, 'ai2_create_project');
            const packageRoot = aiPackage ?? config.defaultAiPackage;
            const androidPkg = androidPackage ?? `com.ai2offline.test.${projectName.toLowerCase()}`;
            const displayName = appName ?? projectName;
            const baseDir = directory ? resolveInside(config, directory, { mustExist: true }) : config.projectsDir;
            const target = resolveInside(config, join(baseDir, `${projectName}.aia`));
            if (existsSync(target)) {
                throw new ToolError(`Ya existe ${relative(config.projectsDir, target)}.`, 'Elige otro nombre de proyecto o borra el fichero existente.');
            }
            const srcDir = `src/${packageRoot.replace(/\./g, '/')}/${projectName}`;
            const scm = {
                authURL: ['127.0.0.1'],
                YaVersion: '231',
                Source: 'Form',
                Properties: {
                    $Name: 'Screen1',
                    $Type: 'Form',
                    $Version: '31',
                    ActionBar: 'True',
                    AlignHorizontal: '3',
                    AlignVertical: '2',
                    AppName: displayName,
                    AppPackage: androidPkg,
                    Title: 'Screen1',
                    Uuid: '0',
                    $Components: [],
                },
            };
            const properties = [
                '#',
                `#${new Date().toUTCString()}`,
                'actionbar=True',
                `aname=${displayName}`,
                'assets=../assets',
                'build=../build',
                'cleartextTrafficPermitted=True',
                'color.accent=&HFFFF4081',
                'color.primary=&HFF3F51B5',
                'color.primary.dark=&HFF303F9F',
                'defaultfilescope=App',
                'editManifest=False',
                `main=${packageRoot}.${projectName}.Screen1`,
                `name=${projectName}`,
                `pkgName=${androidPkg}`,
                'showlistsasjson=True',
                'sizing=Responsive',
                'source=../src',
                'theme=AppTheme.Light.DarkActionBar',
                'useslocation=False',
                'versioncode=1',
                'versionname=1.0',
                '',
            ].join('\n');
            const zip = new JSZip();
            zip.file(PROJECT_PROPERTIES_PATH, properties);
            zip.file(`${srcDir}/Screen1.scm`, jsonToScm(scm));
            zip.file(`${srcDir}/Screen1.bky`, emptyBky());
            const buffer = await zip.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
            writeFileSync(target, buffer);
            return ok([
                `✅ Creado \`${relative(config.projectsDir, target)}\` (${formatBytes(buffer.length)}).`,
                '',
                '| Dato | Valor |',
                '|---|---|',
                `| Paquete Java (\`main\`) | \`${packageRoot}.${projectName}.Screen1\` |`,
                `| Paquete Android (\`pkgName\`) | \`${androidPkg}\` |`,
                `| Pantalla | \`${srcDir}/Screen1.scm\` |`,
                '',
                '**Siguiente paso:** impórtalo en AI2Offline (Proyectos → Importar proyecto .aia), añade componentes en el diseñador ' +
                    'y vuelve a exportarlo para que el agente siga trabajando sobre la versión que genera App Inventor.',
            ].join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_add_component', {
        title: 'Añadir un componente al diseño',
        description: 'Añade un componente al árbol $Components de una pantalla y escribe un .aia nuevo. Permite indicar el contenedor padre y las propiedades iniciales. Requiere AI2_ALLOW_WRITE=1. Los valores booleanos se escriben como "True"/"False" y los colores como "&HAARRGGBB", igual que App Inventor.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            screen: z.string().default('Screen1').describe('Pantalla destino.'),
            type: z.string().describe('Tipo de componente, p. ej. "Button", "WebViewer", "HorizontalArrangement".'),
            name: z.string().describe('Nombre único del componente, p. ej. "BtnEnviar".'),
            parent: z.string().optional().describe('Nombre del contenedor padre. Por defecto, la propia pantalla.'),
            properties: z
                .record(z.string(), z.union([z.string(), z.number(), z.boolean()]))
                .optional()
                .describe('Propiedades iniciales, p. ej. { "Text": "Enviar", "Width": "-2" }.'),
            version: z.number().int().positive().default(1).describe('$Version del componente. Bajo es seguro: App Inventor lo actualiza al abrir.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false },
    }, async ({ project, screen, type, name, parent, properties, version, output }) => {
        try {
            requireWrite(config, 'ai2_add_component');
            if (!isValidComponentName(name)) {
                throw new ToolError(`"${name}" no es un nombre de componente válido.`, 'Debe empezar por letra y contener solo letras, dígitos o guion bajo (máx. 63).');
            }
            const { path, aia } = await openProject(project);
            const target = await loadScreen(aia, screen);
            const scmRaw = await readEntryText(aia, target.scmPath);
            if (scmRaw === null)
                throw new ToolError(`No se pudo leer ${target.scmPath}`);
            const scmJson = scmToJson(scmRaw);
            const formProperties = getFormProperties(scmJson);
            const existing = walkComponents(formProperties).components;
            if (existing.some((component) => component.name.toLowerCase() === name.toLowerCase())) {
                throw new ToolError(`Ya existe un componente llamado "${name}" en ${target.screen}.`, `Nombres en uso: ${existing.map((component) => component.name).join(', ')}.`);
            }
            let container = null;
            if (parent) {
                const found = findComponent(formProperties, parent);
                if (!found) {
                    throw new ToolError(`No existe el contenedor "${parent}" en ${target.screen}.`, `Componentes disponibles: ${existing.map((component) => component.name).join(', ') || '(ninguno)'}.`);
                }
                container = found.node;
            }
            else {
                container = formProperties;
            }
            const node = {
                $Name: name,
                $Type: type,
                $Version: String(version),
            };
            if (properties) {
                for (const [key, value] of Object.entries(properties)) {
                    if (key.startsWith('$'))
                        continue;
                    if (typeof value === 'boolean')
                        node[key] = value ? 'True' : 'False';
                    else
                        node[key] = String(value);
                }
            }
            // Uuid: App Inventor usa un entero de 32 bits con signo, estable por componente.
            node.Uuid = String(randomInt32());
            const children = Array.isArray(container.$Components)
                ? container.$Components
                : (() => {
                    const created = [];
                    container.$Components = created;
                    return created;
                })();
            children.push(node);
            aia.zip.file(target.scmPath, jsonToScm(scmJson));
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            const issues = await validateAia(aia);
            const errors = issues.filter((issue) => issue.severity === 'error');
            return {
                content: [
                    text([
                        `✅ Componente \`${name}\` (${type}) añadido a ${parent ? `\`${parent}\`` : target.screen}.`,
                        '',
                        `**Salida:** \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`,
                        `**Nuevo total en la pantalla:** ${existing.length + 1} componentes`,
                        '',
                        errors.length === 0
                            ? '✅ Validación: sin errores.'
                            : `❌ La validación detectó ${errors.length} error(es):\n` +
                                errors.map((issue) => `- ${issue.code}: ${issue.message}`).join('\n'),
                        '',
                        '> `$Version` se ha escrito como ' +
                            `${version}. Si el componente estrena propiedades en tu versión de AI2Offline, ` +
                            'App Inventor las rellenará con sus valores por defecto al abrir el proyecto.',
                    ].join('\n')),
                ],
                ...(errors.length > 0 ? { isError: true } : {}),
            };
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_add_blocks', {
        title: 'Insertar bloques en una pantalla',
        description: 'Inserta XML de Blockly (uno o más <block> de nivel superior) en el .bky de una pantalla y escribe un .aia nuevo. El XML debe usar los tipos de bloque de App Inventor (component_event, component_set_get, controls_if, text, math_number…). Requiere AI2_ALLOW_WRITE=1.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            screen: z.string().default('Screen1').describe('Pantalla destino.'),
            blocksXml: z.string().min(10).describe('Uno o más <block> de nivel superior, sin envolverlos en <xml>.'),
            replaceExisting: z.boolean().default(false).describe('Si es true, borra los bloques actuales antes de insertar.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false },
    }, async ({ project, screen, blocksXml, replaceExisting, output }) => {
        try {
            requireWrite(config, 'ai2_add_blocks');
            const { path, aia } = await openProject(project);
            const target = await loadScreen(aia, screen);
            const bkyPath = target.bkyPath ?? `${target.directory}/${target.screen}.bky`;
            const current = (await readEntryText(aia, bkyPath)) ?? emptyBky();
            const base = replaceExisting ? clearBlocks(current) : current;
            const updated = insertBlocks(base, blocksXml);
            const summary = summarizeBlocks(updated);
            aia.zip.file(bkyPath, updated);
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            return ok([
                `✅ Bloques insertados en \`${target.screen}\`.`,
                '',
                `- Fichero: \`${bkyPath}\``,
                `- Bloques totales en la pantalla: **${summary.total}** (${summary.topLevel} de nivel superior)`,
                `- Salida: \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`,
                '',
                '**Manejadores de eventos detectados:**',
                ...(summary.events.length > 0
                    ? summary.events.map((event) => `- \`${event.component}.${event.event}\``)
                    : ['- _(ninguno)_']),
                '',
                '> El `.yail` no se toca: App Inventor lo regenera al compilar. Abre el proyecto en AI2Offline para comprobar ' +
                    'que los bloques se ven bien antes de generar el APK.',
            ].join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_write_screen', {
        title: 'Reescribir el diseño de una pantalla',
        description: 'Sustituye el .scm completo de una pantalla por el JSON indicado (se serializa al formato "#|\\n$JSON\\n…\\n|#") y, opcionalmente, el .bky. Es la herramienta de último recurso cuando las ediciones incrementales no bastan. Requiere AI2_ALLOW_WRITE=1.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            screen: z.string().default('Screen1').describe('Pantalla destino.'),
            scmJson: z.string().optional().describe('JSON completo del .scm como cadena (objeto con "Properties").'),
            bky: z.string().optional().describe('Contenido completo del .bky (XML). Si se omite, no se toca.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: true, idempotentHint: false, openWorldHint: false },
    }, async ({ project, screen, scmJson, bky, output }) => {
        try {
            requireWrite(config, 'ai2_write_screen');
            if (!scmJson && !bky)
                throw new ToolError('No hay nada que escribir: indica `scmJson`, `bky` o ambos.');
            const { path, aia } = await openProject(project);
            const target = await loadScreen(aia, screen);
            if (scmJson) {
                let parsed;
                try {
                    parsed = JSON.parse(scmJson);
                }
                catch (error) {
                    throw new ToolError('`scmJson` no es JSON válido.', error instanceof Error ? error.message : undefined);
                }
                if (!parsed || typeof parsed !== 'object' || !('Properties' in parsed)) {
                    throw new ToolError('`scmJson` debe ser un objeto con la clave "Properties".');
                }
                aia.zip.file(target.scmPath, jsonToScm(parsed));
            }
            if (bky) {
                if (!/<xml[\s>]/.test(bky))
                    throw new ToolError('`bky` debe ser un documento XML con raíz <xml>.');
                const bkyPath = target.bkyPath ?? `${target.directory}/${target.screen}.bky`;
                aia.zip.file(bkyPath, bky);
            }
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            const issues = await validateAia(aia);
            const errors = issues.filter((issue) => issue.severity === 'error');
            return {
                content: [
                    text([
                        `✅ Pantalla \`${target.screen}\` reescrita.`,
                        '',
                        `**Salida:** \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`,
                        `**Cambios:** ${[scmJson ? '.scm' : null, bky ? '.bky' : null].filter(Boolean).join(' + ')}`,
                        '',
                        errors.length === 0
                            ? '✅ Validación: sin errores.'
                            : `❌ ${errors.length} error(es): ` + errors.map((issue) => `${issue.code} (${issue.message})`).join('; '),
                    ].join('\n')),
                ],
                ...(errors.length > 0 ? { isError: true } : {}),
            };
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_update_project_properties', {
        title: 'Actualizar project.properties',
        description: 'Cambia claves de `youngandroidproject/project.properties` (por ejemplo `pkgName`, `aname`, `versioncode`, `versionname`, `theme`, `showlistsasjson`, `editManifest`) y escribe un .aia nuevo. Requiere AI2_ALLOW_WRITE=1.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            properties: z.record(z.string(), z.string()).describe('Claves y valores a establecer.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: true, openWorldHint: false },
    }, async ({ project, properties, output }) => {
        try {
            requireWrite(config, 'ai2_update_project_properties');
            const { path, aia } = await openProject(project);
            const raw = await readEntryText(aia, PROJECT_PROPERTIES_PATH);
            if (raw === null) {
                throw new ToolError('El .aia no contiene youngandroidproject/project.properties.');
            }
            const parsed = parseProjectProperties(raw);
            const changed = [];
            for (const [key, value] of Object.entries(properties)) {
                if (!/^[A-Za-z][A-Za-z0-9._-]*$/.test(key)) {
                    throw new ToolError(`Clave no válida en project.properties: "${key}".`);
                }
                const before = parsed.values[key];
                parsed.values[key] = value;
                if (!parsed.order.includes(key))
                    parsed.order.push(key);
                if (before !== value)
                    changed.push(`\`${key}\`: ${before === undefined ? '_(nuevo)_' : `\`${before}\``} → \`${value}\``);
            }
            aia.zip.file(PROJECT_PROPERTIES_PATH, serializeProjectProperties(parsed));
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            return ok([
                changed.length > 0 ? `✅ ${changed.length} clave(s) actualizada(s):` : 'Sin cambios efectivos.',
                '',
                ...changed.map((line) => `- ${line}`),
                '',
                `**Salida:** \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`,
                '',
                '> Aviso: cambiar `pkgName` cambia el paquete Android de la app. Android la trata como una aplicación distinta ' +
                    'y no podrá actualizar la anterior. Cambiar `main` sin mover los `.scm` de carpeta rompe el proyecto.',
            ].join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_import_asset', {
        title: 'Añadir un recurso al proyecto',
        description: 'Copia un fichero local dentro de `assets/` del .aia y escribe un .aia nuevo. Nota: App Inventor aplana los nombres de los recursos (no admite subcarpetas en el gestor de media), así que usa nombres planos como "index.html", "app.js" o "estilos.css". Requiere AI2_ALLOW_WRITE=1.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            sourcePath: z.string().describe('Fichero de origen (relativo a AI2_PROJECTS_DIR o absoluto dentro de él).'),
            assetName: z.string().optional().describe('Nombre dentro de assets/. Por defecto, el nombre del fichero de origen.'),
            overwrite: z.boolean().default(false).describe('Si es true, reemplaza un recurso con el mismo nombre.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: false, idempotentHint: false, openWorldHint: false },
    }, async ({ project, sourcePath, assetName, overwrite, output }) => {
        try {
            requireWrite(config, 'ai2_import_asset');
            const { path, aia } = await openProject(project);
            const source = resolveInside(config, sourcePath, { mustExist: true });
            if (statSync(source).isDirectory())
                throw new ToolError(`"${sourcePath}" es una carpeta; indica un fichero.`);
            const name = (assetName ?? basename(source)).replace(/^\/+/, '');
            if (name.includes('/') || name.includes('\\')) {
                throw new ToolError(`El nombre de recurso "${name}" contiene separadores de carpeta.`, 'App Inventor guarda los recursos en una sola carpeta: usa nombres planos.');
            }
            const targetEntry = `assets/${name}`;
            const existed = aia.entries.includes(targetEntry);
            if (existed && !overwrite) {
                throw new ToolError(`El recurso "${name}" ya existe en el proyecto.`, 'Pasa `overwrite: true` para reemplazarlo, o usa otro `assetName`.');
            }
            const data = readFileSync(source);
            aia.zip.file(targetEntry, data);
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            return ok([
                `${existed ? '✅ Recurso reemplazado' : '✅ Recurso añadido'}: \`${targetEntry}\` (${formatBytes(data.length)}).`,
                '',
                `**Salida:** \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`,
                '',
                'Para usarlo desde un WebViewer: `HomeUrl` = `http://localhost/' + name + '`. ' +
                    'Las rutas `http://localhost/...` se resuelven contra los assets tanto en el Companion como en el APK compilado.',
            ].join('\n'));
        }
        catch (error) {
            return fail(error);
        }
    });
    server.registerTool('ai2_clear_blocks', {
        title: 'Vaciar los bloques de una pantalla',
        description: 'Elimina todos los bloques de una pantalla dejando el .bky válido y vacío. Útil para regenerar desde cero. Requiere AI2_ALLOW_WRITE=1.',
        inputSchema: z.object({
            project: z.string().describe('Ruta del .aia de entrada.'),
            screen: z.string().default('Screen1').describe('Pantalla destino.'),
            output: z.string().optional().describe('Ruta del .aia de salida. Por defecto "<nombre>.edit.aia".'),
        }),
        annotations: { readOnlyHint: false, destructiveHint: true, idempotentHint: true, openWorldHint: false },
    }, async ({ project, screen, output }) => {
        try {
            requireWrite(config, 'ai2_clear_blocks');
            const { path, aia } = await openProject(project);
            const target = await loadScreen(aia, screen);
            const bkyPath = target.bkyPath ?? `${target.directory}/${target.screen}.bky`;
            const current = await readEntryText(aia, bkyPath);
            const before = current ? summarizeBlocks(current).total : 0;
            aia.zip.file(bkyPath, current ? clearBlocks(current) : emptyBky());
            const out = outputPath(path, output);
            const size = await saveAia(aia, out);
            return ok(`✅ ${before} bloque(s) eliminados de \`${target.screen}\`.\n\n**Salida:** \`${relative(config.projectsDir, out)}\` (${formatBytes(size)})`);
        }
        catch (error) {
            return fail(error);
        }
    });
    // ---------------------------------------------------------------------------
    // Recursos MCP
    // ---------------------------------------------------------------------------
    server.registerResource('proyectos', 'ai2://projects', {
        title: 'Proyectos .aia disponibles',
        description: 'Lista de los .aia del directorio configurado.',
        mimeType: 'text/markdown',
    }, async (uri) => {
        const items = [];
        const scan = (dir, depth) => {
            for (const entry of readdirSync(dir, { withFileTypes: true })) {
                const full = join(dir, entry.name);
                if (entry.isDirectory()) {
                    if (depth < 3)
                        scan(full, depth + 1);
                }
                else if (entry.name.toLowerCase().endsWith('.aia')) {
                    items.push(`- \`${relative(config.projectsDir, full) || entry.name}\``);
                }
            }
        };
        scan(config.projectsDir, 0);
        return {
            contents: [
                {
                    uri: uri.href,
                    mimeType: 'text/markdown',
                    text: `# Proyectos en ${config.projectsDir}\n\n${items.sort().join('\n') || '_ninguno_'}\n`,
                },
            ],
        };
    });
    server.registerResource('proyecto', new ResourceTemplate('ai2://project/{project}', { list: undefined }), {
        title: 'Ficha de un proyecto',
        description: 'Metadatos del .aia: paquete, pantallas, extensiones y recursos.',
        mimeType: 'text/markdown',
    }, async (uri, variables) => {
        const project = String(variables.project ?? '');
        const { path, aia } = await openProject(project);
        const properties = parseProjectProperties((await readEntryText(aia, PROJECT_PROPERTIES_PATH)) ?? '');
        const screens = findScreens(aia.entries);
        const extensions = await readExtensions(aia);
        const body = [
            `# ${properties.values.name ?? project}`,
            '',
            `- Fichero: \`${relative(config.projectsDir, path)}\``,
            `- main: \`${properties.values.main ?? '?'}\``,
            `- pkgName: \`${properties.values.pkgName ?? '?'}\``,
            `- Versión: ${properties.values.versionname ?? '?'} (code ${properties.values.versioncode ?? '?'})`,
            `- Pantallas: ${screens.map((screen) => screen.screen).join(', ') || '(ninguna)'}`,
            `- Extensiones: ${extensions.map((extension) => extension.id).join(', ') || '(ninguna)'}`,
            `- Recursos: ${aia.entries.filter((entry) => entry.startsWith('assets/') && !entry.startsWith('assets/external_comps/')).length}`,
            '',
        ].join('\n');
        return { contents: [{ uri: uri.href, mimeType: 'text/markdown', text: body }] };
    });
    server.registerResource('pantalla', new ResourceTemplate('ai2://project/{project}/screen/{screen}', { list: undefined }), {
        title: 'Diseño y bloques de una pantalla',
        description: 'Contenido de .scm (JSON) y resumen del .bky.',
        mimeType: 'application/json',
    }, async (uri, variables) => {
        const project = String(variables.project ?? '');
        const screen = String(variables.screen ?? 'Screen1');
        const { aia } = await openProject(project);
        const target = await loadScreen(aia, screen);
        const scmRaw = (await readEntryText(aia, target.scmPath)) ?? '{}';
        const bkyRaw = target.bkyPath ? await readEntryText(aia, target.bkyPath) : null;
        const payload = {
            screen: target.screen,
            scm: (() => {
                try {
                    return scmToJson(scmRaw);
                }
                catch {
                    return { error: 'scm ilegible' };
                }
            })(),
            blocks: bkyRaw ? summarizeBlocks(bkyRaw) : null,
        };
        return { contents: [{ uri: uri.href, mimeType: 'application/json', text: JSON.stringify(payload, null, 2) }] };
    });
    server.registerResource('formato-aia', 'ai2://reference/format', {
        title: 'Formato de un .aia de AI2Offline',
        description: 'Estructura interna verificada de un .aia y de sus ficheros .scm/.bky.',
        mimeType: 'text/markdown',
    }, async (uri) => ({
        contents: [
            {
                uri: uri.href,
                mimeType: 'text/markdown',
                text: [
                    '# Formato de un `.aia`',
                    '',
                    '```',
                    'youngandroidproject/project.properties',
                    'src/<paquete java>/<Proyecto>/<Pantalla>.scm',
                    'src/<paquete java>/<Proyecto>/<Pantalla>.bky',
                    'assets/...',
                    'assets/external_comps/<extId>/components.json  (y classes.jar, files/)',
                    '```',
                    '',
                    'El `.aia` exportado **no** contiene `.yail`: se genera durante la compilación a partir del `.bky`.',
                    '',
                    '## `.scm`',
                    '',
                    '```',
                    '#|',
                    '$JSON',
                    '{"authURL":[...],"YaVersion":"231","Source":"Form","Properties":{...}}',
                    '|#',
                    '```',
                    '',
                    '## `.bky`',
                    '',
                    '```xml',
                    '<xml xmlns="https://developers.google.com/blockly/xml">…bloques…<yacodeblocks ya-version="231" language-version="37"></yacodeblocks></xml>',
                    '```',
                    '',
                ].join('\n'),
            },
        ],
    }));
    // ---------------------------------------------------------------------------
    // Prompts
    // ---------------------------------------------------------------------------
    server.registerPrompt('crear-app-webview', {
        title: 'Crear una app con interfaz web (WebViewer + JS)',
        description: 'Guía paso a paso para montar una app de AI2Offline cuya interfaz vive en HTML/CSS/JS dentro de assets.',
        argsSchema: z.object({
            objetivo: z.string().describe('Qué debe hacer la app, en una frase.'),
            pantalla: z.string().optional().describe('Nombre de la pantalla (por defecto Screen1).'),
        }),
    }, ({ objetivo, pantalla }) => ({
        messages: [
            {
                role: 'user',
                content: {
                    type: 'text',
                    text: [
                        `Quiero una app de App Inventor (offline) que: ${objetivo}`,
                        '',
                        `Pantalla: ${pantalla ?? 'Screen1'}.`,
                        '',
                        'Plan:',
                        '1. Crea o inspecciona el proyecto con `ai2_create_project` / `ai2_project_info`.',
                        '2. Añade un `WebViewer` con `ai2_add_component`, con `HomeUrl` = `http://localhost/index.html` y tamaño `-2`×`-2`.',
                        '3. Escribe `index.html`, `estilos.css` y `app.js` y súbelos con `ai2_import_asset` (nombres planos, sin subcarpetas).',
                        '4. En JS, comunica con los bloques con `window.AppInventor.setWebViewString(JSON.stringify(obj))` y lee lo que manda la app con `window.AppInventor.getWebViewString()`.',
                        '5. En los bloques, usa el evento `WebViewer.WebViewStringChange` y decodifica con `Web.JsonTextDecode` (o `JsonObject.Decode`).',
                        '6. Para ir de la app al JS usa el bloque `set WebViewer.WebViewString` y en JS refresca con un `setInterval` corto.',
                        '7. Valida con `ai2_validate_aia` y recuerda que en AI2Offline el permiso de INTERNET hay que marcarlo a mano en las propiedades de la pantalla.',
                        '',
                        'No inventes nombres de bloques ni de propiedades: si dudas, lee `ai2_read_screen` y la referencia del componente.',
                    ].join('\n'),
                },
            },
        ],
    }));
    server.registerPrompt('migrar-a-offline', {
        title: 'Migrar un .aia online a AI2Offline',
        description: 'Revisa un .aia exportado desde ai2.appinventor.mit.edu y detecta lo que romperá en AI2Offline.',
        argsSchema: z.object({
            proyecto: z.string().describe('Ruta del .aia a revisar.'),
        }),
    }, ({ proyecto }) => ({
        messages: [
            {
                role: 'user',
                content: {
                    type: 'text',
                    text: [
                        `Revisa el proyecto \`${proyecto}\` antes de importarlo en AI2Offline.`,
                        '',
                        '1. `ai2_validate_aia` para la estructura.',
                        '2. `ai2_project_info` para ver el paquete y las pantallas.',
                        '3. Comprueba estos puntos, que son los que rompen al pasar de la versión online a AI2Offline:',
                        '   - `AboutScreen` debe estar vacío en todas las pantallas: AI2Offline eliminó esa propiedad.',
                        '   - El paquete Android cambia de `appinventor.ai_<email>.<Proyecto>` a `com.<algo>.<Proyecto>`; si quieres conservarlo, ajústalo con `ai2_update_project_properties`.',
                        '   - `FirebaseDB.FirebaseURL` vacío provoca un NullPointerException al arrancar la app.',
                        '   - El permiso INTERNET ya no viene activado por defecto: hay que marcarlo en las propiedades de la pantalla.',
                        '4. Propón los cambios como llamadas concretas a herramientas y escribe el resultado en un `.aia` nuevo.',
                    ].join('\n'),
                },
            },
        ],
    }));
    return server;
}
/** Entero de 32 bits con signo, como los `Uuid` que genera App Inventor. */
function randomInt32() {
    const buffer = new Int32Array(1);
    buffer[0] = Math.floor(Math.random() * 0x1_0000_0000) - 0x8000_0000;
    return buffer[0] ?? 0;
}
