---
name: aws-security-auditing-with-scoutsuite
description: "Audita la postura de seguridad de una cuenta AWS con ScoutSuite: enumera recursos por servicio con credenciales de solo lectura, detecta malas configuraciones y genera un informe HTML interactivo por severidad. Actívala con 'audita esta cuenta de AWS', 'revisa la postura de seguridad en AWS', 'enumera recursos con ScoutSuite' o antes de una revisión de cumplimiento."
category: seguridad
tags: ["aws", "scoutsuite", "cloud", "auditoria", "malas-configuraciones", "cspm"]
---

# Auditoría de seguridad en AWS con ScoutSuite

ScoutSuite es la herramienta open source de NCC Group para auditar nubes. Es
agentless: consulta las API de AWS, recopila la configuración de todos los
servicios, guarda los resultados en local y genera un informe HTML interactivo
que resalta las zonas de riesgo según cómo están configurados, expuestos y
monitorizados los recursos.

## Cuándo usar

- Auditoría de seguridad de una cuenta AWS completa o de parte de sus servicios.
- Revisión de cumplimiento previa a una certificación o a una entrega a cliente.
- Comprobación de la postura tras un cambio grande de infraestructura.
- Escaneo recurrente programado para vigilar la deriva de configuración.

Si el objetivo es escanear imágenes de contenedor, usa `devsecops`; si es
endurecer un clúster de Kubernetes, `kubernetes-operacion`; si es respuesta a
incidente, `forense-digital`.

## Requisitos previos

- Python 3.6 o superior, con `pip` para instalar ScoutSuite.
- AWS CLI configurada con credenciales IAM válidas.
- Permisos de solo lectura en los servicios objetivo; se recomienda la política
  gestionada `SecurityAudit` junto a `ViewOnlyAccess`.
- Acceso de red a los endpoints de la API de AWS.

## Instalación y credenciales

```bash
pip install scoutsuite
scout --version
aws configure
export AWS_ACCESS_KEY_ID=<your-key>
export AWS_SECRET_ACCESS_KEY=<your-secret>
export AWS_DEFAULT_REGION=us-east-1
```

Para cobertura completa puede hacer falta una política propia, además de las
gestionadas:

```json
{
  "Version": "2012-10-17",
  "Statement": [{ "Effect": "Allow", "Resource": "*", "Action": [
    "acm:Describe*", "acm:List*", "cloudformation:Describe*", "cloudformation:Get*", "cloudformation:List*",
    "cloudtrail:Describe*", "cloudtrail:Get*", "cloudtrail:List*", "cloudwatch:Describe*", "cloudwatch:Get*", "cloudwatch:List*",
    "config:Describe*", "config:Get*", "config:List*", "dynamodb:Describe*", "dynamodb:List*", "ec2:Describe*", "ec2:Get*",
    "elasticloadbalancing:Describe*", "iam:Generate*", "iam:Get*", "iam:List*", "iam:Simulate*", "kms:Describe*", "kms:Get*", "kms:List*",
    "lambda:Get*", "lambda:List*", "logs:Describe*", "logs:Get*", "rds:Describe*", "rds:List*", "redshift:Describe*",
    "route53:Get*", "route53:List*", "s3:Get*", "s3:List*", "ses:Get*", "ses:List*", "sns:Get*", "sns:List*",
    "sqs:Get*", "sqs:List*", "ssm:Describe*", "ssm:Get*", "ssm:List*"
  ]}]
}
```

## Ejecutar el escaneo

```bash
scout aws                                              # cuenta completa
scout aws --services s3 iam ec2 rds                    # solo servicios concretos
scout aws --regions us-east-1 us-west-2 eu-west-1      # solo regiones concretas
scout aws --profile target-account-profile             # rol asumido, otra cuenta
scout aws --skip iam ec2                               # excluir servicios
scout aws --report-dir /tmp/scoutsuite-reports/        # directorio de salida
```

## Analizar el informe

El informe HTML se guarda en local y trae cuatro bloques: panel por severidad
(danger, warning, good), hallazgos agrupados por servicio, comprobaciones basadas
en reglas e inventario completo de recursos enumerados.

