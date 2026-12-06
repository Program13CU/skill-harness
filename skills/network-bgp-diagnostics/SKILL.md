---
name: network-bgp-diagnostics
description: "Diagnóstico de sesiones BGP con recogida de evidencia de solo lectura: estado del vecino, motivo del último reinicio, intercambio de prefijos, política de rutas, expresiones de rutas AS y parseo del resumen BGP, separando lo que se puede mirar en caliente de lo que exige ventana de cambio. Actívala con 'el vecino BGP está caído', 'la sesión hace flap', 'faltan prefijos', 'revisa la política de rutas' o 'por qué no llega esta ruta'."
category: infraestructura
tags: ["bgp", "redes", "diagnostico", "enrutamiento", "evidencia", "cisco", "automatizacion"]
---

# Diagnóstico de BGP

## Cuándo usar

- Un vecino BGP está en Idle, Connect, Active, OpenSent u OpenConfirm.
- La sesión está Established pero faltan prefijos que deberían llegar.
- Sospechas de un route-map, prefix-list, límite de prefijos máximos o política de rutas AS filtrando.
- Necesitas evidencia de antes y después de un cambio de BGP.
- Estás revisando automatización que parsea la salida de `show bgp summary`.
- Si el problema es de interfaz o de validación de configuración, no es esta skill.

## Flujo de triaje de solo lectura

Por defecto, este trabajo es recogida de evidencia sin tocar nada. La política y los reinicios van en una ventana de cambio revisada.

1. Identifica el vecino exacto, la familia de direcciones, la VRF y los ASN local y remoto.
2. Captura el estado resumido y el motivo del último reinicio.
3. Demuestra alcanzabilidad hacia la dirección origen del peer.
4. Revisa las referencias de política de rutas antes de suponer un fallo de transporte.
5. Compara rutas anunciadas, recibidas e instaladas donde la plataforma lo permita.

```text
show bgp summary
show bgp neighbors <peer>
show ip route <peer>
show tcp brief | include <peer>|:179
show logging | include BGP|<peer>
show running-config | section router bgp
show ip prefix-list
show route-map
```

Usa los comandos de familia de direcciones propios de la plataforma cuando haya VRF, IPv6, VPNv4 o EVPN. No des por hecho unicast IPv4 global.

## Interpretación de estados

| Estado | Qué comprobar primero |
|---|---|
| Established con contador de prefijos | El intercambio va; mira política y selección de tabla |
| Established con cero prefijos | Política de entrada, máximo de prefijos, rutas anunciadas y AFI/SAFI |
| Active | La sesión TCP no se completa: enrutamiento, origen, ACL y alcance del peer |
| Connect | Conexión TCP en curso: camino y listener remoto |
| OpenSent / OpenConfirm | El TCP funciona: ASN, autenticación, temporizadores, capacidades y logs |
| Idle | Vecino deshabilitado, falta configuración, bloqueo por política o temporizador de espera |

## Comprobaciones de transporte

```text
ping <peer> source <local-source>
traceroute <peer> source <local-source>
show ip route <peer>
show bgp neighbors <peer> | include BGP state|Last reset|Local host|Foreign host
```

- Si el peer se anuncia desde una loopback, confirma que hay ruta en ambos sentidos y que la configuración usa el update-source esperado.
- No desactives ACL ni política de cortafuegos como atajo de diagnóstico: lee primero contadores, logs y estado del camino.
- Un `Active` no significa automáticamente que el otro extremo esté caído.

## Política de rutas y rutas AS

```text
show bgp neighbors <peer> advertised-routes
show bgp neighbors <peer> routes
show ip prefix-list <name>
show route-map <name>
show bgp <prefix>
show bgp regexp _65001_
show bgp regexp ^65001$
```

- Algunas plataformas necesitan configuración extra para ofrecer `received-routes`; no la añadas durante el incidente salvo que el operador lo apruebe.
- `_65001_` casa el AS 65001 como token; un `65001` suelto puede casar ASN más largos o texto sin relación.
- Que `received-routes` no exista no demuestra que no llegaran rutas.

## Patrón de parser

