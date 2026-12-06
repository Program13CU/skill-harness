---
name: power-grid-cybersecurity-assessment
description: "Evaluación de ciberseguridad de infraestructura de red eléctrica (generación, subestaciones de transmisión, distribución y centros de control EMS) con verificación de cumplimiento NERC CIP, análisis de los protocolos de subestación IEC 61850 GOOSE y MMS, seguridad de las redes de sinicrofasores (PMU) y controles frente a amenazas tipo Industroyer o CrashOverride. Úsala cuando pidas 'evaluación NERC CIP', 'revisión de seguridad de subestaciones', 'auditoría del SCADA/EMS' o 'seguridad de la red de PMU'."
category: seguridad
tags: ["ot", "ics", "scada", "nerc-cip", "iec-61850", "subestaciones", "red-electrica", "sinicrofasores"]
---

# Evaluación de ciberseguridad de la red eléctrica

## Cuándo usar

- Evaluaciones periódicas de instalaciones de la red eléctrica según los requisitos NERC CIP.
- Revisión de sistemas de automatización de subestaciones con IEC 61850 GOOSE y MMS.
- Evaluación de la seguridad de un Energy Management System (EMS) o de un centro de control SCADA.
- Análisis de redes de sinicrofasores (PMU) y sistemas de monitorización de área amplia.
- Preparación de auditorías de cumplimiento de la entidad regional o de revisiones internas.

No la uses para sistemas no BES por debajo de los umbrales de registro NERC, ni para evaluaciones OT genéricas sin particularidades de red eléctrica, ni para la seguridad física de instalaciones de generación sin alcance ciber. Para una auditoría defensiva de aplicación o de API, pasa a `auditoria-web-seguridad` o `seguridad-apis`.

## Prerrequisitos

- Entender la arquitectura de la red eléctrica: generación, transmisión y distribución.
- Conocer los estándares NERC CIP y la categorización de los BES Cyber Systems.
- Conocer los protocolos del sector: IEC 61850, IEC 60870-5-104, DNP3 e ICCP/TASE.2.
- Disponer de monitorización pasiva para analizar el tráfico de la subestación.
- Tener acceso a la documentación de arquitectura y a los diagramas de red del EMS/SCADA.

## Paso 1: mapa de la arquitectura cibernética

```yaml
facility_type: "Regional Transmission Organization Control Center"
ems_systems:
  primary_ems:
    vendor: "GE Grid Solutions"
    product: "EMS/SCADA (formerly XA/21)"
    functions: [state estimation, AGC, economic dispatch, contingency analysis]
    protocols: ["ICCP/TASE.2", "DNP3", "IEC 60870-5-104"]
  backup_control_center:
    sync_method: "Real-time database mirroring"
    switchover_time: "< 5 minutes"
substation_automation:
  count: 145
  rtu:   {vendor: ABB, product: RTU560, protocol: "DNP3 over TCP/IP", count: 85}
  rtac:  {vendor: SEL, product: SEL-3530 RTAC, protocol: "IEC 61850 MMS + GOOSE", count: 40}
  sicam: {vendor: Siemens, product: SICAM A8000, protocol: "IEC 60870-5-104", count: 20}
  communications: {primary: "MPLS WAN", backup: "Licensed microwave radio", last_mile: "Fiber optic"}
synchrophasor_network:
  pmu_count: 75
  pdc: "GE PDC (Phasor Data Concentrator)"
  communication: "IEEE C37.118.2 over dedicated network"
  data_rate: "30-60 samples per second"
```

Documenta todas las funciones que sostienen la operación: EMS, SCADA, automatización de subestación y comunicaciones.

## Paso 2: seguridad de la automatización de subestación

Cada hallazgo se registra con severidad, sistema afectado, referencia NERC CIP, referencia IEC 62351 y remediación.

| Hallazgo | Severidad | NERC CIP | IEC 62351 |
|---|---|---|---|
| Mensajes GOOSE sin autenticación | crítica | CIP-005-7 R1.5 (ESP) | IEC 62351-6 |
| Conexiones MMS sin autenticación de cliente | alta | CIP-007-6 R5 | IEC 62351-4 |
| Bus de estación plano, sin segmentación | alta | CIP-005-7 R1 | IEC 62351-10 |
| Acceso remoto directo del proveedor sin MFA | crítica | CIP-005-7 R2 | IEC 62351-8 |

