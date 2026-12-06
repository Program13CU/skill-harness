---
name: container-security-scanning-with-trivy
description: "Escanea con Trivy imágenes de contenedor, sistemas de ficheros, repositorios Git y clústeres de Kubernetes: vulnerabilidades de sistema y dependencias, malas configuraciones de infraestructura como código, secretos expuestos y licencias, con SBOM en CycloneDX o SPDX. Úsala cuando pidan 'integra Trivy en el pipeline', 'genera el SBOM de la imagen', 'escanea los manifiestos' o 'despliega el operador de Trivy'."
category: seguridad
tags: ["trivy", "contenedores", "vulnerabilidades", "sbom", "kubernetes", "devsecops", "cadena-de-suministro"]
---

# Escaneo de seguridad de contenedores con Trivy

Trivy es el escáner de código abierto de Aqua Security que cubre vulnerabilidades de paquetes del sistema y de dependencias, malas configuraciones de infraestructura como código, secretos expuestos y licencias. Sirve en local y como puerta del pipeline, y genera SBOM para la cadena de suministro.

## Cuándo usar
- Integrar Trivy en un pipeline de CI/CD como puerta de calidad.
- Desplegar el operador de Trivy en un clúster de Kubernetes.
- Escanear objetivos que no son imágenes: sistemas de ficheros, repositorios Git, manifiestos y Terraform.
- Generar SBOM en CycloneDX o SPDX para cumplimiento y seguimiento.
- Triar resultados a escala y decidir qué se bloquea.

Si solo hay que escanear una imagen puntual, no montes operador ni SBOM: esta skill está pensada para el escaneo amplio y continuo. Para el endurecimiento del pipeline completo, usa `devsecops`; para el endurecimiento del clúster, `kubernetes-operacion`; para la gestión de los secretos que aparezcan, `secrets-management`.

## Prerrequisitos
- Trivy v0.50 o superior (binario, Docker o Homebrew).
- Acceso al demonio de Docker para escanear imágenes locales.
- Credenciales del registro de contenedores para escanear imágenes remotas.
- Plataforma de CI/CD (GitHub Actions, GitLab CI o Jenkins) para la integración.
- Clúster de Kubernetes solo si vas a desplegar el operador.

## Alcance
| Objetivo | Comando base | Qué encuentra |
|---|---|---|
| Imagen de contenedor | trivy image | Vulnerabilidades de sistema y dependencias, secretos |
| Sistema de ficheros | trivy fs | Dependencias del proyecto, secretos, malas configuraciones |
| Repositorio Git | trivy repo | Lo mismo, sobre el historial remoto |
| Manifiestos e IaC | trivy config | Dockerfile, YAML de Kubernetes, Terraform, Helm |
| Clúster de Kubernetes | trivy k8s | Cargas desplegadas, configuración y cumplimiento |

Detecciones cubiertas: paquetes del sistema operativo, dependencias de lenguaje, malas configuraciones, secretos expuestos y licencias. Salida de inventario: SBOM en CycloneDX y SPDX.

## Escaneo de imágenes
```bash
# Vulnerabilidades y secretos, con umbral de severidad
trivy image --severity HIGH,CRITICAL --ignore-unfixed app:1.2.3

# Como puerta del pipeline: falla con codigo distinto de cero
trivy image --severity HIGH,CRITICAL --ignore-unfixed --exit-code 1 app:1.2.3

# Solo secretos y malas configuraciones
trivy image --scanners secret,misconfig app:1.2.3
```

- `--severity` fija el umbral que te interesa vigilar; `--ignore-unfixed` evita bloqueos por vulnerabilidades sin parche disponible.
- `--exit-code 1` es lo que convierte el escaneo en puerta real del pipeline.
- Escanea la imagen construida, no solo el Dockerfile: la capa base también cuenta.

## Generación de SBOM
```bash
trivy image --format cyclonedx --output sbom.cdx.json app:1.2.3
trivy image --format spdx-json --output sbom.spdx.json app:1.2.3
```

- CycloneDX es el formato más cómodo para herramientas de análisis de composición; SPDX encaja mejor cuando lo exige un contrato o un tercero.
- Guarda el SBOM como artefacto de la compilación: es la referencia para comparar versiones futuras.
- Con el SBOM puedes rastrear una vulnerabilidad nueva contra todo lo desplegado.

## Escaneo de IaC y manifiestos
```bash
trivy config .
trivy fs --scanners vuln,secret,misconfig .
trivy repo https://github.com/org/repo
```

