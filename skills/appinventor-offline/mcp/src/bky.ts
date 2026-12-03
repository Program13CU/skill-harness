/**
 * Manipulación de ficheros `.bky` (Blockly XML de App Inventor).
 *
 * Formato real de una pantalla sin bloques, verificado contra exportaciones de
 * AI2Offline 7.8:
 *
 *   <xml xmlns="https://developers.google.com/blockly/xml">
 *     <yacodeblocks ya-version="231" language-version="37"></yacodeblocks>
 *   </xml>
 *
 * Todos los bloques de nivel superior son hijos de `<xml>`; `<yacodeblocks>`
 * debe quedar al final.
 */
import { AiaFormatError } from './aia.js';

export function emptyBky(yaVersion = '231', languageVersion = '37'): string {
  return (
    '<xml xmlns="https://developers.google.com/blockly/xml">' +
    `<yacodeblocks ya-version="${escapeAttribute(yaVersion)}" language-version="${escapeAttribute(languageVersion)}"></yacodeblocks>` +
    '</xml>'
  );
}

function escapeAttribute(value: string): string {
  return value.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}

export interface BlockSummary {
  total: number;
  topLevel: number;
  byType: { type: string; count: number }[];
  events: { component: string; event: string; instance: string | null }[];
  /** Nombres de variable global leídos de los bloques `global_declaration`. */
  globalVariables: string[];
}

/** Resumen legible de un `.bky` para que un agente sepa qué hay antes de tocar nada. */
export function summarizeBlocks(xml: string): BlockSummary {
  const byType = new Map<string, number>();
  const events: BlockSummary['events'] = [];
  const globalVariables = new Set<string>();
  let total = 0;
  let topLevel = 0;
  let depth = 0;

  const tokenRe = /<block\b([^>]*?)(\/?)>|<\/block>/g;
  let match: RegExpExecArray | null;
  while ((match = tokenRe.exec(xml)) !== null) {
    const full = match[0];
    if (full.startsWith('</')) {
      depth = Math.max(0, depth - 1);
      continue;
    }
    const attrs = match[1] ?? '';
    const selfClosing = match[2] === '/';
    if (depth === 0) topLevel += 1;
    total += 1;

    const typeMatch = /\btype="([^"]+)"/.exec(attrs);
    const type = typeMatch?.[1] ?? 'unknown';
    byType.set(type, (byType.get(type) ?? 0) + 1);

    if (!selfClosing) depth += 1;
  }

  const mutationRe = /<mutation\b([^>]*)>/g;
  let mutation: RegExpExecArray | null;
  while ((mutation = mutationRe.exec(xml)) !== null) {
    const attrs = mutation[1] ?? '';
    const eventName = /\bevent_name="([^"]*)"/.exec(attrs)?.[1];
    if (!eventName) continue;
    events.push({
      component: /\bcomponent_type="([^"]*)"/.exec(attrs)?.[1] ?? 'unknown',
      event: eventName,
      instance: /\binstance_name="([^"]*)"/.exec(attrs)?.[1] ?? null,
    });
  }

  const globalRe = /<block\b[^>]*\btype="global_declaration"[\s\S]*?<field\b[^>]*\bname="NAME"[^>]*>([^<]*)<\/field>/g;
  let global: RegExpExecArray | null;
  while ((global = globalRe.exec(xml)) !== null) {
    const name = global[1]?.trim();
    if (name) globalVariables.add(name);
  }

  return {
    total,
    topLevel,
    byType: [...byType.entries()]
      .map(([type, count]) => ({ type, count }))
      .sort((a, b) => b.count - a.count || a.type.localeCompare(b.type)),
    events,
    globalVariables: [...globalVariables].sort(),
  };
}

/**
 * Comprueba que un fragmento es una lista de bloques Blockly de nivel superior.
 *
 * Es una validación deliberadamente conservadora: no intenta ser un parser XML
 * completo, solo rechaza lo que con seguridad rompería el fichero.
 */
export function validateBlockFragment(fragment: string): { blocks: number } {
  const text = fragment.trim();
  if (text === '') throw new AiaFormatError('El fragmento de bloques está vacío.');

  for (const forbidden of ['</xml>', '<?xml', '<yacodeblocks', '</yacodeblocks>', '<xml']) {
    if (text.includes(forbidden)) {
      throw new AiaFormatError(
        `El fragmento no debe contener "${forbidden}".`,
        'Pasa solo los elementos <block>…</block> de nivel superior, sin envolverlos en <xml>.',
      );
    }
  }

  if (!/^<block\b/.test(text)) {
    throw new AiaFormatError(
      'El fragmento debe empezar por <block.',
      'Cada bloque de App Inventor es un <block type="...">…</block> o <block type="..." .../>.',
    );
  }

  let depth = 0;
  let opens = 0;
  let closes = 0;
  const tokenRe = /<block\b[^>]*?(\/?)>|<\/block>/g;
  let match: RegExpExecArray | null;
  while ((match = tokenRe.exec(text)) !== null) {
    if (match[0].startsWith('</')) {
      closes += 1;
      depth -= 1;
      if (depth < 0) {
        throw new AiaFormatError('El fragmento cierra más bloques de los que abre.');
      }
    } else {
      opens += 1;
      if (match[1] !== '/') depth += 1;
    }
  }
  if (depth !== 0) {
    throw new AiaFormatError(
      'El fragmento tiene etiquetas <block> sin cerrar.',
      `Abiertos: ${opens}, cerrados: ${closes}.`,
    );
  }

  return { blocks: opens };
}

/** Inserta bloques antes de `<yacodeblocks>` (o antes de `</xml>` si no existe). */
export function insertBlocks(xml: string, fragment: string): string {
  const { blocks } = validateBlockFragment(fragment);
  if (blocks === 0) throw new AiaFormatError('El fragmento no contiene ningún bloque.');

  const yacode = xml.lastIndexOf('<yacodeblocks');
  const closing = xml.lastIndexOf('</xml>');
  const insertionPoint = yacode >= 0 ? yacode : closing;
  if (insertionPoint < 0) {
    throw new AiaFormatError(
      'El .bky no tiene ni <yacodeblocks> ni </xml>.',
      'El fichero está dañado; vuelve a exportar el .aia desde AI2Offline.',
    );
  }

  const clean = fragment.trim();
  const separator = xml[insertionPoint - 1] === '>' ? '' : '';
  return `${xml.slice(0, insertionPoint)}${clean}${separator}${xml.slice(insertionPoint)}`;
}

/** Elimina todos los bloques de nivel superior, dejando el fichero vacío pero válido. */
export function clearBlocks(xml: string): string {
  const yacode = xml.lastIndexOf('<yacodeblocks');
  const closing = xml.lastIndexOf('</xml>');
  const end = yacode >= 0 ? yacode : closing;
  if (end < 0) throw new AiaFormatError('El .bky no tiene ni <yacodeblocks> ni </xml>.');
  const rootEnd = xml.indexOf('>', xml.indexOf('<xml')) + 1;
  if (rootEnd <= 0) throw new AiaFormatError('El .bky no tiene un elemento raíz <xml> válido.');
  return `${xml.slice(0, rootEnd)}${xml.slice(end)}`;
}