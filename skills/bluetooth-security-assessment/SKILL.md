---
name: bluetooth-security-assessment
description: "Audita dispositivos Bluetooth Low Energy con la librería asyncio bleak de Python: descubre dispositivos cercanos, enumera servicios y características GATT y marca lecturas o escrituras sin cifrar ni autenticar sobre datos sensibles. Actívala con 'audita este dispositivo BLE', 'revisa el emparejamiento del pulsómetro', 'enumerar GATT' o 'dispositivo IoT con Bluetooth inseguro'."
category: seguridad
tags: ["bluetooth", "ble", "gatt", "seguridad-inalambrica", "iot", "auditoria", "emparejamiento"]
---

# Evaluación de seguridad Bluetooth

Auditoría de dispositivos Bluetooth Low Energy (BLE) con la librería bleak de Python. El BLE está en IoT, salud, fitness y hogar inteligente, y muchos dispositivos salen de fábrica con controles débiles o inexistentes. La evaluación busca características GATT sin cifrar, dispositivos que emiten datos sensibles, huellas de modelos vulnerables conocidos y emparejamientos mal configurados.

## Cuándo usar
- Hay que auditar un dispositivo BLE, un pulsómetro, una pulsera o un sensor de hogar.
- Se investiga un incidente que implica comunicaciones inalámbricas de corto alcance.
- Toca hacer pruebas de seguridad programadas sobre dispositivos IoT o médicos.
- Hay que validar de forma práctica los controles de un despliegue BLE.

No es una herramienta de ataque a terceros: úsala solo sobre equipos propios o con autorización por escrito.

## Requisitos
- Python 3.9 o posterior.
- Librería bleak instalada.
- Adaptador Bluetooth compatible con BLE (Bluetooth 4.0 o superior).
- Linux: BlueZ 5.43 o superior con permisos de D-Bus.
- Windows: Windows 10 versión 1709 o superior con soporte Bluetooth.
- macOS: macOS 10.15 o posterior con CoreBluetooth.

Marcos de referencia para el informe: NIST CSF PR.IR-01, DE.CM-01 e ID.AM-03, y técnicas MITRE ATT&CK T1557 y T1040.

## Pasos de la evaluación
1. **Escanear** dispositivos BLE en alcance con `BleakScanner`; captura nombre, dirección MAC, RSSI y UUID de servicios anunciados.
2. **Identificar objetivos**: filtra por patrón de nombre, dirección o señal mínima. Marca los que anuncien nombres por defecto o de modelos vulnerables conocidos.
3. **Conectar y enumerar GATT** con `BleakClient`; recorre todos los servicios y registra UUID, descripción y características contenidas.
4. **Analizar propiedades** de cada característica: lectura, escritura, escritura sin respuesta, notificación e indicación. Marca las que permitan leer o escribir sin autenticación ni cifrado.
5. **Comparar UUID conocidos** contra servicios y características sensibles que deberían exigir cifrado: ritmo cardiaco, presión arterial, información del dispositivo y nivel de batería.
6. **Detectar exposición sin cifrar**: intenta leer características que deberían estar protegidas. Una lectura con éxito sin autenticación indica ausencia de control.
7. **Generar el informe** en JSON estructurado con clasificación de severidad y recomendaciones de remediación.

## Descubrimiento y filtrado
- El escaneo inicial recoge todo lo que anuncia en alcance; no te quedes con el primer dispositivo que aparezca.
- La dirección MAC identifica el equipo, pero puede ser aleatoria en algunos modelos: verifica que el objetivo es el correcto antes de conectar.
- El RSSI orienta sobre la distancia. Filtra por señal mínima para no mezclar equipos lejanos.
- Los nombres por defecto del fabricante son un indicador temprano de configuración descuidada.
- Registra los UUID anunciados: son la pista más útil para saber qué hace el dispositivo antes de conectarse.

## Enumeración de servicios GATT
- Conecta con `BleakClient` y recorre la jerarquía completa: servicio, descripción y características.
- Anota el UUID de cada elemento tal cual aparece; lo usarás para cruzarlo con la lista de servicios sensibles.
- Guarda también las propiedades declaradas de cada característica antes de intentar leer nada.
- Si la conexión se cae al enumerar, documenta en qué servicio ocurrió: puede ser un control defensivo o un fallo de firmware.
- No modifiques nada durante la enumeración; primero se observa, después se prueba.

