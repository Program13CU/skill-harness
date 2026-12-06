---
name: extensiones-chromium
description: "Extensiones MV3 para Chrome, Edge, Opera, Brave y Vivaldi con un único paquete: manifest.json con action, background.service_worker, content_scripts, host_permissions y commands, los cambios de MV3 que rompen extensiones viejas (declarativeNetRequest en lugar del webRequest de bloqueo, chrome.scripting, prohibición de código remoto y de eval), mínimo privilegio con activeTab, mensajería, storage y alarms, depuración en chrome://extensions y empaquetado en ZIP y .crx con la clave .pem que no se puede perder. Úsala cuando digas 'hazme una extensión de Chrome', 'publicar en la tienda de Chrome', 'mi service worker muere', 'empaqueta esto en .crx' o 'quiero subirla también a Edge y Opera'."
category: web
tags: ["chrome", "chromium", "manifest v3", "crx", "extensiones", "service worker", "edge", "web store"]
---

# Extensiones para navegadores Chromium

Chrome, Edge, Opera, Brave y Vivaldi comparten motor y API: el mismo paquete MV3 sirve para
todos. Lo que cambia es la tienda, la revisión y los detalles de empaquetado; el resto se
decide en `manifest.json` y en el service worker.

## Cuándo usar
- Vas a crear o migrar una extensión a Manifest V3.
- La extensión funciona al cargarla descomprimida pero falla al publicarla.
- El service worker se apaga, pierde el estado o los eventos no llegan.
- Hay que empaquetar para la Chrome Web Store o generar un `.crx` interno.
- La tienda rechazó el envío por permisos, código remoto o ficha incompleta.
- Quieres reutilizar el mismo ZIP en Edge, Opera, Brave y Vivaldi.

## Un paquete, varias tiendas
| Tienda | Navegadores | Envío | Notas |
|---|---|---|---|
| Chrome Web Store | Chrome, Brave, Vivaldi, Chromium | Cuota única de 5 USD | Es la tienda de referencia; Brave y Vivaldi se alimentan de ella |
| Partner Center | Microsoft Edge | Gratis, cuenta de trabajo o personal | Sube el mismo ZIP; revisión propia y a veces más rápida |
| Opera add-ons | Opera, Opera GX | Gratis, cuenta propia | Acepta el ZIP y firma su propio CRX |
- `minimum_chrome_version: "120"` evita instalaciones en navegadores viejos; en Edge y Opera se interpreta como la versión equivalente del motor.
- Opera añade APIs propias y todas son opcionales; el núcleo MV3 es idéntico, así que un `chrome.*` estándar funciona en las tres tiendas.
- Ninguna tienda admite código remoto: todo el JavaScript debe viajar dentro del paquete, también en Edge.
- Edge rechaza cambios de permisos silenciosos en una actualización y exige explicar los datos tratados, igual que Chrome.

## manifest.json MV3: claves que importan
```json
{
  "manifest_version": 3,
  "name": "Mi extension",
  "version": "1.2.0",
  "description": "Frase corta de menos de 132 caracteres",
  "minimum_chrome_version": "120",
  "icons": { "16": "icons/16.png", "32": "icons/32.png", "48": "icons/48.png", "128": "icons/128.png" },
  "action": { "default_popup": "popup.html", "default_icon": "icons/48.png" },
  "background": { "service_worker": "sw.js", "type": "module" },
  "content_scripts": [
    { "matches": ["https://*.ejemplo.com/*"], "js": ["cs.js"], "run_at": "document_idle" }
  ],
  "permissions": ["storage", "alarms", "activeTab", "scripting"],
  "host_permissions": ["https://api.ejemplo.com/*"],
  "optional_host_permissions": ["https://*/*"],
  "content_security_policy": { "extension_pages": "script-src 'self'; object-src 'self'" },
  "commands": {
    "abrir-panel": { "suggested_key": { "default": "Ctrl+Shift+Y" }, "description": "Abrir panel" }
  },
  "web_accessible_resources": [
    { "resources": ["panel.css"], "matches": ["https://*.ejemplo.com/*"] }
  ]
}
```
- Obligatorios: `manifest_version`, `name`, `version`; `description` no pasa de 132 caracteres y `icons` quiere 16, 32, 48 y 128 (el 128 es el de la tienda).
- `background.service_worker` es un worker: no hay `window`, ni `document`, ni `XMLHttpRequest`, ni `localStorage`. Solo `self`, `fetch`, `importScripts` (clásico) o `import` con `"type": "module"`.
- `web_accessible_resources` en MV3 es una lista de objetos con `resources` y `matches`; la forma de MV2 (array de rutas) ya no vale.
- `action` sustituye a `browser_action` y `page_action`; `chrome.action.onClicked` no se dispara si defines `default_popup`.
- `content_scripts` acepta `matches`, `exclude_matches`, `js`, `css`, `run_at`, `all_frames` y `world: "MAIN"` para tocar las variables de la página.
- `commands` da atajos de teclado; `content_security_policy.extension_pages` solo puede endurecerse, nunca relajarse.

