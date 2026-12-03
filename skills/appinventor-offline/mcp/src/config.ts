/**
 * Configuración y guardas de seguridad del servidor MCP.
 *
 * Toda la configuración entra por variables de entorno para que el servidor sea
 * cómodo de registrar en `claude_desktop_config.json`, `.cursor/mcp.json` o
 * `.vscode/mcp.json` sin tocar código.
 */
import { existsSync, realpathSync, statSync } from 'node:fs';
import { isAbsolute, relative, resolve, sep } from 'node:path';

/** Error de herramienta: se devuelve al agente como `isError: true`, nunca como excepción de protocolo. */
export class ToolError extends Error {
  public readonly hint?: string;

  constructor(message: string, hint?: string) {
    super(message);
    this.name = 'ToolError';
    this.hint = hint;
  }
}

export interface Config {
  /** Raíz permitida para leer y escribir proyectos. Todo lo demás se rechaza. */
  projectsDir: string;
  /** Directorio de instalación de AI2Offline (opcional; solo para diagnóstico y rutas por defecto). */
  installDir: string | null;
  /** Interruptor maestro de escritura. Sin él, las herramientas de escritura se niegan a ejecutarse. */
  allowWrite: boolean;
  /** Permite operar sobre rutas fuera de `projectsDir`. Desactivado a propósito. */
  allowOutside: boolean;
  /** URL del servidor App Inventor de AI2Offline (por defecto el puerto 8888). */
  serverUrl: string;
  /** URL de aiStarter (por defecto 127.0.0.1:8004). */
  starterUrl: string;
  /** Tamaño máximo de un fichero de texto que se devuelve al agente. */
  maxTextBytes: number;
  /** Paquete Java de App Inventor que se usa al crear proyectos nuevos. */
  defaultAiPackage: string;
}

function readBool(name: string, fallback = false): boolean {
  const raw = process.env[name];
  if (raw === undefined || raw === '') return fallback;
  return /^(1|true|yes|on|si|sí)$/i.test(raw.trim());
}

function readInt(name: string, fallback: number): number {
  const raw = process.env[name];
  if (!raw) return fallback;
  const parsed = Number.parseInt(raw, 10);
  return Number.isFinite(parsed) && parsed > 0 ? parsed : fallback;
}

function readString(name: string, fallback: string): string {
  const raw = process.env[name];
  return raw && raw.trim() !== '' ? raw.trim() : fallback;
}

/** `C:\AI2Offline7.8` o `C:/AI2Offline7.8` -> ruta absoluta normalizada. */
function toAbsolute(candidate: string): string {
  return resolve(candidate.replace(/^~(?=$|[\\/])/, process.env.USERPROFILE ?? process.env.HOME ?? '.'));
}

export function loadConfig(): Config {
  const rawProjects = process.env.AI2_PROJECTS_DIR;
  if (!rawProjects) {
    throw new ToolError(
      'Falta la variable de entorno AI2_PROJECTS_DIR.',
      'Ejemplo: "AI2_PROJECTS_DIR": "C:\\\\Users\\\\<tu-usuario>\\\\AppInventor\\\\projects". ' +
        'Debe ser la carpeta donde guardas los .aia exportados desde AI2Offline, no la carpeta de instalación.',
    );
  }

  const projectsDir = toAbsolute(rawProjects);
  if (!existsSync(projectsDir)) {
    throw new ToolError(
      `AI2_PROJECTS_DIR no existe: ${projectsDir}`,
      'Crea la carpeta o corrige la variable de entorno.',
    );
  }
  if (!statSync(projectsDir).isDirectory()) {
    throw new ToolError(`AI2_PROJECTS_DIR no es una carpeta: ${projectsDir}`);
  }

  const rawInstall = process.env.AI2_INSTALL_DIR;

  return {
    projectsDir: realpathSync(projectsDir),
    installDir: rawInstall && existsSync(toAbsolute(rawInstall)) ? realpathSync(toAbsolute(rawInstall)) : null,
    allowWrite: readBool('AI2_ALLOW_WRITE', false),
    allowOutside: readBool('AI2_ALLOW_OUTSIDE', false),
    serverUrl: readString('AI2_SERVER_URL', 'http://127.0.0.1:8888'),
    starterUrl: readString('AI2_STARTER_URL', 'http://127.0.0.1:8004'),
    maxTextBytes: readInt('AI2_MAX_TEXT_BYTES', 262_144),
    defaultAiPackage: readString('AI2_DEFAULT_PACKAGE', 'com.ai2offline.test'),
  };
}

/**
 * Resuelve una ruta y comprueba que cae dentro de la raíz permitida.
 *
 * Se resuelve con `realpath` cuando el fichero existe (para neutralizar enlaces
 * simbólicos y `..`) y con `resolve` cuando aún no existe (ficheros nuevos).
 * La comparación final es por prefijo con separador, no por `startsWith` de
 * cadenas, para que `C:\proj-evil` no pase como hijo de `C:\proj`.
 */
export function resolveInside(config: Config, candidate: string, options: { mustExist?: boolean } = {}): string {
  const absolute = isAbsolute(candidate) ? candidate : resolve(config.projectsDir, candidate);
  const normalized = existsSync(absolute) ? realpathSync(absolute) : resolve(absolute);

  if (!config.allowOutside) {
    const rel = relative(config.projectsDir, normalized);
    const escapes = rel.startsWith('..') || (rel !== '' && !rel.startsWith(`..${sep}`) && isAbsolute(rel));
    if (escapes || normalized === config.projectsDir) {
      throw new ToolError(
        `Ruta fuera del directorio de proyectos permitido: ${normalized}`,
        `Solo se permite operar dentro de AI2_PROJECTS_DIR (${config.projectsDir}). ` +
          'Establece AI2_ALLOW_OUTSIDE=1 si de verdad necesitas salir de esa carpeta.',
      );
    }
  }

  if (options.mustExist && !existsSync(normalized)) {
    throw new ToolError(`No existe: ${normalized}`);
  }

  return normalized;
}

export function requireWrite(config: Config, action: string): void {
  if (!config.allowWrite) {
    throw new ToolError(
      `Escritura bloqueada: ${action} modifica ficheros y el servidor está en modo de solo lectura.`,
      'Reinicia el cliente MCP con la variable de entorno AI2_ALLOW_WRITE=1 en la configuración de este servidor. ' +
        'Recuerda que las herramientas de escritura nunca tocan el .aia original: escriben un fichero nuevo.',
    );
  }
}