## Propiedades y UUID sensibles
| Propiedad | Riesgo si no exige autenticación |
|---|---|
| read | Exposición directa de datos sensibles |
| write | Manipulación del estado o la configuración del dispositivo |
| write-without-response | Escritura silenciosa, difícil de auditar |
| notify | Fuga continua de datos hacia quien esté suscrito |
| indicate | Igual que notify, con confirmación |

Servicios que deberían exigir cifrado: ritmo cardiaco, presión arterial, información del dispositivo y nivel de batería.

## Detección de exposición sin cifrar
- Comprueba si esas características se pueden leer sin emparejar ni autenticar.
- Una lectura correcta de datos sensibles sin credenciales es el hallazgo más importante del análisis.
- Distingue entre dato público por diseño y dato que simplemente quedó expuesto.
- Documenta el valor leído solo si es necesario para la prueba; evita volcar datos personales en el informe.

## Informe y puntuación
Formato de salida esperado:

```json
{
  "assessment_type": "ble_security_audit",
  "target_device": {
    "name": "SmartBand-XR",
    "address": "AA:BB:CC:DD:EE:FF",
    "rssi": -42
  },
  "services_found": 5,
  "characteristics_found": 18,
  "findings": [
    {
      "severity": "high",
      "finding": "Heart Rate Measurement readable without encryption",
      "uuid": "00002a37-0000-1000-8000-00805f9b34fb",
      "properties": ["read", "notify"],
      "remediation": "Enable encryption requirement on characteristic"
    }
  ],
  "risk_score": 7.5
}
```

- Cada hallazgo lleva severidad, descripción, UUID, propiedades observadas y remediación concreta.
- La puntuación de riesgo resume el conjunto; no sustituye al detalle.
- Cierra con qué se comprobó, qué no se pudo comprobar y con qué condiciones.

## Errores típicos
- Auditar dispositivos de terceros sin autorización.
- Quedarse con el primer dispositivo escaneado y no confirmar el objetivo.
- Confundir nombre anunciado con modelo real del dispositivo.
- Enumerar GATT y no registrar los UUID, imposibilitando el cruce posterior.
- Marcar como hallazgo cualquier característica legible sin distinguir si es pública por diseño.
- Intentar escrituras antes de documentar las propiedades declaradas.
- Volcar datos de salud reales en el informe sin necesidad.
- Omitir la remediación y dejar el hallazgo sin acción.
- Ignorar que la MAC puede ser aleatoria y atribuir el hallazgo al equipo equivocado.
- Concluir «seguro» sin haber probado la lectura de las características sensibles.

## Checklist antes de entregar
1. ¿Existe autorización para auditar el dispositivo?
2. ¿Están registradas las versiones de Python y bleak usadas?
3. ¿Se capturaron nombre, dirección, RSSI y UUID anunciados del objetivo?
4. ¿Se enumeraron todos los servicios y características GATT?
5. ¿Están documentadas las propiedades declaradas de cada característica?
6. ¿Se cruzaron los UUID con la lista de servicios sensibles?
7. ¿Se probó la lectura sin autenticación de las características protegidas?
8. ¿Cada hallazgo tiene severidad y remediación?
9. ¿El informe está en JSON y sigue el esquema acordado?
10. ¿Se evitó incluir datos personales innecesarios?
11. ¿Se indican las limitaciones y lo que no se pudo comprobar?
12. ¿Se referenciaron los controles NIST y las técnicas MITRE aplicables?

## Continuar el trabajo
- `ciberseguridad`: como marco general de la evaluación.
- `threat-hunting`: si el hallazgo BLE forma parte de una investigación mayor.
- `forense-digital`: cuando hay que preservar evidencia del dispositivo auditado.
- `seguridad-estandares`: para alinear el informe con las políticas de la organización.
- `auditoria-web-seguridad`: si el dispositivo se gestiona desde una interfaz web.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `bluetooth-security-assessment` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/performing-bluetooth-security-assessment/SKILL.md