| Servicio | Comprobaciones críticas |
|---|---|
| IAM | MFA de la cuenta raíz, política de contraseñas, credenciales sin usar, políticas excesivas. |
| S3 | Cubos públicos, sin cifrado, sin versionado, sin registro. |
| EC2 | Grupos de seguridad con 0.0.0.0/0, volúmenes EBS sin cifrar, IP públicas. |
| RDS | Accesibilidad pública, bases sin cifrar, retención de copias. |
| CloudTrail | Registro desactivado, validación de ficheros de log, multi-región desactivado. |
| Lambda | Acceso público, secretos en variables de entorno, configuración de VPC. |

### Severidades

- **Danger (rojo)**: fallo crítico que exige corrección inmediata; por ejemplo,
  un cubo S3 con escritura pública.
- **Warning (naranja)**: riesgo moderado que debe atenderse; por ejemplo, claves
  de acceso IAM sin usar.
- **Good (verde)**: buena práctica correctamente configurada.

### Hallazgos de alto riesgo frecuentes

1. Cuenta raíz de IAM sin MFA.
2. Política de cubo S3 con `Principal` a `*`, es decir, acceso público.
3. Grupo de seguridad con entrada irrestricta en el puerto 22 desde 0.0.0.0/0.
4. CloudTrail no activo en todas las regiones: huecos de auditoría sin monitorizar.
5. Instancia RDS accesible desde internet.

## Remediación y CI/CD

1. Ejecuta el escaneo para fijar la línea base.
2. Exporta los hallazgos y prioriza por severidad.
3. Abre tickets de remediación para lo marcado como danger y warning.
4. Aplica las correcciones: grupos de seguridad, cifrado, restricciones de acceso.
5. Repite el escaneo para verificar que el hallazgo desapareció.
6. Programa escaneos periódicos, semanales o tras cada cambio de infraestructura.

```bash
scout aws --services s3 iam ec2 --no-browser --report-dir ./scout-report/

python -c "
import json
r = json.load(open('./scout-report/scoutsuite-results/scoutsuite_results.json'))
for svc in r.get('services', {}):
    for fid, f in r['services'][svc].get('findings', {}).items():
        if f.get('flagged_items', 0) > 0 and f.get('level') == 'danger':
            print('CRITICAL: %s' % fid)
"
```

## Alcance multi-nube

```bash
scout azure --cli
scout gcp --user-account
scout aws --profile production
```

Referencias de apoyo: repositorio de ScoutSuite, CIS AWS Foundations Benchmark y
el pilar de seguridad del AWS Well-Architected Framework.

## Errores típicos

- Usar credenciales de administrador cuando bastan las de solo lectura.
- Ejecutar el escaneo sin `--report-dir` y perder la traza de dónde quedó el informe.
- Interpretar "sin hallazgos" como "todo bien" sin revisar qué servicios no se escanearon.
- Arreglar el hallazgo sin volver a escanear para confirmarlo.
- Dejar pasar los warning porque no son rojos: suelen ser la puerta de entrada.
- Escanear una sola región y creer que la cuenta está cubierta.
- Volcar el informe HTML en un repositorio con datos sensibles de la cuenta.
- Remediar desde el mismo rol auditor, que no tiene permisos de escritura.

## Checklist antes de entregar

1. ¿El rol usado tiene permisos de solo lectura y está documentado?
2. ¿Están definidos el alcance de servicios, regiones y cuentas del escaneo?
3. ¿Se guardó el informe en un directorio conocido y versionado aparte?
4. ¿Se listaron los servicios que quedaron fuera por falta de permisos?
5. ¿Están clasificados todos los hallazgos por severidad?
6. ¿Los hallazgos danger tienen ticket y responsable?
7. ¿Se repitió el escaneo y los hallazgos corregidos ya no aparecen?
8. ¿Está programado el siguiente escaneo?
9. ¿El informe no expone identificadores sensibles fuera del equipo autorizado?
10. ¿Queda registrada la fecha, la versión de ScoutSuite y el alcance en el informe?

## Continuar el trabajo

- `devsecops` para llevar los escaneos de configuración al pipeline.
- `ciberseguridad` para el marco general de controles y amenazas.
- `threat-hunting` si hay sospecha de actividad y no solo de mala configuración.
- `terraform-infraestructura` para corregir la infraestructura desde el código.
- `forense-digital` si el hallazgo apunta a un compromiso ya en curso.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `aws-security-auditing-with-scoutsuite` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/performing-aws-account-enumeration-with-scout-suite/SKILL.md
