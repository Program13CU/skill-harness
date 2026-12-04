---
name: apk-apktool
description: "Desensambla, edita y reensambla APKs de Android con apktool (y APK Easy Tool en Windows): decompilar smali y recursos, modificar manifest, recompilar, alinear y firmar. Usala siempre que haya que inspeccionar o modificar una app Android empaquetada y volver a instalarla."
category: seguridad
tags: ["apk", "apktool", "smali", "android", "firma", "zipalign", "ingenieria inversa"]
---

# APK: desensamblar, editar y reensamblar

## Cuando usar
- Hay que ver o cambiar recursos, manifest, strings o smali de una APK.
- Hay que quitar o anadir permisos, cambiar el nombre del paquete o el icono.
- Hay que recompilar y volver a firmar para instalar en un dispositivo de pruebas.

## Requisitos
- **Java** (JRE 8+): `java -version`.
- **apktool.jar** (ultima version) y `apktool.bat`.
- **Android SDK build-tools**: `zipalign.exe` y `apksigner.bat`.
- **adb** para instalar y depurar.
- **APK Easy Tool** (GUI Windows) si se prefiere no usar consola: hace decompile/compile/
  sign por lotes, pero internamente usa estas mismas herramientas.

## Ciclo completo (linea de comandos)
```bat
:: 1. decompilar (smali + recursos)
apktool d app.apk -o app_dec -f

:: 2. (editar)  carpeta de trabajo
::    app_dec/AndroidManifest.xml      permisos, activities, meta-data
::    app_dec/res/values/strings.xml   textos
::    app_dec/smali*/                   bytecode en smali
::    app_dec/apktool.yml               versiones y flags

:: 3. recompilar
apktool b app_dec -o app_mod.apk

:: 4. alinear y firmar (obligatorio para instalar)
zipalign -p -f 4 app_mod.apk app_aligned.apk
keytool -genkeypair -v -keystore debug.keystore -alias debug ^
  -keyalg RSA -keysize 2048 -validity 10000 -storepass android -keypass android
apksigner sign --ks debug.keystore --ks-pass pass:android --key-pass pass:android ^
  --out app_signed.apk app_aligned.apk

:: 5. verificar e instalar
apksigner verify --print-certs app_signed.apk
adb install -r app_signed.apk
```

## Modificaciones habituales
| Objetivo | Donde se toca |
|---|---|
| Quitar un permiso | `AndroidManifest.xml`: borrar el `<uses-permission>` |
| Cambiar textos | `res/values/strings.xml` (y `values-*/` para otros idiomas) |
| Renombrar la app | `app_name` en `strings.xml` |
| Cambiar icono | `res/mipmap-*/ic_launcher.*` o adaptive icon |
| Quitar anuncios/telemetria | smali del SDK correspondiente + manifest |
| Hacer debuggeable | `android:debuggable="true"` en `<application>` |
| Saltarse un check simple | smali del metodo: `const/4 v0, 0x1` + `return v0` |

## Reglas de trabajo
- **Copia siempre la APK original** a una carpeta de trabajo y no la sobrescribas.
- **Registra cada cambio** (patch en texto) para poder reproducirlo.
- Si `apktool b` falla por recursos, prueba `--use-aapt2` y revisa la version de apktool
  frente a la del APK; un APK con recursos de Android 14 necesita apktool reciente.
- **No firmes con la clave de otro**: usa una keystore de pruebas propia.
- APK sin firma o mal alineada = `INSTALL_PARSE_FAILED` o cierre al arrancar.

## Verificacion
- `apktool d` y `apktool b` sin cambios debe producir una APK que instale y abra.
  Si no, el problema es de toolchain, no de tu edicion.
- `adb logcat | findstr /i "AndroidRuntime"` para ver el crash real tras un cambio.
- Prueba en un dispositivo o emulador **de pruebas**, nunca en un telefono personal.

## Cuando el APK resiste
- **Split APKs** (`.apks`, `.xapk`): instala con `adb install-multiple base.apk split_*.apk`.
- **Ofuscacion con nombres ilegibles**: usa jadx para leer Java equivalente y localizar el
  metodo antes de editar smali.
- **Verificacion de firma en runtime**: la app compara el hash; requiere parchear smali.
- **Native libs** (`.so`): el trabajo pasa a ingenieria inversa de binarios.

## Errores tipicos
- Olvidar `zipalign` y firmar solo con `apksigner` → fallo de instalacion.
- Recompilar con `aapt` en vez de `aapt2` en APKs modernas.
- Editar `res/values` en lugar de la carpeta de idioma que realmente usa la app.
- Instalar sin desinstalar la version firmada por el desarrollador (firmas distintas).

## Referencias
- apktool: https://apktool.org/docs/
- apksigner: https://developer.android.com/tools/apksigner
- adb: https://developer.android.com/tools/adb