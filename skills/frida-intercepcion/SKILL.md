---
name: frida-intercepcion
description: "Intercepta y modifica datos en runtime con Frida: enumerar dispositivos y procesos, enganchar funciones Java y nativas, leer y escribir memoria, y volcar trafico o argumentos. Usala para analizar el comportamiento real de una app Android o un binario de escritorio durante la ejecucion."
category: seguridad
tags: ["frida", "hooking", "android", "dinamico", "intercepcion", "instrumentacion"]
---

# Frida: intercepcion e instrumentacion

## Cuando usar
- Necesitas ver que funcion se llama, con que argumentos y que devuelve.
- Hay que saltarse una comprobacion en runtime sin recompilar.
- Hay que volcar memoria, claves o trafico generado por la app.
- Se investiga un binario o una app ofuscada.

## Requisitos
- `pip install frida-tools` (cliente) y el **frida-server** de la misma version en el
  dispositivo (Android con root o emulador).
- En escritorio Windows, Frida engancha procesos nativos sin frida-server.
- Version del cliente y del servidor **deben coincidir** exactamente.

## Puesta en marcha en Android
```bat
:: 1. comprobar dispositivo
adb devices
frida-ps -U

:: 2. subir y arrancar frida-server (root)
adb push frida-server-<ver>-android-arm64 /data/local/tmp/frida-server
adb shell "chmod 755 /data/local/tmp/frida-server"
adb shell "/data/local/tmp/frida-server &"

:: 3. confirmar
frida-ps -Uai
```

## Enumeracion
```bat
frida-ps -U                 :: procesos en el dispositivo
frida-ps -Uai               :: apps instaladas con identificador
frida-trace -U -f com.app -j "*login*"      :: traza metodos Java
frida-trace -U -f com.app -i "open*"        :: traza funciones nativas
```

## Hook Java (Android)
```javascript
Java.perform(function () {
  var Cls = Java.use("com.example.app.Login");
  Cls.checkPassword.implementation = function (user, pass) {
    console.log("[*] user=", user, " pass=", pass);
    var ret = this.checkPassword(user, pass);   // llamada original
    console.log("[*] ret=", ret);
    return true;                                 // forzar exito
  };
});
```
```bat
frida -U -f com.example.app -l hook.js --no-pause
```

## Hook nativo
```javascript
var lib = Process.getModuleByName("libtarget.so");
Interceptor.attach(lib.getExportByName("strcmp"), {
  onEnter(args) {
    console.log("strcmp", args[0].readUtf8String(), args[1].readUtf8String());
  },
  onLeave(retval) { console.log("->", retval.toInt32()); }
});
```
- `Module.enumerateExports()` para localizar simbolos; si esta stripped, usa offset
  calculado desde `base` + `RVA` obtenido del binario en Ghidra/IDA.
- `Memory.scan` para buscar patrones; `NativeFunction` para llamar funciones del binario.

## Interceptar datos de red
- Engancha `okhttp3.Request`/`Response` o `java.net.HttpURLConnection` para ver peticiones.
- Para TLS con pinning: localiza el `TrustManager` o el `CertificatePinner` y devuelve
  `null`/`true`; hazlo solo en un entorno de pruebas propio.
- Alternativa sin tocar la app: proxy (mitmproxy) + instalacion de CA en el dispositivo.

## Buenas practicas
- **Un objetivo por script**: hooks pequenos y legibles; guarda cada uno con nombre.
- `setTimeout`/`setImmediate` para trabajo asincrono; `send()` para pasar datos al host.
- Comprueba `Java.available` antes de usar la API Java: en binarios nativos no existe.
- Registra siempre el **valor original** antes de sustituirlo: sin eso no hay analisis.
- Ejecuta con `--no-pause` solo cuando sepas que la app no necesita tiempo de arranque.

## Cuando Frida no engancha
| Sintoma | Causa probable | Salida |
|---|---|---|
| `unable to find process` | nombre mal escrito o app protegida | `frida-ps -Uai` y usa el identificador |
| `Failed to spawn` | SELinux/permisos | root + `setenforce 0` en entorno de pruebas |
| Se cae al inyectar | deteccion anti-Frida | renombra el servidor, oculta puertos, hookea la deteccion |
| `access violation` | offset incorrecto | recalcula RVA con la version exacta del binario |

## Etica y legalidad
- Solo sobre apps y binarios propios o con autorizacion explicita por escrito.
- No distribuyas APKs modificadas de terceros ni claves extraidas.
- Documenta hallazgos como reporte de seguridad, no como herramienta de pirateo.

## Referencias
- Frida docs: https://frida.re/docs/home/
- frida-tools: https://frida.re/docs/frida-tools/
- Java API: https://frida.re/docs/javascript-api/