## Lo que MV3 rompe respecto a MV2
- El `webRequest` de bloqueo desaparece para extensiones normales: se sustituye por `declarativeNetRequest` con `declarative_net_request.rule_resources` en el manifest.
- Límites de reglas: 30.000 estáticas garantizadas, 5.000 dinámicas más de sesión y 1.000 de expresión regular; `updateDynamicRules` y `updateSessionRules` las cambian en caliente y `declarativeNetRequestFeedback` sirve para depurar.
- El fondo persistente ya no existe: el service worker se apaga tras unos 30 segundos sin eventos y muere a los 5 minutos dentro de un mismo evento.
- Código remoto prohibido: nada de `<script src="https://cdn...">` ni de descargar JavaScript y evaluarlo; si necesitas lógica nueva, va en una actualización del paquete.
- `eval`, `new Function` y `setTimeout("codigo")` quedan fuera; el linter y la revisión los detectan.
- `chrome.tabs.executeScript` pasa a `chrome.scripting.executeScript({ target: { tabId }, files: ["cs.js"] })` o a `func:` con argumentos serializables.
- `chrome.extension.getBackgroundPage()` ya no existe: popup y opciones hablan con el worker por mensajería.

## Permisos y privacidad
- Mínimo privilegio: `activeTab` + `scripting` cubre "actúa cuando el usuario hace clic" sin la advertencia de leer todos los sitios.
- `host_permissions` se conceden al instalar; `optional_host_permissions` se piden con `chrome.permissions.request()` y solo desde un gesto del usuario.
- `chrome.permissions.contains()`, `remove()` y los eventos `onAdded`/`onRemoved` permiten comprobar, revocar y reaccionar.
- Cambiar de un dominio concreto a `<all_urls>` desactiva la extensión hasta que el usuario acepte los permisos nuevos: avísalo en la interfaz.
- La ficha tiene una pestaña de prácticas de privacidad: declara qué datos recoges, para qué y si salen del navegador; con datos personales, la URL de la política es obligatoria.
- Cuantos más permisos sensibles (`tabs`, `webRequest`, `debugger`, `management`), más tarda la revisión y más probable es que pidan justificación escrita.
- Si un permiso solo hace falta para una función opcional, decláralo como opcional y pídelo en ese momento.

## Mensajería, almacenamiento y alarmas
- `chrome.runtime.sendMessage(msg)` devuelve promesa en MV3; en `chrome.runtime.onMessage.addListener` hay que devolver `true` para responder más tarde con `sendResponse`.
- `chrome.tabs.sendMessage(tabId, msg)` desde el popup o el worker; el error clásico es "Could not establish connection. Receiving end does not exist." cuando no hay content script en esa pestaña.
- Para flujos largos, puertos: `chrome.runtime.connect({ name })`, `port.postMessage`, `port.onMessage`, `port.onDisconnect`.
- `storage.local`: 10 MB con permiso `unlimitedStorage` ampliable; `storage.sync`: 100 KB en total, 8 KB por elemento y 512 elementos; `storage.session`: 10 MB en memoria desde Chrome 112 y se pierde al reiniciar.
- `chrome.storage.onChanged` propaga los cambios a los demás contextos; nunca guardes estado solo en variables del worker.
- `chrome.alarms` desde Chrome 120 admite periodos de 30 segundos (`periodInMinutes: 1` es lo prudente); `setInterval` no sirve en un worker que se apaga.
- `chrome.runtime.onInstalled` para sembrar valores por defecto y `onStartup` para lo que dependa del arranque del navegador.

## Desarrollo y depuración
- `chrome://extensions` → activar "Modo de desarrollador" → "Cargar descomprimida" y elegir la carpeta con `manifest.json` en la raíz.
- Los errores de manifest aparecen en esa página ("Could not load manifest."); los del worker, en su propia consola, no en la de la página.
- Tras editar: botón de recargar de la extensión; los `content_scripts` exigen recargar también la pestaña, y el popup, volver a abrirlo.
- Inspeccionar el worker: enlace "service worker" en la tarjeta de la extensión. Si no aparece, el worker ya murió: hay que despertarlo con un evento para verlo arrancar en frío.
- `chrome://serviceworker-internals` lista los workers registrados, su estado y permite terminarlos a mano para reproducir el fallo de arranque.
- Errores habituales en consola: "Uncaught (in promise)", "The message port closed before a response was received", "Cannot access contents of the page" y "Extension context invalidated" al usar un content script de una extensión ya recargada.
- Los `console.log` del worker no se ven en la consola de la web; usa `chrome.storage` o mensajería si necesitas volcar datos al popup.

