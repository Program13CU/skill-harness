/**
 * Acceso a archivos `.aia` (ZIP) y a los formatos que contienen.
 *
 * Formatos verificados contra ficheros reales exportados por AI2Offline 7.x:
 *
 *   youngandroidproject/project.properties
 *   src/<paquete java>/<Proyecto>/<Pantalla>.scm   ->  "#|\n$JSON\n{...}\n|#"
 *   src/<paquete java>/<Proyecto>/<Pantalla>.bky   ->  Blockly XML
 *   assets/...                                      ->  media del proyecto
 *   assets/external_comps/<id>/...                  ->  extensiones importadas
 *
 * Los `.yail` NO viajan en el `.aia` exportado: se generan durante la compilación.
 */
import JSZip from 'jszip';

export const PROJECT_PROPERTIES_PATH = 'youngandroidproject/project.properties';
export const SCM_PREFIX = '#|\n$JSON\n';
export const SCM_SUFFIX = '\n|#';

export class AiaFormatError extends Error {
  constructor(message: string, public readonly detail?: string) {
    super(message);
    this.name = 'AiaFormatError';
  }
}

export interface ScreenEntry {
  screen: string;
  directory: string;
  scmPath: string;
  bkyPath: string | null;
  yailPath: string | null;
}

export interface LoadedAia {
  zip: JSZip;
  entries: string[];
}

/** Abre un `.aia` validando antes que sea un ZIP. */
export async function loadAia(buffer: Buffer): Promise<LoadedAia> {
  let zip: JSZip;
  try {
    zip = await JSZip.loadAsync(buffer);
  } catch (error) {
    throw new AiaFormatError(
      'El fichero no es un ZIP válido (¿está corrupto o a medio descargar?).',
      error instanceof Error ? error.message : String(error),
    );
  }
  const entries = Object.keys(zip.files).filter((name) => !zip.files[name]?.dir);
  return { zip, entries };
}

export async function readEntryText(aia: LoadedAia, path: string): Promise<string | null> {
  const file = aia.zip.file(path);
  if (!file) return null;
  return file.async('string');
}

export async function readEntryBuffer(aia: LoadedAia, path: string): Promise<Buffer | null> {
  const file = aia.zip.file(path);
  if (!file) return null;
  return file.async('nodebuffer');
}

/** Localiza las pantallas del proyecto por la ruta de los `.scm`. */
export function findScreens(entries: string[]): ScreenEntry[] {
  const scms = entries.filter((name) => /^src\/.+\/[^/]+\.scm$/i.test(name));
  return scms
    .map((scmPath) => {
      const directory = scmPath.slice(0, scmPath.lastIndexOf('/'));
      const screen = scmPath.slice(scmPath.lastIndexOf('/') + 1, -'.scm'.length);
      const bky = `${directory}/${screen}.bky`;
      const yail = `${directory}/${screen}.yail`;
      return {
        screen,
        directory,
        scmPath,
        bkyPath: entries.includes(bky) ? bky : null,
        yailPath: entries.includes(yail) ? yail : null,
      };
    })
    .sort((a, b) => a.screen.localeCompare(b.screen));
}

/**
 * Extrae el JSON de un `.scm`.
 *
 * Acepta tanto el formato moderno (`#|\n$JSON\n{...}\n|#`) como ficheros
 * antiguos que llevan un bloque `$Properties` antes del `$JSON`.
 */
export function scmToJson(source: string): Record<string, unknown> {
  const marker = source.indexOf('$JSON');
  if (marker < 0) {
    throw new AiaFormatError(
      'El .scm no contiene la sección $JSON.',
      'Puede que la pantalla esté guardada con un formato muy antiguo. Ábrela una vez en el diseñador de AI2Offline y vuelve a exportar el .aia.',
    );
  }
  const bodyStart = source.indexOf('\n', marker);
  if (bodyStart < 0) throw new AiaFormatError('El .scm termina justo después de $JSON.');
  let body = source.slice(bodyStart + 1);
  const end = body.lastIndexOf('|#');
  if (end >= 0) body = body.slice(0, end);
  body = body.trim();
  try {
    return JSON.parse(body) as Record<string, unknown>;
  } catch (error) {
    throw new AiaFormatError(
      'El JSON del .scm no es válido.',
      error instanceof Error ? error.message : String(error),
    );
  }
}

