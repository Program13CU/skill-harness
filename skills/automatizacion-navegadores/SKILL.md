---
name: automatizacion-navegadores
description: "Automatiza tareas en el navegador con Playwright: scraping robusto, rellenar formularios, descargar ficheros, sesiones persistentes y ejecucion headless en Windows. Usala para repetir un flujo web, extraer datos de una web o probar una interfaz de punta a punta."
category: datos
tags: ["playwright", "scraping", "automatizacion", "navegador", "formularios", "e2e"]
---

# Automatizacion de tareas con navegador

## Cuando usar
- Repetir un flujo web manual muchas veces (informes, altas, descargas).
- Extraer datos de una web sin API.
- Probar una interfaz de punta a punta.
- Rellenar formularios con datos de una hoja de calculo.

## Eleccion de herramienta
| Necesitas | Usa |
|---|---|
| Control fiable, varias pestanas, trazas | Playwright |
| Ecosistema Node minimo | Puppeteer |
| Ya tienes scripts Selenium | Selenium (mas lento y fragil) |
| Solo HTML estatico | `fetch` + parser (no abras navegador) |
- **No uses navegador** si la pagina es HTML plano: es 50 veces mas lento.

## Puesta en marcha
```bat
npm init -y
npm i -D playwright
npx playwright install chromium
```
```js
const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await context.newPage();

  await page.goto('https://ejemplo.com/login', { waitUntil: 'domcontentloaded' });
  await page.getByLabel('Correo').fill('usuario@ejemplo.com');
  await page.getByLabel('Contrasena').fill(process.env.PASS);
  await page.getByRole('button', { name: 'Entrar' }).click();

  await page.waitForURL('**/panel');
  const filas = await page.locator('table tbody tr').allTextContents();
  console.log(filas.length);

  await context.storageState({ path: 'estado.json' });   // reutilizar sesion
  await browser.close();
})();
```

## Reglas de robustez
- **Selectores por rol/etiqueta** (`getByRole`, `getByLabel`, `getByTestId`) antes que
  por CSS o XPath: sobreviven a redisenos.
- Espera **condiciones**, no `sleep`: `waitForSelector`, `waitForURL`, `waitForResponse`.
- Reutiliza sesion con `storageState` para no repetir login (y evita 2FA mil veces).
- Un contexto por tarea; cierra siempre (`context.close()`).
- Captura `page.on('console')` y `page.on('pageerror')` para depurar.
- `page.setDefaultTimeout(15000)`: ni 500 ms ni 5 minutos.

## Scraping responsable
- Respeta `robots.txt`, terminos de uso y `Crawl-delay`.
- Limita la concurrencia (2-4 pestanas) y anade pausas humanas entre acciones.
- Cachea lo que ya descargaste; no repitas peticiones identicas.
- No eludas captchas ni protecciones: si aparece un captcha, el flujo requiere intervencion
  humana o una API oficial.
- Datos personales: minimiza, cifra y no los acumules sin base legal.

## Descargas y ficheros
```js
const [descarga] = await Promise.all([
  page.waitForEvent('download'),
  page.getByRole('button', { name: 'Exportar' }).click()
]);
await descarga.saveAs(`salida/${descarga.suggestedFilename()}`);
```

## Depuracion
- `npx playwright codegen https://sitio` genera el script mientras navegas.
- `--headed` y `--slowmo 300` para ver que pasa.
- Trace: `context.tracing.start({screenshots:true, snapshots:true})` y `trace.zip` para
  revisar paso a paso.
- En CI: `--reporter=html` y capturas en fallo.

## Cuando la web resiste
| Sintoma | Causa | Salida |
|---|---|---|
| Contenido vacio | render por JS | espera al selector real, no a `load` |
| 403 al poco de navegar | fingerprint/rate limit | baja el ritmo, usa contexto realista |
| Cambia el DOM cada carga | clases aleatorias | selector por texto/rol |
| Login con 2FA | seguridad | sesion persistente o API oficial |

## Errores tipicos
- `sleep(5000)` en todas partes: o sobran o no alcanzan.
- Un `browser` por iteracion: consume RAM y multiplica el tiempo.
- Credenciales en el script: usa variables de entorno.
- Scrapear en paralelo agresivo y que te bloqueen la IP.
- No cerrar el navegador en el `finally`: procesos zombis.

## Referencias
- Playwright: https://playwright.dev/docs/intro
- Selectores: https://playwright.dev/docs/locators
- Buenas practicas de scraping: https://playwright.dev/docs/best-practices