---
name: e2e-testing-patterns
description: "Patrones de pruebas end-to-end con Playwright: organización de archivos por área, Page Object Model con selectores estables, configuración lista para integración continua, trazas y capturas para depurar, cuarentena y diagnóstico de pruebas inestables y bloqueo de flujos con dinero o con cartera. Actívala cuando haya que escribir pruebas Playwright, estructurar page objects, arreglar ejecuciones inestables en CI o cubrir un recorrido crítico de compra."
category: programacion
tags: ["playwright", "pruebas", "e2e", "automatizacion", "ci-cd", "page-object", "typescript", "calidad"]
---

# Patrones de pruebas end-to-end con Playwright

Una suite E2E que corre en cada push tiene que ser estable, rápida y mantenible. Las tres cosas salen de la misma decisión: no pelear contra el navegador, esperar condiciones reales y aislar lo que no es determinista.

## Cuándo usar
- Hay que escribir o ampliar pruebas con `@playwright/test`.
- Las pruebas fallan de forma intermitente y no se sabe si el problema es la app o el test.
- Faltan page objects y cada prueba repite selectores.
- Se va a cubrir un flujo crítico: pago, ejecución de operación o conexión de cartera.

Si solo hace falta revisar una web una vez, sin suite ni CI, esto es demasiada maquinaria.

## Organización de archivos

```text
tests/
├── e2e/       auth/ (login, logout, register) · features/ (browse, search, create) · api/ (endpoints)
├── fixtures/  auth.ts · data.ts
├── pages/     ItemsPage.ts
└── playwright.config.ts
```

Un archivo por área funcional, no por pantalla. Los `fixtures/` guardan estado y datos reutilizables; `pages/` alberga el Page Object Model.

## Page Object Model

El page object encapsula selectores y acciones: la prueba habla de intención, el objeto habla de DOM.

```typescript
import { Page, Locator } from '@playwright/test'

export class ItemsPage {
  readonly searchInput: Locator
  readonly itemCards: Locator

  constructor(readonly page: Page) {
    this.searchInput = page.locator('[data-testid="search-input"]')
    this.itemCards = page.locator('[data-testid="item-card"]')
  }

  async goto() {
    await this.page.goto('/items')
    await this.page.waitForLoadState('networkidle')
  }

  async search(query: string) {
    await this.searchInput.fill(query)
    await this.page.waitForResponse((r) => r.url().includes('/api/search'))
  }
}
```

Usa siempre `[data-testid="..."]`, nunca clases de estilo ni rutas del árbol DOM: cambian con el rediseño y los test se caen sin que la app falle.

## Estructura de una prueba
Cada prueba arranca de un estado conocido y lleva su caso vacío, con `test.describe` y un `beforeEach` que navega antes de actuar.

```typescript
test('should search by keyword', async ({ page }) => {
  const itemsPage = new ItemsPage(page)
  await itemsPage.goto()
  await itemsPage.search('test')
  expect(await itemsPage.itemCards.count()).toBeGreaterThan(0)
  await expect(itemsPage.itemCards.first()).toContainText(/test/i)
  await page.screenshot({ path: 'artifacts/search-results.png' })
})
```

Después busca una cadena inexistente y comprueba que aparece `no-results` con cero tarjetas.

## Configuración de Playwright

```typescript
import { defineConfig } from '@playwright/test'

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: process.env.CI ? 1 : undefined,
  reporter: [['html', { outputFolder: 'playwright-report' }]],
  use: {
    baseURL: process.env.BASE_URL || 'http://localhost:3000',
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
  },
  webServer: {
    command: 'npm run dev',
    url: 'http://localhost:3000',
    reuseExistingServer: !process.env.CI,
    timeout: 120000,
  },
})
```

`forbidOnly` impide que un `test.only` olvidado reduzca la suite en CI y `reuseExistingServer` evita levantar otro servidor en cada ejecución local. La traza se guarda en el primer reintento y el vídeo cuando algo falla: con esos dos archivos reconstruyes un fallo de CI sin reproducirlo en local. Añade proyectos por navegador solo si el producto los soporta de verdad.

