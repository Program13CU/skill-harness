---
name: extensiones-firefox-xpi
description: "Empaqueta, firma y publica una extensión de Firefox: estructura de un .xpi, manifest.json en MV2 y MV3, browser_specific_settings.gecko.id y strict_min_version, permisos que retrasan la revisión, la API browser.* con promesas frente a chrome.*, sidebar_action, options_ui, content_scripts, storage y mensajería entre contextos. Cubre el ciclo con web-ext: run con recarga en caliente, lint, build y sign contra AMO para obtener el .xpi firmado, además de la instalación temporal en about:debugging y la publicación listed o unlisted. Úsala cuando digas 'hazme una extensión de Firefox', 'empaqueta esto en .xpi', 'mi extensión de Firefox no carga' o 'publicar en la tienda de Firefox'."
category: web
tags: ["firefox", "xpi", "web-ext", "manifest v3", "amo", "extensiones", "firma", "webextension"]
---

# Extensiones de Firefox y paquetes .xpi

Una extensión de Firefox es una carpeta con `manifest.json` y código propio que se
empaqueta en un `.xpi`. La diferencia con Chromium no es el formato, es la API, los puntos
de extensión propios y la firma obligatoria: aquí se trabaja con `browser.*`, con
`background.scripts` y con el ecosistema de AMO.

## Cuándo usar
- Quieres publicar una extensión en addons.mozilla.org (AMO) o distribuirla tú mismo.
- Hay que empaquetar y firmar un `.xpi` que Firefox acepte sin avisos.
- La extensión no carga, sale "no está verificado" o se desactiva al reiniciar.
- Migras de MV2 a MV3 y el fondo deja de arrancar o pierde el estado.
- Necesitas `sidebar_action`, páginas de opciones o inyección en dominios concretos.
- Compartes un código base con Chrome y hay que decidir qué polyfill entra y qué no.

## Qué es un .xpi y cuándo Firefox lo instala
Un `.xpi` es un ZIP con `manifest.json` en la **raíz** (no dentro de una carpeta) y, si está
firmado, los ficheros `META-INF/manifest.mf`, `META-INF/mozilla.sf` y `META-INF/mozilla.rsa`.

| Vía | Qué exige | Duración |
|---|---|---|
| `about:debugging#/runtime/this-firefox` → Cargar complemento temporal | Nada: sirve cualquier carpeta o ZIP sin firma ni ID | Hasta cerrar el navegador |
| `about:addons` → engranaje → Instalar complemento desde archivo | Firma; un `.xpi` sin firmar da "no se ha podido instalar porque no está verificado" | Permanente |
| Firmado por AMO (listed o unlisted) | El paquete pasa por addons-linter | Permanente, con actualizaciones |

- `xpinstall.signatures.required = false` en `about:config` solo funciona en Firefox Developer Edition, Nightly y builds sin marca; en Release y ESR se ignora.
- La instalación temporal pierde el estado al reiniciar y no admite `update_url`: sirve para probar, no para entregar.
- Para Android, Firefox 120+ acepta MV3 y el subbloque `gecko_android`.

## manifest.json de Firefox
| Clave | MV2 | MV3 (Firefox 109+) |
|---|---|---|
| `manifest_version` | `2` | `3` |
| Fondo | `background.scripts` con `persistent: true` | `background.scripts` como event page, sin `persistent` |
| Permisos de host | dentro de `permissions` | en `host_permissions` |
| Botón de barra | `browser_action` | `action` |
| CSP | `content_security_policy` como cadena | `content_security_policy` como objeto con `extension_pages` |

- **Firefox no implementa `background.service_worker`** (bug 1573659): usa `background.scripts`. Si compartes el manifest con Chrome, declara ambos y deja que cada navegador elija:
```json
"background": {
  "scripts": ["background.js"],
  "service_worker": "background.js"
}
```
- `browser_specific_settings.gecko.id` es obligatorio para firmar y para tener un ID estable: `"mi-extension@ejemplo.org"` o un GUID. Sin ID, `web-ext run` inventa uno temporal y cada recarga es una extensión distinta.
- `browser_specific_settings.gecko.strict_min_version`: pon el mínimo real. `"109.0"` para MV3, `"128.0"` si usas `world: "MAIN"` o quieres evitar el problema de certificados caducados.
- `browser_specific_settings.gecko.update_url` (https) solo si gestionas tú las actualizaciones de una versión unlisted.
- `browser_specific_settings.gecko_android: {}` publica también en Android sin fijar versión.