/** Serializa el JSON de vuelta al formato exacto que espera App Inventor. */
export function jsonToScm(data: unknown): string {
  return `${SCM_PREFIX}${JSON.stringify(data)}${SCM_SUFFIX}`;
}

/** Propiedades Java (`clave=valor`), conservando el orden y los comentarios. */
export interface ProjectProperties {
  values: Record<string, string>;
  order: string[];
  lines: string[];
}

export function parseProjectProperties(source: string): ProjectProperties {
  const values: Record<string, string> = {};
  const order: string[] = [];
  const lines = source.split(/\r?\n/);
  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('!')) continue;
    const eq = trimmed.indexOf('=');
    if (eq < 0) continue;
    const key = trimmed.slice(0, eq).trim();
    if (key === '') continue;
    if (!(key in values)) order.push(key);
    values[key] = trimmed.slice(eq + 1).trim();
  }
  return { values, order, lines };
}

export function serializeProjectProperties(props: ProjectProperties): string {
  const originalLine = new Map<string, number>();
  props.lines.forEach((line, index) => {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith('#') || trimmed.startsWith('!')) return;
    const eq = trimmed.indexOf('=');
    if (eq < 0) return;
    const key = trimmed.slice(0, eq).trim();
    if (!originalLine.has(key)) originalLine.set(key, index);
  });

  const rendered = new Set<string>();
  const output: string[] = [];
  for (const line of props.lines) {
    const trimmed = line.trim();
    const eq = trimmed.indexOf('=');
    const key = trimmed && !trimmed.startsWith('#') && !trimmed.startsWith('!') && eq >= 0
      ? trimmed.slice(0, eq).trim()
      : null;
    if (key && key in props.values) {
      output.push(`${key}=${props.values[key]}`);
      rendered.add(key);
    } else if (key) {
      // La clave existía en el original pero se ha eliminado del mapa.
      continue;
    } else {
      output.push(line);
    }
  }
  for (const key of props.order) {
    if (rendered.has(key)) continue;
    if (!(key in props.values)) continue;
    output.push(`${key}=${props.values[key]}`);
  }
  return `${output.join('\n').replace(/\n+$/, '')}\n`;
}

/** Un componente tal y como vive en el árbol `$Components` del `.scm`. */
export interface ScmComponent {
  name: string;
  type: string;
  version: string | null;
  path: string[];
  parent: string | null;
  children: number;
  /** Referencia mutable al objeto dentro del JSON, para poder editarlo in situ. */
  node: Record<string, unknown>;
}

export interface FormProperties {
  screenName: string;
  componentCount: number;
  components: ScmComponent[];
}

export function getFormProperties(scmJson: Record<string, unknown>): Record<string, unknown> {
  const props = scmJson.Properties;
  if (!props || typeof props !== 'object') {
    throw new AiaFormatError(
      'El .scm no tiene un objeto "Properties".',
      'El fichero no parece un diseño de pantalla de App Inventor.',
    );
  }
  return props as Record<string, unknown>;
}

/** Recorre `$Components` en profundidad y devuelve una lista plana y ordenada. */
export function walkComponents(props: Record<string, unknown>): FormProperties {
  const components: ScmComponent[] = [];
  const rootName = String(props.$Name ?? 'Screen1');

  const visit = (node: Record<string, unknown>, path: string[], parent: string | null): void => {
    const children = Array.isArray(node.$Components) ? (node.$Components as Record<string, unknown>[]) : [];
    for (const child of children) {
      if (!child || typeof child !== 'object') continue;
      const name = String(child.$Name ?? '');
      const childPath = [...path, name];
      const grandchildren = Array.isArray(child.$Components) ? child.$Components.length : 0;
      components.push({
        name,
        type: String(child.$Type ?? ''),
        version: child.$Version === undefined ? null : String(child.$Version),
        path: childPath,
        parent: path.length === 0 ? rootName : (path[path.length - 1] ?? null),
        children: grandchildren,
        node: child,
      });
      visit(child, childPath, name);
    }
  };

  visit(props, [], null);
  return { screenName: rootName, componentCount: components.length, components };
}

/** Busca un componente por nombre (case-insensitive, como el diseñador de App Inventor). */
export function findComponent(props: Record<string, unknown>, name: string): ScmComponent | null {
  const wanted = name.toLowerCase();
  return walkComponents(props).components.find((component) => component.name.toLowerCase() === wanted) ?? null;
}

