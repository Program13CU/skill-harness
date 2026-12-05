#!/usr/bin/env node
/**
 * Recolector del catálogo público de mcpmarket.com (mecanismo no oficial).
 *
 * Por qué funciona: el buscador del sitio es JavaScript, pero el leaderboard y
 * las páginas de categoría llegan **renderizados en el servidor**, y cada ficha
 * de skill expone el repositorio de origen con su commit. Eso permite construir
 * el catálogo sin navegador y sin depender de la API interna (que responde 403).
 *
 * Subcomandos:
 *   node tools/market-harvest.mjs cards            # tarjetas de categorías + leaderboard
 *   node tools/market-harvest.mjs enrich [n]       # ficha de cada tarjeta: origen y repo
 *   node tools/market-harvest.mjs fetch [n]        # descarga el SKILL.md de las que tengan repo
 *
 * Todo se guarda en `work/market/` y es reanudable: lo ya descargado se salta.
 */
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = new URL('..', import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1');
const OUT = join(ROOT, 'work', 'market');
const SRC = join(ROOT, 'sources', 'market');
mkdirSync(OUT, { recursive: true });
mkdirSync(SRC, { recursive: true });

const BASE = 'https://mcpmarket.com/es';
const UA = {
  'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
  accept: 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
  'accept-language': 'es-ES,es;q=0.9,en;q=0.8',
  'cache-control': 'no-cache',
  'upgrade-insecure-requests': '1',
  'sec-fetch-dest': 'document',
  'sec-fetch-mode': 'navigate',
  'sec-fetch-site': 'same-origin',
  'sec-fetch-user': '?1',
};
const PACE_MS = Number(process.env.MARKET_PACE_MS ?? 1500);

/** Categorías alineadas con las ramas pedidas. */
const CATEGORIES = [
  'developer-tools',
  'api-development',
  'browser-automation',
  'web-scraping-data-collection',
  'deployment-devops',
  'data-science-ml',
  'security-testing',
  'design-tools',
  'mobile-development',
  'database-management',
  'cloud-infrastructure',
  'marketing-automation',
  'content-management',
  'analytics-monitoring',
  'official',
];

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function get(url, tries = 5) {
  let lastError;
  for (let attempt = 0; attempt < tries; attempt += 1) {
    try {
      const response = await fetch(url, { headers: UA });
      if (response.status === 403 || response.status === 429) {
        // Límite de ritmo: enfriar y volver a intentarlo, cada vez más despacio.
        const wait = 15000 * (attempt + 1);
        console.log(`    rate limit (${response.status}); espero ${Math.round(wait / 1000)} s`);
        await sleep(wait);
        throw new Error(`HTTP ${response.status}`);
      }
      if (response.status >= 400) throw new Error(`HTTP ${response.status}`);
      return await response.text();
    } catch (err) {
      lastError = err;
      await sleep(700 * (attempt + 1));
    }
  }
  throw lastError;
}

/** Tarjetas de una página de listado (leaderboard o categoría). */
function parseCards(html, context) {
  const MARK = 'id="skill-card-';
  const rows = [];
  let cursor = 0;
  while (true) {
    const at = html.indexOf(MARK, cursor);
    if (at < 0) break;
    const next = html.indexOf(MARK, at + MARK.length);
    const segment = html.slice(at, next < 0 ? Math.min(html.length, at + 20000) : next);
    cursor = at + MARK.length;

    const slug = segment.slice(MARK.length).split('"')[0];
    if (!slug) continue;
    const tokens = segment
      .replace(/<script[\s\S]*?<\/script>/g, ' ')
      .replace(/<svg[\s\S]*?<\/svg>/g, ' ')
      .replace(/<[^>]+>/g, '¦')
      .replace(/&amp;/g, '&')
      .replace(/&#x27;/g, "'")
      .split('¦')
      .map((t) => t.trim())
      .filter(Boolean);

    let index = 0;
    const hash = tokens.indexOf('#');
    if (hash >= 0 && /^\d+$/.test(tokens[hash + 1] ?? '')) index = hash + 2;
    else if (/^\d+$/.test(tokens[0] ?? '')) index = 1;

    const rest = tokens.slice(index);
    const name = rest[0] ?? '';
    const popularityToken = [...rest].reverse().find((t) => /^\d+(?:\.\d+)?k?$/.test(t)) ?? '';
    const popularity = popularityToken.endsWith('k') ? Number(popularityToken.slice(0, -1)) * 1000 : Number(popularityToken || 0);
    const cardCategory = rest.find((t, i) => i > 1 && /^[A-Z][A-Za-z0-9 &/+.-]{2,40}$/.test(t)) ?? context;
    const description = rest.slice(1).find((t) => t !== cardCategory && t !== popularityToken && t.length > 30) ?? '';

    rows.push({
      slug,
      name,
      description,
      category: context === 'leaderboard' ? cardCategory : context,
      popularity,
      premium: /Premium/.test(segment),
      sourceList: context,
    });
  }
  return rows;
}

function loadJson(name, fallback) {
  const path = join(OUT, name);
  if (!existsSync(path)) return fallback;
  try {
    return JSON.parse(readFileSync(path, 'utf8'));
  } catch {
    return fallback;
  }
}

function saveJson(name, value) {
  writeFileSync(join(OUT, name), JSON.stringify(value, null, 2), 'utf8');
}

/** Extrae el origen (repo, commit, ruta) de una ficha de skill. */
function extractSource(html) {
  const match = html.match(/https:\/\/github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+)\/(?:tree|blob)\/([0-9a-f]{7,40})\/([A-Za-z0-9_\-./]+)/);
  if (match) {
    const [, owner, repo, ref, path] = match;
    return {
      repo: `${owner}/${repo}`,
      ref,
      path: path.replace(/\/+$/, ''),
      raw: `https://raw.githubusercontent.com/${owner}/${repo}/${ref}/${path.replace(/\/+$/, '')}/SKILL.md`,
      kind: 'github',
    };
  }
  const install = html.match(/npx\s+skillfish\s+add\s+([A-Za-z0-9_\-./]+)\s+([A-Za-z0-9_\-./]+)/);
  if (install) {
    return { repo: install[1], ref: '', path: install[2], raw: '', kind: 'skillfish' };
  }
  const repoOnly = html.match(/https:\/\/github\.com\/([A-Za-z0-9_.-]+)\/([A-Za-z0-9_.-]+)"/);
  if (repoOnly) return { repo: `${repoOnly[1]}/${repoOnly[2]}`, ref: '', path: '', raw: '', kind: 'repo' };
  return null;
}

const command = process.argv[2] ?? 'cards';
const limit = Number(process.argv[3]) || 0;

if (command === 'cards') {
  const previous = loadJson('cards.json', { rows: [] });
  const all = [...(previous.rows ?? [])];
  console.log(`tarjetas previas conservadas: ${all.length}`);
  for (const category of CATEGORIES) {
    for (const page of [1, 2]) {
      const url = page === 1 ? `${BASE}/tools/skills/categories/${category}` : `${BASE}/tools/skills/categories/${category}?page=${page}`;
      try {
        const html = await get(url);
        const rows = parseCards(html, category);
        all.push(...rows);
        console.log(`  ${category} p${page}: ${rows.length} tarjetas`);
      } catch (err) {
        console.log(`  ${category} p${page}: ERROR ${err.message}`);
      }
      await sleep(PACE_MS);
    }
  }
  try {
    const html = await get(`${BASE}/tools/skills/leaderboard`);
    const rows = parseCards(html, 'leaderboard');
    all.push(...rows);
    console.log(`  leaderboard: ${rows.length} tarjetas`);
  } catch (err) {
    console.log(`  leaderboard: ERROR ${err.message}`);
  }

  // Deduplicar conservando la popularidad máxima y todas las categorías vistas.
  const bySlug = new Map();
  for (const row of all) {
    const existing = bySlug.get(row.slug);
    if (!existing) {
      bySlug.set(row.slug, row);
      continue;
    }
    existing.popularity = Math.max(existing.popularity, row.popularity);
    if (existing.sourceList !== row.sourceList) existing.sourceList = `${existing.sourceList},${row.sourceList}`;
    if (!existing.description && row.description) existing.description = row.description;
  }
  const rows = [...bySlug.values()].sort((a, b) => b.popularity - a.popularity);
  saveJson('cards.json', { updated: new Date().toISOString(), count: rows.length, rows });
  console.log(`cards.json: ${rows.length} skills únicas`);
} else if (command === 'enrich') {
  const cards = loadJson('cards.json', null);
  if (!cards) {
    console.error('falta work/market/cards.json: ejecuta primero "cards"');
    process.exit(1);
  }
  const enrichedPath = join(OUT, 'enriched.json');
  const enriched = loadJson('enriched.json', { rows: [] });
  const seen = new Map(enriched.rows.map((row) => [row.slug, row]));
  const queue = cards.rows.filter((row) => !seen.has(row.slug));
  const todo = limit > 0 ? queue.slice(0, limit) : queue;
  console.log(`enriqueciendo ${todo.length} de ${queue.length} pendientes`);
  let done = 0;
  for (const card of todo) {
    try {
      const html = await get(`${BASE}/tools/skills/${card.slug}`);
      const source = extractSource(html);
      seen.set(card.slug, { ...card, ...source, pageBytes: html.length, hasBody: /SKILL\.md/.test(html) });
    } catch (err) {
      seen.set(card.slug, { ...card, sourceError: err.message });
    }
    done += 1;
    if (done % 10 === 0) {
      saveJson('enriched.json', { updated: new Date().toISOString(), rows: [...seen.values()] });
      console.log(`  ${done}/${todo.length}`);
    }
    await sleep(200);
  }
  const rows = [...seen.values()];
  saveJson('enriched.json', { updated: new Date().toISOString(), count: rows.length, rows });
  const withRepo = rows.filter((row) => row.raw).length;
  console.log(`enriched.json: ${rows.length} fichas, ${withRepo} con SKILL.md descargable`);
} else if (command === 'fetch') {
  const enriched = loadJson('enriched.json', null);
  if (!enriched) {
    console.error('falta work/market/enriched.json: ejecuta primero "enrich"');
    process.exit(1);
  }
  const candidates = enriched.rows.filter((row) => row.raw && !row.premium);
  const todo = limit > 0 ? candidates.slice(0, limit) : candidates;
  console.log(`descargando ${todo.length} de ${candidates.length} candidatas`);
  let saved = 0;
  for (const row of todo) {
    const target = join(SRC, row.slug, 'SKILL.md');
    if (existsSync(target)) continue;
    try {
      const body = await get(row.raw);
      mkdirSync(join(SRC, row.slug), { recursive: true });
      writeFileSync(target, body, 'utf8');
      saved += 1;
      if (saved % 10 === 0) console.log(`  ${saved} descargadas`);
    } catch (err) {
      console.log(`  ${row.slug}: ${err.message}`);
    }
    await sleep(120);
  }
  console.log(`descargadas ${saved} skills nuevas en sources/market/`);
} else {
  console.error(`subcomando desconocido: ${command}`);
  process.exit(1);
}