## Empaquetado: ZIP, .crx y la clave .pem
- Para la tienda se sube un **ZIP con el contenido** en la raíz: `manifest.json` en el primer nivel, sin carpeta contenedora, y sin `.git`, `node_modules` ni `.map` si no quieres publicar el fuente.
```bat
chrome.exe --pack-extension="C:\ruta\ext" --pack-extension-key="C:\ruta\ext.pem"
```
- El mismo comando sin `--pack-extension-key` genera `ext.pem` y `ext.crx` la primera vez; el `.pem` es la clave privada RSA que fija el ID de la extensión.
- **Guarda el `.pem`**: el ID se deriva de la clave pública; si lo pierdes y vuelves a empaquetar, el ID cambia, se pierden las instalaciones, las reseñas y los pagos ya otorgados.
- El equivalente con ratón está en `chrome://extensions` → "Empaquetar extensión".
- El `.crx` solo hace falta para distribuir fuera de tienda (empresas, pruebas internas, sideload); en la tienda la firma la pone la propia tienda.
- Verifica el ZIP antes de subir: `manifest.json` en la raíz, iconos presentes y ninguna ruta con `\` o acentos.

## Publicación por tienda
- Chrome Web Store: alta de desarrollador con cuota única de 5 USD y verificación de identidad y de contacto.
- Ficha: nombre, descripción corta, categoría, idioma, capturas de 1280x800 o 640x400, icono de 128 y tile promocional de 440x280.
- Revisión: de uno a tres días laborables en el caso normal, más larga con permisos amplios, código ofuscado o cambios de permisos; una actualización también pasa por revisión.
- No se declara `update_url`: la tienda sirve las actualizaciones y controla la versión.
- Edge: Partner Center (partner.microsoft.com), mismo ZIP, publicación gratuita y revisión independiente; suele pedir la política de privacidad enlazada.
- Opera: addons.opera.com con cuenta propia; acepta el ZIP y firma su CRX.
- Brave y Vivaldi no tienen tienda propia: estando en la Chrome Web Store ya estás publicado en ellos.
- Sube siempre `version` mayor que la anterior; el mismo número se rechaza en todas las tiendas.

## Errores típicos
- Meter código remoto (CDN, `eval`, `new Function`) y comerse el rechazo por política de MV3.
- Perder el `.pem`: cambia el ID y hay que reinstalar la extensión en cada equipo.
- Subir la carpeta en vez de su contenido: el ZIP lleva `ext/` dentro y la tienda no ve `manifest.json`.
- Guardar el estado en variables del service worker y perderlo a los 30 segundos de inactividad.
- Registrar listeners dentro de un `async` o de un `try`: el evento llega después del arranque y nadie lo escucha.
- Usar `window`, `document` o `XMLHttpRequest` dentro del service worker.
- Pedir `<all_urls>` cuando bastaba `activeTab` y multiplicar el tiempo de revisión.
- Llamar a `chrome.permissions.request()` fuera de un gesto del usuario.
- Enviar un mensaje a una pestaña sin content script: "Receiving end does not exist".
- Confiar tareas periódicas a `setInterval` y descubrir que el worker nunca las ejecuta.
- Reutilizar el número de versión en la tienda y ver la subida rechazada.
- Tratar `storage.sync` como base de datos: 8 KB por elemento y 512 claves.

## Checklist antes de entregar
1. `manifest_version: 3` con `name`, `version`, `description` de menos de 132 caracteres e iconos 16/32/48/128.
2. `background.service_worker` sin `window`, `document`, `XMLHttpRequest` ni `localStorage`.
3. Listeners registrados en el nivel superior del worker, fuera de funciones asíncronas.
4. Permisos mínimos y justificados; `activeTab` antes que `host_permissions` amplios.
5. `chrome.scripting` en lugar de `tabs.executeScript` y sin inyección de código remoto.
6. Cero `eval`, cero `new Function`, CSP sin relajar y ningún script externo.
7. Estado persistido en `chrome.storage`, no en variables globales del worker.
8. Probado cargando descomprimida, con recarga manual y terminando el worker a propósito.
9. Probado en Chrome y en Edge con el mismo ZIP, y en una ventana de incógnito.
10. `.pem` guardado en un lugar seguro y fuera del repositorio si la extensión es interna.
11. ZIP sin carpeta contenedora, sin `.git`, sin `node_modules` y con `manifest.json` en la raíz.
12. Ficha con capturas, política de privacidad y justificación de cada permiso.

## Continuar el trabajo
- desarrollo-web-moderno
- automatizacion-navegadores
- devsecops
- seguridad-apis
- ui-ux-web
