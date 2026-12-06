---
name: auditoria-antivirus
description: "Audita la proteccion antimalware de un equipo o flota: verifica el estado real del antivirus, revisa exclusiones y politicas, escanea e interpreta detecciones, y analiza muestras con VirusTotal. Usala para comprobar si un Windows esta realmente protegido o para triagear un fichero sospechoso."
category: seguridad
tags: ["antivirus", "defender", "virustotal", "malware", "escaneo", "endpoint"]
---

# Auditoria antivirus

## Cuando usar
- Comprobar si el antivirus esta activo, actualizado y bien configurado.
- Hay un fichero, proceso o equipo sospechoso y hay que decidir si es malicioso.
- Revisar exclusiones que alguien puso "para que funcione mas rapido".
- Verificar proteccion en varios equipos antes de una entrega.

## Paso 1: estado real en Windows
```powershell
# Estado global del antivirus (registrado en Security Center)
Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntiVirusProduct |
  Select-Object displayName, productState, timestamp

# Defender: firma, motor, proteccion en tiempo real
Get-MpComputerStatus | Select-Object AMServiceEnabled, RealTimeProtectionEnabled,
  AntivirusSignatureLastUpdated, AntivirusSignatureVersion, QuickScanEndTime

# Amenazas registradas
Get-MpThreatDetection | Select-Object InitialDetectionTime, ThreatID, Resources

# Exclusiones (aqui se esconden los agujeros)
Get-MpPreference | Select-Object ExclusionPath, ExclusionExtension, ExclusionProcess
```
- `productState` se decodifica: los bits altos indican si esta activo y actualizado.
  Si `RealTimeProtectionEnabled` es `False`, el equipo **no** esta protegido aunque el
  servicio corra.
- Un tercer antivirus instalado puede desactivar Defender a proposito; no es un fallo.

## Paso 2: politicas y huecos
- **Exclusiones**: cada ruta excluida es un punto ciego. Justifica cada una y caducala.
- **PUA/Adware**: `Get-MpPreference | Select PUAProtection` (1 = bloquea).
- **Proteccion de red y contra ransomware**: `EnableNetworkProtection`,
  `EnableControlledFolderAccess` (audit vs block).
- **Actualizaciones**: firma de mas de 3 dias = riesgo alto.
- **Tamper protection** activada: impide que malware apague Defender.
- **Registro de eventos**: `Microsoft-Windows-Windows Defender/Operational`, IDs 1116
  (deteccion) y 1117 (accion). Sin estos eventos, no hay auditoria posible.

## Paso 3: escaneo
```powershell
Update-MpSignature
Start-MpScan -ScanType QuickScan
Start-MpScan -ScanType FullScan
# un fichero o carpeta concreta
Start-MpScan -ScanType CustomScan -ScanPath "<carpeta-de-la-muestra>"
```
- El escaneo **no** sustituye al analisis de la muestra: solo dice que el motor actual
  la reconoce.
- Guarda la salida y la version de firma como evidencia de la auditoria.

## Paso 4: triage de una muestra con VirusTotal
1. Calcula el hash **sin abrir** el fichero:
   `Get-FileHash .\muestra.exe -Algorithm SHA256`
2. Busca el hash en VirusTotal antes de subir nada: no se suben muestras confidenciales
   a un servicio publico.
3. Interpreta: `x/70` detecciones con nombres genericos (`Gen:Variant`, `Trojan.Generic`)
   es mas debil como evidencia que detecciones con nombre especifico y coincidente.
4. Un 0/70 no significa limpio: significa **no detectado**. Complementa con sandbox y
   analisis dinamico.
5. Registra: hash, fecha, motores, veredicto y razon.

## Checklist de auditoria (entregable)
```
[ ] Antivirus activo y con proteccion en tiempo real
[ ] Firmas al dia (<= 72 h) y motor actualizado
[ ] Exclusiones revisadas, justificadas y con fecha de caducidad
[ ] Tamper protection y proteccion de red activas
[ ] Registro de eventos habilitado y con retencion
[ ] Politica de PUA/adware activada
[ ] Ultimo escaneo completo < 30 dias
[ ] Procedimiento documentado ante deteccion (aislar, preservar, escalar)
```

## Errores tipicos
- Dar por buena la proteccion porque el icono esta en verde.
- Subir muestras con datos de clientes a VirusTotal publico.
- Confiar en un unico motor: el antivirus no detecta amenazas dirigidas.
- Excluir `C:\` o el directorio de un servidor web entero para "que vaya rapido".

## Referencias
- Microsoft Defender: https://learn.microsoft.com/defender-endpoint/
- VirusTotal: https://docs.virustotal.com/
- MITRE ATT&CK (evasion): https://attack.mitre.org/tactics/TA0005/