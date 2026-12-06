---
name: comparador-antivirus
description: "Compara y rankea dos o mas antivirus instalados en un mismo PC: estado real, detecciones, impacto en rendimiento y configuracion, con una puntuacion reproducible. Usala cuando hay varios antivirus conviviendo y hay que decidir cual mantener."
category: seguridad
tags: ["antivirus", "comparativa", "rendimiento", "defender", "benchmark", "windows"]
---

# Comparador de antivirus

## Cuando usar
- Hay 2 o mas antivirus instalados y se quiere decidir cual conservar.
- Se sospecha que un antivirus ralentiza el equipo.
- Hay que justificar una decision de compra o de desinstalacion.

## Paso 1: inventario real
```powershell
Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct |
  Select-Object displayName, productState, pathToSignedProductExe, timestamp

# decodificar productState: 0x0X10 habilitado, 0x00 actualizado, 0x10/0x11 activo
```
- Windows **solo permite un antivirus activo** en tiempo real a la vez; el segundo suele
  quedar en modo pasivo o desactivarse solo. Comprueba cual esta realmente activo:
  `Get-MpComputerStatus | Select RealTimeProtectionEnabled`.
- Un "dos antivirus" real suele ser: Defender + un tercero, con Defender en pasivo.
  Mantener ambos activos provoca conflictos y lentitud.

## Paso 2: matriz de comparacion
Puntua cada producto de 1 a 5 en estas filas y suma con pesos:

| Criterio | Peso | Como se mide |
|---|---|---|
| Deteccion (ultimo test independiente) | 30 % | AV-TEST / AV-Comparatives del trimestre |
| Falsos positivos | 15 % | idem informe |
| Impacto en rendimiento | 20 % | tiempo de copia, arranque, compilacion |
| Proteccion en tiempo real activa | 15 % | estado real, no el icono |
| Gestion de exclusiones y politicas | 10 % | riesgo operativo que introduce |
| Coste / licencias | 10 % | precio por equipo y ano |

## Paso 3: medir rendimiento (mismo equipo, mismo momento)
```powershell
# tiempo de copia de un set fijo (1 GB) con el antivirus activo
Measure-Command { Copy-Item <carpeta-de-trabajo>\1gb.bin <carpeta-de-trabajo>\ -Force }

# tiempo de arranque (reinicio limpio, 3 veces, media)
(Get-WinEvent -LogName "Microsoft-Windows-Diagnostics-Performance/Operational" |
  Where-Object Id -eq 100 | Select-Object -First 3 TimeCreated, @{n='BootMs';e={$_.Properties[0].Value}})
```
- Repite 3 veces y usa la **mediana**, no el mejor dato.
- El mismo set de ficheros, el mismo disco y sin actualizaciones en medio.
- Desinstala entre pruebas: no midas dos antivirus a la vez.

## Paso 4: deteccion con muestras propias
- Usa la **muestra EICAR** (fichero inofensivo estandar) para verificar que el motor
  reacciona y cuanto tarda en cuarentena.
- No uses malware real fuera de un laboratorio aislado.
- Para calidad de deteccion, apóyate en informes independientes: no puedes reproducir
  10 000 muestras en casa.

## Paso 5: informe
```
Equipo, SO, fecha, version de cada producto y de sus firmas
Estado: cual esta activo en tiempo real (evidencia: salida del comando)
Puntuacion por criterio y total ponderado
Rendimiento: mediana de cada prueba (ms) por producto
Conclusion: cual mantener y por que
Riesgos de la decision: que se pierde al desinstalar el otro
Plan: desinstalar X, verificar Defender activo, reescanear
```

## Reglas
- **Nunca dos motores en tiempo real**: elige uno.
- Evalua con las firmas actualizadas el mismo dia.
- Un antivirus que no se actualiza en 7 dias pierde la comparacion automaticamente.
- Documenta las exclusiones de cada producto: son el punto ciego real.

## Errores tipicos
- Comparar solo por el icono verde del area de notificacion.
- Medir rendimiento con el equipo cargado de otros procesos.
- Ignorar falsos positivos: rompen el trabajo diario.
- Instalar un tercero sin desactivar Defender y concluir que "Windows va lento".

## Referencias
- AV-TEST: https://www.av-test.org/
- AV-Comparatives: https://www.av-comparatives.org/
- EICAR: https://www.eicar.org/download-anti-malware-testfile/