/** Devuelve el array `$Components` de un contenedor, creándolo si no existe. */
export function ensureChildren(node: Record<string, unknown>): Record<string, unknown>[] {
  const current = node.$Components;
  if (Array.isArray(current)) return current as Record<string, unknown>[];
  const created: Record<string, unknown>[] = [];
  node.$Components = created;
  return created;
}

/** Nombres de pantalla declarados en el `.aia`, sin abrir los `.scm`. */
export function listScreenNames(entries: string[]): string[] {
  return findScreens(entries).map((entry) => entry.screen);
}

/** Comprueba si un nombre de componente es válido para App Inventor. */
export function isValidComponentName(name: string): boolean {
  return /^[A-Za-z][A-Za-z0-9_]{0,62}$/.test(name);
}

export interface ExtensionInfo {
  id: string;
  components: { type: string; version: string | null; nonVisible: boolean | null; methods: number; events: number; properties: number }[];
  files: string[];
}

/** Lee las extensiones importadas en `assets/external_comps/<id>/`. */
export async function readExtensions(aia: LoadedAia): Promise<ExtensionInfo[]> {
  const byId = new Map<string, string[]>();
  for (const entry of aia.entries) {
    const match = /^assets\/external_comps\/([^/]+)\/(.+)$/.exec(entry);
    if (!match) continue;
    const id = match[1];
    const rest = match[2];
    if (id === undefined || rest === undefined) continue;
    const list = byId.get(id) ?? [];
    list.push(rest);
    byId.set(id, list);
  }

  const result: ExtensionInfo[] = [];
  for (const [id, files] of [...byId.entries()].sort((a, b) => a[0].localeCompare(b[0]))) {
    const components: ExtensionInfo['components'] = [];
    const raw = await readEntryText(aia, `assets/external_comps/${id}/components.json`);
    if (raw) {
      try {
        const parsed = JSON.parse(raw) as unknown;
        const list = Array.isArray(parsed) ? parsed : [parsed];
        for (const item of list) {
          if (!item || typeof item !== 'object') continue;
          const record = item as Record<string, unknown>;
          const asArray = (value: unknown): unknown[] => (Array.isArray(value) ? value : []);
          components.push({
            type: String(record.type ?? id),
            version: record.version === undefined ? null : String(record.version),
            nonVisible: typeof record.nonVisible === 'string' ? record.nonVisible === 'true' : Boolean(record.nonVisible),
            methods: asArray(record.methods).length,
            events: asArray(record.events).length,
            properties: asArray(record.properties).length + asArray(record.designerProperties).length,
          });
        }
      } catch {
        // components.json ilegible: se informa de la extensión sin metadatos.
      }
    }
    result.push({ id, components, files: files.sort() });
  }
  return result;
}

export interface ValidationIssue {
  severity: 'error' | 'warning' | 'info';
  code: string;
  message: string;
  hint?: string;
}