## Pruebas inestables

Primero se confirma que es inestable y no que esté rota:

```bash
npx playwright test tests/search.spec.ts --repeat-each=10
npx playwright test tests/search.spec.ts --retries=3
```

Se aísla con `test.fixme(true, 'Flaky - Issue #123')` para apartarla sin silenciarla, o con `test.skip(process.env.CI, 'Flaky en CI - Issue #123')` si solo falla en integración. Una prueba en cuarentena lleva número de incidencia y fecha de revisión.

| Causa | Mal | Bien |
|---|---|---|
| Condición de carrera | `page.click(sel)` suponiendo el elemento listo | `page.locator(sel).click()`, que espera solo |
| Tiempo de red | `page.waitForTimeout(5000)` | `page.waitForResponse(r => r.url().includes('/api/data'))` |
| Animación en curso | Clic mientras el menú se despliega | `locator.waitFor({ state: 'visible' })` y luego `networkidle` |

## Integración en CI

```yaml
# .github/workflows/e2e.yml
on: [push, pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - { uses: actions/setup-node@v4, with: { node-version: 20 } }
      - run: npm ci && npx playwright install --with-deps
      - run: npx playwright test
        env: { BASE_URL: "${{ vars.STAGING_URL }}" }
      - { uses: actions/upload-artifact@v4, if: always(), with: { name: playwright-report, path: playwright-report/ } }
```

El `if: always()` es la línea que importa: sin ella el informe no se sube justo cuando hace falta, que es cuando la suite falla.

## Flujos con dinero y con cartera
- En pruebas Web3, inyecta una cartera simulada con `context.addInitScript()` que responda a `eth_requestAccounts` y `eth_chainId` con valores fijos; nunca conectes una cartera real.
- Antes de cualquier operación con dinero: `test.skip(process.env.NODE_ENV === 'production', 'Producción usa dinero real')`; y espera la respuesta del backend con nombre y código (`resp.url().includes('/api/trade') && resp.status() === 200`), nunca con un tiempo fijo, verificando luego el estado final en pantalla.

## Errores típicos
- Esperar con `waitForTimeout` en vez de por una condición observable.
- Usar clases CSS como selector y romper la suite con cada rediseño.
- Un `test.only` olvidado que deja la suite reducida a una prueba.
- Repetir el mismo recorrido de diez clics en cinco archivos.
- Dejar pruebas en cuarentena sin incidencia ni fecha.
- Añadir reintentos para tapar un fallo real en lugar de diagnosticarlo.
- Ejecutar en CI con varios workers sobre una base de datos compartida.
- Probar un flujo de pago contra producción o con una cartera real.

## Checklist antes de entregar
1. ¿Hay un archivo por área funcional y nombres en forma de afirmación?
2. ¿Los selectores son `data-testid` y viven en un page object?
3. ¿Cada prueba arranca de un estado conocido y cubre el caso vacío?
4. ¿La configuración fija `baseURL`, `forbidOnly` y reintentos solo en CI?
5. ¿Las esperas son por condición y no por tiempo?
6. ¿Trazas, capturas y vídeo se retienen al fallar?
7. ¿El informe se sube siempre como artefacto en CI?
8. ¿Los flujos con dinero se saltan en producción y las carteras están simuladas?

## Continuar el trabajo
- `automatizacion-navegadores`: para el resto del trabajo de navegador del agente.
- `estandares-typescript`: si la suite y la app comparten modelos de tipos.
- `devsecops`: cuando el pipeline necesita además análisis de seguridad.
- `auditoria-web-seguridad`: si el recorrido crítico es de autenticación o permisos.
- `react-estandares`: para los selectores y la estructura de los componentes que se prueban.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `e2e-testing-patterns-1783628268580` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/e2e-testing/SKILL.md