## Permisos y fondo: lo que más retrasa la revisión
- `permissions` lleva APIs (`storage`, `tabs`, `menus`); `host_permissions` lleva dominios (`https://*.ejemplo.com/*`); MV3 además acepta `optional_host_permissions`.
- Los permisos amplios (`<all_urls>`, `tabs`, `webRequest`) fuerzan revisión humana y obligan a justificar el uso en AMO. Pide el dominio más estrecho que funcione.
- `activeTab` da acceso temporal a la pestaña activa tras un clic del usuario y evita el aviso de "leer datos de todos los sitios web".
- `optional_permissions` + `browser.permissions.request({permissions, origins})` solo se concede desde un gesto del usuario: llama dentro del `click`, nunca al arrancar.
- En MV2 el fondo persistente vive en memoria; en MV3 el event page se descarga y **pierde las variables globales**. El estado va en `browser.storage`.
- No hay service worker aquí: `importScripts` y `self.addEventListener('install')` no se ejecutan en Firefox.

## browser.* frente a chrome.*
- En Firefox, `browser.*` devuelve **promesas** y acepta callbacks; `chrome.*` funciona por compatibilidad, pero con callbacks y `chrome.runtime.lastError`.
- Escribe `await browser.storage.local.get('clave')` en lugar de la versión con callback: más corto y sin comprobar `lastError` a mano.
- Para un solo código base, entra `webextension-polyfill` y usa `browser.*` en todas partes:
```js
import browser from 'webextension-polyfill';
const { activo } = await browser.storage.local.get('activo');
```
- El polyfill no rellena huecos de manifest: `background.service_worker`, las reglas de `declarativeNetRequest` y `chrome.scripting` siguen siendo decisiones por navegador.
- En MV3, `background.type: "module"` habilita `import`/`export` en los scripts de fondo (igual que en el service worker de Chrome).
- `chrome.runtime.lastError` no existe en `browser.*`: envuelve en `try/catch` y listo.

## Piezas propias de Firefox
- `sidebar_action` (`default_panel`, `default_icon`, `default_title`, `open_at_install`) abre un panel lateral que Chromium no tiene; `browser.sidebarAction.open()` va dentro de un gesto del usuario.
- `action` es el botón de barra: `default_popup`, `default_icon`, `browser.action.setBadgeText`, `browser.action.onClicked` (no se dispara si hay `default_popup`).
- `options_ui: { page: "opciones.html", open_in_tab: false }` integra las opciones en `about:addons`; `browser_style` está obsoleto en MV3, trae tus propios estilos.
- `content_scripts` con `matches`, `js`, `css`, `run_at` (`document_start`, `document_end`, `document_idle`), `all_frames`, `match_about_blank` y `world: "MAIN"` (Firefox 128+) cuando hay que tocar las variables de la página.
- `browser.storage.local` no tiene el tope fijo de Chrome; `storage.sync` en Firefox tiene 100 KB en total y 8 KB por elemento; `storage.session` existe desde Firefox 115.
- Menús contextuales con `browser.menus` (Firefox expone `menus`, aunque `contextMenus` funcione como alias) y atajos con `commands` + `browser.commands.onCommand`.

## Mensajería, almacenamiento y red
- Popup, opciones y content scripts hablan con el fondo con `browser.runtime.sendMessage` y `browser.runtime.onMessage.addListener`.
- El fondo habla con una pestaña concreta con `browser.tabs.sendMessage(tabId, msg)`; si no hay receptor, la promesa se rechaza.
- Para flujos largos usa puertos: `browser.runtime.connect()` o `browser.tabs.connect(tabId)`, con `port.postMessage`, `port.onMessage` y `port.disconnect`.
- Devuelve `true` desde un listener que responde de forma asíncrona, o el canal se cierra antes de contestar.
- `webRequest` con bloqueo sigue disponible en Firefox MV3 (Chrome lo retiró); `declarativeNetRequest` existe desde Firefox 113 con reglas estáticas.
- `browser.runtime.getURL('panel.css')` más `web_accessible_resources` es obligatorio para que la página cargue tus recursos.

## Desarrollo con web-ext y about:debugging
```bat
npm install --global web-ext
web-ext run --source-dir .\src --firefox=firefox --start-url about:debugging
web-ext lint --source-dir .\src
```
- `web-ext run` vigila los ficheros y recarga la extensión al guardar; los `content_scripts` suelen exigir recargar también la pestaña destino.
- `about:debugging#/runtime/this-firefox` muestra el ID, ofrece **Recargar** y abre el **Inspeccionar** del fondo y de las páginas internas.
- Los `console.log` del fondo salen en el inspector del fondo, no en la consola de la página; los errores de `content_scripts` salen en la consola de la pestaña.
- `web-ext lint` (addons-linter) avisa con códigos como `MANIFEST_JSON_INVALID`, `MANIFEST_FIELD_REQUIRED`, `UNSAFE_VAR_ASSIGNMENT` (`innerHTML`), `UNSAFE_EVAL` (`eval`), `NO_DOCUMENT_WRITE`, `REMOTE_SCRIPT` o `KEY_FIREFOX_UNSUPPORTED_BY_MIN_VERSION`.
- Prueba con un perfil limpio (`--firefox-profile`) antes de subir: las extensiones ya instaladas tapan los conflictos.