/** Validación estructural del `.aia`, pensada para que un agente pueda autocorregirse. */
export async function validateAia(aia: LoadedAia): Promise<ValidationIssue[]> {
  const issues: ValidationIssue[] = [];
  const has = (path: string): boolean => aia.entries.includes(path);

  if (!has(PROJECT_PROPERTIES_PATH)) {
    issues.push({
      severity: 'error',
      code: 'MISSING_PROJECT_PROPERTIES',
      message: `Falta ${PROJECT_PROPERTIES_PATH}.`,
      hint: 'Un .aia importable siempre incluye youngandroidproject/project.properties.',
    });
  } else {
    const raw = await readEntryText(aia, PROJECT_PROPERTIES_PATH);
    const props = parseProjectProperties(raw ?? '');
    for (const key of ['main', 'name', 'source', 'assets', 'build', 'versioncode', 'versionname']) {
      if (!(key in props.values)) {
        issues.push({
          severity: key === 'main' || key === 'name' ? 'error' : 'warning',
          code: 'PROPERTIES_MISSING_KEY',
          message: `project.properties no define "${key}".`,
        });
      }
    }
    const main = props.values.main;
    if (main && !main.endsWith('.Screen1')) {
      issues.push({
        severity: 'warning',
        code: 'MAIN_NOT_SCREEN1',
        message: `"main" no apunta a una pantalla Screen1: ${main}`,
        hint: 'En App Inventor el punto de entrada es <paquete>.<Proyecto>.Screen1.',
      });
    }
  }

  const screens = findScreens(aia.entries);
  if (screens.length === 0) {
    issues.push({
      severity: 'error',
      code: 'NO_SCREENS',
      message: 'No hay ninguna pantalla (.scm) bajo src/.',
      hint: 'La ruta esperada es src/<paquete>/<Proyecto>/<Pantalla>.scm.',
    });
  }

  if (!screens.some((screen) => screen.screen.toLowerCase() === 'screen1')) {
    issues.push({
      severity: 'warning',
      code: 'NO_SCREEN1',
      message: 'No existe una pantalla llamada Screen1.',
    });
  }

  for (const screen of screens) {
    const scmRaw = await readEntryText(aia, screen.scmPath);
    if (scmRaw === null) continue;
    if (!scmRaw.startsWith('#|')) {
      issues.push({
        severity: 'warning',
        code: 'SCM_NO_HEADER',
        message: `${screen.scmPath} no empieza por "#|".`,
      });
    }
    try {
      const json = scmToJson(scmRaw);
      const props = getFormProperties(json);
      if (!props.$Name) {
        issues.push({
          severity: 'error',
          code: 'SCM_NO_NAME',
          message: `${screen.scmPath}: Properties no tiene $Name.`,
        });
      }
      if (!('YaVersion' in json)) {
        issues.push({
          severity: 'warning',
          code: 'SCM_NO_YAVERSION',
          message: `${screen.scmPath}: falta YaVersion (versión del formato).`,
        });
      }
      const seen = new Set<string>();
      for (const component of walkComponents(props).components) {
        if (!component.name) {
          issues.push({ severity: 'error', code: 'COMPONENT_NO_NAME', message: `${screen.scmPath}: hay un componente sin $Name.` });
        } else if (seen.has(component.name.toLowerCase())) {
          issues.push({
            severity: 'error',
            code: 'COMPONENT_DUPLICATE_NAME',
            message: `${screen.scmPath}: el nombre de componente "${component.name}" está repetido.`,
          });
        } else {
          seen.add(component.name.toLowerCase());
        }
        if (!component.type) {
          issues.push({
            severity: 'error',
            code: 'COMPONENT_NO_TYPE',
            message: `${screen.scmPath}: el componente "${component.name}" no tiene $Type.`,
          });
        }
        if (component.version === null) {
          issues.push({
            severity: 'warning',
            code: 'COMPONENT_NO_VERSION',
            message: `${screen.scmPath}: "${component.name}" no tiene $Version.`,
            hint: 'App Inventor lo actualizará al abrir el proyecto, pero conviene declararlo.',
          });
        }
      }
    } catch (error) {
      issues.push({
        severity: 'error',
        code: 'SCM_INVALID',
        message: error instanceof Error ? error.message : String(error),
        hint: error instanceof AiaFormatError ? error.detail : undefined,
      });
    }

    if (screen.bkyPath) {
      const bkyRaw = await readEntryText(aia, screen.bkyPath);
      if (bkyRaw !== null) {
        if (!/<xml[\s>]/.test(bkyRaw)) {
          issues.push({
            severity: 'error',
            code: 'BKY_NO_XML_ROOT',
            message: `${screen.bkyPath} no tiene elemento raíz <xml>.`,
          });
        }
        if (!/<\/xml>\s*$/.test(bkyRaw.trim())) {
          issues.push({
            severity: 'warning',
            code: 'BKY_UNCLOSED',
            message: `${screen.bkyPath} no termina con </xml>.`,
          });
        }
      }
    } else {
      issues.push({
        severity: 'info',
        code: 'BKY_ABSENT',
        message: `La pantalla ${screen.screen} no tiene .bky (sin bloques). App Inventor lo creará al abrirla.`,
      });
    }

    if (!screen.yailPath) {
      issues.push({
        severity: 'info',
        code: 'YAIL_ABSENT',
        message: `La pantalla ${screen.screen} no incluye .yail.`,
        hint: 'Es lo normal: el .yail se genera durante la compilación a partir del .bky. No es un defecto del .aia.',
      });
    }
  }

  return issues;
}