- Cubre Dockerfile, YAML de Kubernetes, Terraform y gráficos de Helm.
- Las comprobaciones integradas siguen referencias tipo CIS: sirven como línea base, no como auditoría completa.
- Escanear el repositorio con trivy repo detecta problemas de configuración antes del despliegue.

## Integración en CI/CD
1. Ejecuta el escaneo en cada compilación y guarda el informe como artefacto.
2. Bloquea la compilación cuando haya vulnerabilidades críticas o altas según el umbral acordado.
3. Publica en formato SARIF para que GitHub Advanced Security muestre los hallazgos en el propio repositorio.
4. Genera XML de JUnit cuando el panel de pruebas deba reflejar los hallazgos.

```bash
trivy image --format sarif --output trivy.sarif app:1.2.3
trivy image --format template --template "@contrib/junit.tpl" --output junit.xml app:1.2.3
```

## Trivy Operator en el clúster
- El operador ejecuta los escaneos dentro del clúster y publica los resultados como recursos de Kubernetes.
- Úsalo cuando haya muchos espacios de nombres o despliegues rotando: el escaneo continuo deja de depender del pipeline.
- Revisa los informes con la misma política de severidad que usas en CI, para no tener dos criterios distintos.

```bash
trivy k8s --report summary cluster
```

## Triaje de resultados
| Campo del informe | Decisión |
|---|---|
| Identificador de la vulnerabilidad | ¿Está en la lista de explotadas conocidas o tiene PoC pública? |
| Severidad y puntuación CVSS | Ordena el trabajo, no decide solo |
| Versión que corrige | Si no existe corrección, aplica `--ignore-unfixed` y documenta la excepción |
| Paquete y ruta afectados | ¿Se usa en tiempo de ejecución o solo en la compilación? |
| Ubicación del secreto | Revoca la credencial; borrar el hallazgo no basta |
| Fichero del hallazgo de configuración | Corrige la plantilla, no el objeto desplegado a mano |

Marco de referencia del original: controles PR.PS-01, PR.IR-01, ID.AM-08 y DE.CM-01 del NIST CSF, y técnicas T1610, T1611, T1609, T1525 y T1195 de MITRE ATT&CK. Úsalos para mapear el escaneo con el modelo de amenazas que ya siga la organización.

## Errores típicos
- Poner el escaneo como informativo y no como puerta del pipeline.
- Bloquear por vulnerabilidades sin corrección disponible y acabar desactivando el escaneo.
- Escanear solo la imagen final y olvidar manifiestos y Terraform.
- Usar etiquetas mutables: el informe deja de ser reproducible.
- Generar el SBOM y no archivarlo como artefacto de la compilación.
- Ignorar los secretos encontrados dentro de la imagen.
- Correr el operador con permisos de clúster más amplios de los necesarios.
- Aplicar dos políticas de severidad distintas, una en CI y otra en el clúster.
- Tratar toda severidad alta como urgente sin mirar si el paquete llega a ejecutarse.
- Copiar el umbral de otro equipo sin acordar antes qué se bloquea.

## Checklist antes de entregar
1. ¿Trivy está en versión 0.50 o superior?
2. ¿El escaneo cubre las imágenes, los manifiestos y el IaC que se despliegan?
3. ¿El umbral de severidad está acordado y escrito?
4. ¿`--ignore-unfixed` se aplica y las excepciones quedan documentadas?
5. ¿La compilación falla de verdad con código distinto de cero?
6. ¿El informe se guarda como artefacto de cada compilación?
7. ¿Hay SBOM en CycloneDX o SPDX y está archivado?
8. ¿Los hallazgos llegan a SARIF o al panel de pruebas correspondiente?
9. ¿Se revisó que los secretos detectados se revocaron, no solo marcados?
10. ¿El operador tiene los permisos mínimos y una política de severidad coherente con CI?
11. ¿Cada excepción tiene responsable y fecha de revisión?

## Continuar el trabajo
- `devsecops` para encadenar el escaneo con el resto del pipeline seguro.
- `kubernetes-operacion` para el endurecimiento del clúster que recibe las cargas.
- `secrets-management` para revocar y rotar lo que el escaneo detecte.
- `auditoria-de-codigo` para revisar el código de la aplicación, no solo su empaquetado.
- `seguridad-estandares` para alinear criterios y severidades con el resto de la organización.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `container-security-scanning-with-trivy` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/performing-container-security-scanning-with-trivy/SKILL.md