- GOOSE sin autenticar permite inyectar órdenes falsas de disparo o cierre sobre los interruptores desde el bus de estación. Remediación: firmas digitales IEC 62351-6 y, como medida provisional, aislamiento por VLAN.
- MMS sin autenticación deja que cualquier equipo del bus lea y escriba la configuración del IED y opere interruptores. Remediación: TLS según IEC 62351-4.
- El acceso de proveedores debe pasar por un servidor de salto corporativo con MFA y grabación de sesión (CIP-005-7 R2.4).

```python
@dataclass
class SubstationFinding:
    finding_id: str
    severity: str
    category: str
    title: str
    description: str
    affected_systems: list
    nerc_cip_ref: str
    iec_62351_ref: str
    remediation: str
```

El informe se agrupa por severidad (crítica, alta, media, baja) y cada entrada lleva su referencia normativa y su remediación.

## Conceptos clave

| Término | Definición |
|---|---|
| IEC 61850 | estándar de comunicación en subestaciones: GOOSE para señalización de protección y MMS para datos SCADA |
| GOOSE | protocolo multicast de eventos para protección entre IED, con tiempos de disparo inferiores a 4 ms |
| MMS | protocolo cliente/servidor para leer y escribir datos de IED y operar interruptores |
| IEC 62351 | serie de seguridad para protocolos de potencia: autenticación y cifrado en IEC 61850, DNP3 e IEC 104 |
| ICCP/TASE.2 | intercambio de datos entre centros de control de distintas empresas eléctricas |
| Sinicrofasor (PMU) | medida fasorial sincronizada en el tiempo, a 30-60 muestras por segundo, para monitorización de área amplia |

## Herramientas y sistemas

- Dragos Platform: plataforma OT con inteligencia de grupos que atacan la red eléctrica (ELECTRUM, KAMACITE).
- SEL-3620 Ethernet Security Gateway: cifrado, control de acceso y detección de intrusiones en subestación.
- GRIDsure: marco de evaluación de ciberseguridad de red eléctrica del Idaho National Laboratory.
- Wireshark con disector IEC 61850: análisis de tráfico GOOSE y MMS en subestaciones.

## Formato de salida

```text
Power Grid Cybersecurity Assessment Report
=============================================
Facility: [Name and Type]
NERC Registration: [Entity ID]
BES Impact Rating: [High/Medium/Low]

SUBSTATION FINDINGS: [N]
EMS/SCADA FINDINGS: [N]
COMMUNICATION FINDINGS: [N]

NERC CIP COMPLIANCE:
  CIP-002: [Status]
  CIP-005: [Status]
  CIP-007: [Status]
```

## Errores típicos

- Evaluar sistemas por debajo del umbral de registro NERC como si fueran BES.
- Dar por buena la segmentación del bus de estación sin comprobarla en el tráfico real.
- Analizar GOOSE o MMS sin captura pasiva y fiarse del diagrama de red.
- Dejar el acceso remoto de proveedores fuera del alcance de la evaluación.
- Omitir la red de sinicrofasores porque no participa en el control directo.
- Citar requisitos NERC CIP sin la revisión ni el apartado concreto.
- Confundir la severidad técnica con el incumplimiento normativo: son ejes distintos.
- Entregar hallazgos sin remediación asociada.

## Checklist antes de entregar

1. ¿Está declarado el tipo de instalación y la categoría BES?
2. ¿Se inventariaron EMS, SCADA, automatización de subestación y comunicaciones?
3. ¿Se revisó GOOSE, MMS, segmentación del bus y acceso remoto?
4. ¿Cada hallazgo lleva severidad, sistema afectado, referencia NERC CIP y remediación?
5. ¿Consta la referencia IEC 62351 correspondiente cuando aplica?
6. ¿Se evaluó la red de PMU y su sincronización temporal?
7. ¿El informe separa hallazgos de subestación, de EMS/SCADA y de comunicaciones?
8. ¿Se incluye el estado por requisito CIP-002, CIP-005 y CIP-007?
9. ¿Se verificaron los datos de arquitectura con capturas y no solo con documentación?
10. ¿Se derivó a otra skill si el encargo era OT genérico o seguridad de aplicación?

## Continuar el trabajo

- `ciberseguridad` como marco general de trabajo defensivo.
- `threat-hunting` para convertir los hallazgos en detecciones activas.
- `forense-digital` para investigar un incidente en la red de control.
- `electricidad-instalaciones` para la parte eléctrica de la instalación.
- `devsecops` para llevar controles equivalentes al ciclo de desarrollo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `power-grid-cybersecurity-assessment` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/performing-power-grid-cybersecurity-assessment/SKILL.md