```python
import re
from typing import Any

BGP_SUMMARY_RE = re.compile(
    r"^(?P<neighbor>\d{1,3}(?:\.\d{1,3}){3})\s+"
    r"(?P<version>\d+)\s+"
    r"(?P<remote_as>\d+)\s+"
    r"(?P<msg_rcvd>\d+)\s+"
    r"(?P<msg_sent>\d+)\s+"
    r"(?P<table_version>\d+)\s+"
    r"(?P<input_queue>\d+)\s+"
    r"(?P<output_queue>\d+)\s+"
    r"(?P<uptime>\S+)\s+"
    r"(?P<state_or_prefixes>\S+)$",
    re.M,
)

def parse_bgp_summary(raw: str) -> list[dict[str, Any]]:
    rows = []
    for match in BGP_SUMMARY_RE.finditer(raw):
        state_or_prefixes = match.group("state_or_prefixes")
        if state_or_prefixes.isdigit():
            state, prefixes = "Established", int(state_or_prefixes)
        else:
            state, prefixes = state_or_prefixes, None
        rows.append({
            "neighbor": match.group("neighbor"),
            "remote_as": int(match.group("remote_as")),
            "state": state,
            "prefixes_received": prefixes,
            "uptime": match.group("uptime"),
        })
    return rows
```

Prefiere salida estructurada cuando exista, pero guarda también el texto crudo junto al registro del incidente: los formatos de resumen cambian por plataforma y familia de direcciones.

## Solo en ventana de cambio

Nunca propongas estas acciones como diagnóstico automático:

- Limpiar una sesión BGP.
- Cambiar autenticación, temporizadores, update-source, route-maps o prefix-lists del vecino.
- Habilitar almacenamiento adicional de rutas recibidas.
- Relajar cortafuegos, ACL o política de plano de control.

Si se aprueba un reinicio, usa la opción menos disruptiva de refresco de rutas o soft-reset que soporte la plataforma y documenta por qué es seguro.

## Errores típicos

- Suponer que `Active` siempre significa que el lado remoto está caído.
- Ignorar diferencias de VRF, familia de direcciones o update-source.
- Usar expresiones de ruta AS sin límites de token y casar ASN que no tocan.
- Reiniciar el peer antes de leer el motivo del último reinicio y los logs.
- Tomar la ausencia de `received-routes` como prueba de que no llegaron rutas.
- Comparar contadores sin fijarse en la versión de tabla ni en la cola de entrada.
- Desactivar ACL o firewall «para ver si es eso».
- Diagnosticar sobre la familia IPv4 global cuando la sesión es VPNv4 o EVPN.
- Cambiar política durante el incidente y perder la evidencia de antes.
- Dar por válido un parser que solo entiende el formato de un fabricante.

## Checklist antes de entregar

1. ¿Están anotados vecino, familia de direcciones, VRF y ambos ASN?
2. ¿Se capturó el motivo del último reinicio y el log asociado?
3. ¿Se demostró alcanzabilidad desde el origen local correcto?
4. ¿Se revisaron prefix-list y route-map antes de culpar al transporte?
5. ¿Se compararon rutas anunciadas, recibidas e instaladas?
6. ¿La expresión de ruta AS usa límites de token?
7. ¿Se guardó la salida cruda junto al parser y su resultado?
8. ¿El parser contempla Established con cero prefijos?
9. ¿Se separó claramente lo leído de lo cambiado?
10. ¿Cualquier reinicio propuesto es el menos disruptivo y está justificado?
11. ¿Quedó evidencia de antes y después para el cambio?
12. ¿Se descartó que el problema sea de interfaz o de configuración general?

## Continuar el trabajo

- **automatizacion-redes** para llevar la recogida de evidencia a scripts y plantillas.
- **devsecops** si el cambio debe pasar por pipeline con revisión.
- **vps-ubuntu** cuando el peer o el colector corren en Linux.
- **seguridad-estandares** para revisar ACL y política de plano de control.
- **terraform-infraestructura** si la configuración de red se gestiona como código.
- **kubernetes-operacion** cuando el enrutamiento afecta a clústeres y sus redes.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `network-bgp-diagnostics` del repositorio
**affaan-m/everything-claude-code** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/everything-claude-code/HEAD/skills/network-bgp-diagnostics/SKILL.md