## Empaquetado y firma
```bat
web-ext build --source-dir .\src --artifacts-dir .\dist --overwrite-dest
web-ext sign --source-dir .\src --channel=unlisted ^
  --api-key=%AMO_JWT_ISSUER% --api-secret=%AMO_JWT_SECRET%
```
- `web-ext build` genera `web-ext-artifacts\<nombre>-<version>.zip`; renombrarlo a `.xpi` es opcional, Firefox acepta las dos extensiones.
- Las credenciales salen de https://addons.mozilla.org/developers/addon/api/key/ (JWT issuer y secret) y son de la cuenta, no de cada extensión.
- `--channel=unlisted` descarga el `.xpi` **ya firmado** para que lo distribuyas tú, con actualizaciones por `update_url` si las quieres.
- `--channel=listed` sube el paquete a AMO y lo deja en revisión; el `.xpi` lo sirve AMO y no lo descargas.
- Un `.xpi` a mano, sin herramientas: `Compress-Archive -Path .\src\* -DestinationPath .\dist\ext.zip -Force` y renombrar a `.xpi`. Comprime **el contenido**, nunca la carpeta, y deja fuera `.git`, `node_modules` y artefactos.
- Sube la versión en cada envío (`version: "1.2.0"`, números separados por puntos): AMO rechaza repetir una versión ya publicada.

## Publicación en AMO
- La cuenta de desarrollador en addons.mozilla.org es gratuita y se puede crear sin publicar nada.
- **Listed**: aparece en el buscador de AMO con ficha, capturas y descripción; pasa por validación automática y después por revisión humana.
- **Unlisted**: no se lista en el buscador; solo validación automática y firma. Es la vía para betas internas, clientes o distribución propia.
- Tiempos reales: la validación automática tarda de segundos a minutos; la revisión humana, de horas a varios días, y se alarga con permisos amplios, código minificado o `eval`.
- Si empaquetas código minificado o transpilado, AMO pide el fuente y las instrucciones de compilación.
- El estado de la revisión se sigue en el panel de desarrollador; si rechazan, el motivo viene detallado y se corrige subiendo una versión nueva.

## Errores típicos
- Comprimir la carpeta en vez de su contenido: el ZIP lleva `src/` dentro y Firefox no encuentra `manifest.json`.
- Dejar `"persistent": true` en MV3: el manifest se rechaza directamente.
- Declarar `background.service_worker` y esperar que arranque en Firefox: no existe.
- Usar `chrome.*` con promesas y olvidar que sin callback devuelve `undefined`.
- Guardar el estado en una variable global del fondo MV3 y perderlo al descargarse el event page.
- Pedir `<all_urls>` cuando bastaba `activeTab`: semanas de revisión por nada.
- Llamar a `browser.permissions.request()` fuera de un gesto del usuario: promesa rechazada.
- Referenciar un CSS o una imagen desde un content script sin `web_accessible_resources`.
- Olvidar `browser_specific_settings.gecko.id`: el ID cambia en cada recarga y `storage.sync` se pierde.
- Instalar un `.xpi` sin firmar en Firefox Release y leer "no está verificado".
- Repetir la misma `version` en dos envíos a AMO.
- Dar por hecho que `sidebar_action` funciona en Chrome o Edge: es exclusivo de Firefox.

## Checklist antes de entregar
1. `web-ext lint` sin errores y cada aviso revisado a mano.
2. `manifest.json` en la raíz del paquete y sin `.git`, `node_modules` ni artefactos.
3. `browser_specific_settings.gecko.id` y `strict_min_version` presentes y realistas.
4. Permisos al mínimo: sin `<all_urls>` si basta `activeTab` o un dominio concreto.
5. Nada de `eval`, `new Function`, `innerHTML` con datos de la página ni scripts remotos.
6. Estado en `browser.storage`, no en variables globales del fondo.
7. Probado con `web-ext run` y recargado a mano desde `about:debugging`.
8. Probado en Firefox Release y, si aplica, en Firefox for Android.
9. Versión subida en el manifest y en la ficha de AMO.
10. `.xpi` firmado instalado una vez desde archivo para comprobar que Firefox lo acepta.
11. Ficha de AMO con descripción, capturas y justificación de cada permiso.
12. Copia de cada versión publicada guardada fuera del repositorio.

## Continuar el trabajo
- desarrollo-web-moderno
- automatizacion-navegadores
- seguridad-apis
- accesibilidad-a11y
- redaccion-tecnica
