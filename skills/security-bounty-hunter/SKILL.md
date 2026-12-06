---
name: security-bounty-hunter
description: "Caza de vulnerabilidades explotables y reportables en un repositorio, con sesgo hacia rutas alcanzables de forma remota y controladas por el usuario: patrones que califican (SSRF, bypass de autenticación, deserialización remota, inyección SQL o de comandos, path traversal, XSS auto-disparado), ruido que se descarta, flujo de triaje, estructura del informe y puerta de calidad antes de enviarlo a Huntr, HackerOne o similar. Úsala cuando pidas 'busca vulnerabilidades reportables', 'esto paga bounty', 'prepara el informe para HackerOne' o 'haz triaje de los hallazgos del escáner'."
category: seguridad
tags: ["bug-bounty", "vulnerabilidades", "divulgacion", "cwe", "triaje", "explotacion", "informe", "poc"]
---

# Caza de vulnerabilidades para bounty

## Cuándo usar

- Rastrear un repositorio en busca de vulnerabilidades explotables.
- Preparar un envío a Huntr, HackerOne o una plataforma equivalente.
- Hacer triaje cuando la pregunta es "¿esto se paga?" y no "¿esto es inseguro en teoría?".
- Frases que la activan: "busca algo reportable", "¿esto paga bounty?", "prepara el informe", "triaje de hallazgos".

Esta skill no es una revisión de buenas prácticas ni un informe de postura: es descubrimiento de vulnerabilidades para divulgación responsable. Si el encargo es auditar código propio o revisar la seguridad de una API, pasa a `auditoria-de-codigo`, `auditoria-web-seguridad` o `seguridad-apis`.

## Sesgo de trabajo

Prioriza rutas de ataque alcanzables de forma remota y con entrada controlada por el usuario, y descarta sin contemplaciones los patrones que las plataformas rechazan como informativos o fuera de alcance. Un hallazgo local que no llega desde la red no se convierte en informe.

## Patrones que califican

| Patrón | CWE | Impacto típico |
|---|---|---|
| SSRF por URL controlada por el usuario | CWE-918 | acceso a red interna, robo de metadatos de nube |
| Bypass de autenticación en middleware o guardas de API | CWE-287 | acceso no autorizado a cuentas o datos |
| Deserialización remota o subida que llega a ejecución | CWE-502 | ejecución de código |
| Inyección SQL en endpoints alcanzables | CWE-89 | exfiltración, bypass de autenticación, borrado |
| Inyección de comandos en manejadores de peticiones | CWE-78 | ejecución de código |
| Path traversal en rutas que sirven ficheros | CWE-22 | lectura o escritura arbitraria de ficheros |
| XSS que se dispara solo | CWE-79 | robo de sesión, compromiso de administración |

## Ruido que se descarta

Salvo que el programa diga lo contrario, no persigas:

- Deserialización local sin ruta remota.
- `eval` o `exec` en herramientas de línea de comandos.
- Uso de shell sobre comandos totalmente fijos.
- Ausencia de cabeceras de seguridad por sí sola.
- Quejas genéricas de rate limiting sin impacto explotable.
- Self-XSS que exige pegar código a mano.
- Inyección en CI/CD fuera del alcance del programa.
- Código de demostración, ejemplo o solo de pruebas.

## Flujo de trabajo

1. Revisa primero el alcance: reglas del programa, SECURITY.md, canal de divulgación y exclusiones.
2. Localiza las entradas reales: manejadores HTTP, subidas, tareas en segundo plano, webhooks, parsers y endpoints de integración.
3. Pasa herramientas estáticas si ayudan, pero trátalas solo como entrada de triaje.
4. Lee el camino de código completo, de entrada a sumidero.
5. Demuestra que el control del usuario llega a un sumidero con impacto.
6. Confirma explotabilidad con la prueba de concepto más pequeña y segura posible.
7. Comprueba si ya existe un informe duplicado antes de redactar.

## Triaje con herramientas estáticas

```bash
semgrep --config=auto --severity=ERROR --severity=WARNING --json
```

Filtra a mano la salida:

- Fuera pruebas, demos, fixtures y código de terceros vendido en el repositorio.
- Fuera rutas locales o no alcanzables.
- Dentro solo lo que tenga una ruta de red o controlada por el usuario.
- Cada hallazgo que sobreviva se lee entero antes de valorarlo.

## Estructura del informe

```markdown
## Description
[Que es la vulnerabilidad y por que importa]

## Vulnerable Code
[Ruta del fichero, rango de lineas y fragmento minimo]

## Proof of Concept
[Peticion o script minimo que funciona]

## Impact
[Que consigue el atacante]

## Affected Version
[Version, commit o despliegue probado]
```

## Puerta de calidad

Antes de enviar:

- El camino de código es alcanzable desde un usuario o desde el límite de red.
- La entrada está realmente controlada por el usuario.
- El sumidero tiene impacto y es explotable.
- La prueba de concepto funciona.
- El problema no está ya cubierto por un aviso, un CVE o un ticket abierto.
- El objetivo está dentro del alcance del programa.

## Errores típicos

- Reportar un hallazgo del escáner sin haber leído el código.
- Confundir una función peligrosa con una vulnerabilidad explotable.
- Enviar un informe sin prueba de concepto reproducible.
- Presentar como impacto algo que el atacante ya podría hacer de todos modos.
- Ignorar el alcance del programa y perder el tiempo con objetivos excluidos.
- Duplicar un informe ya enviado.
- Incluir en el informe datos reales de terceros obtenidos durante la prueba.
- Exagerar la severidad y perder credibilidad ante el triaje.

## Checklist antes de entregar

1. ¿Se leyó el alcance y las exclusiones del programa?
2. ¿La entrada es controlable por el usuario y llega desde la red?
3. ¿Se siguió el camino completo hasta el sumidero, no solo hasta la función sospechosa?
4. ¿El hallazgo corresponde a un patrón que las plataformas aceptan?
5. ¿La prueba de concepto es mínima, segura y reproducible?
6. ¿Consta la versión, el commit o el despliegue probado?
7. ¿Se comprobó que no existe aviso, CVE o ticket previo?
8. ¿El impacto está descrito sin inflarlo?
9. ¿El informe respeta el canal de divulgación y los plazos del programa?
10. ¿Se derivó a otra skill si el encargo era una auditoría defensiva?

## Continuar el trabajo

- `auditoria-web-seguridad` para la revisión defensiva de una aplicación web.
- `seguridad-apis` cuando el objetivo es una API y sus controles.
- `auditoria-de-codigo` para la revisión sistemática del propio código.
- `threat-hunting` y `forense-digital` para el lado de detección e investigación.
- `ciberseguridad` como marco general de trabajo.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `security-bounty-hunter-1783631355242` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/security-bounty-hunter/SKILL.md
