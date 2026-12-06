---
name: cloud-kubernetes-security-hardening
description: "Endurece clústeres de Kubernetes gestionado en EKS, AKS y GKE: aplica Pod Security Standards, identidad de carga de trabajo sin credenciales estáticas, políticas de red, RBAC acotado, admisión de imágenes firmadas y detección en runtime. Actívala con 'endurece el clúster', 'aplica Pod Security Standards' o 'arregla el hallazgo del pentest en Kubernetes'."
category: seguridad
tags: ["kubernetes", "eks", "aks", "gke", "endurecimiento", "pod-security", "rbac", "runtime"]
---

# Endurecimiento de Kubernetes en nube gestionada

Endurecer un clúster gestionado es una secuencia: aislar los pods, quitar las credenciales estáticas, cerrar la red, acotar permisos, controlar qué imágenes entran y vigilar lo que ocurre dentro. Hace falta un clúster en EKS, AKS o GKE con acceso de administrador, kubectl configurado y un plugin de red que soporte políticas (Calico o Cilium).

## Cuándo usar

- Clúster gestionado nuevo en producción con requisitos de seguridad, o endurecer un EKS, AKS o GKE existente tras una auditoría o un pentest.
- Aplicar Pod Security Standards por espacio de nombres para evitar escapes e integrar monitorización de runtime que detecte amenazas en contenedores.
- Eliminar credenciales de nube estáticas dentro de los pods mediante identidad de carga de trabajo.

**No usar** para contenedores que no son Kubernetes (ECS Fargate, Azure Container Instances), para seguridad dentro de la aplicación ni para el pipeline de CI/CD: eso va a `devsecops`.

## Paso 1: Pod Security Standards

Las Pod Security Policies se eliminaron en Kubernetes v1.25; su lugar lo ocupa Pod Security Admission, que se activa con etiquetas por espacio de nombres: restricted en producción, y baseline en staging con audit y warn en restricted.

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: production
  labels:
    pod-security.kubernetes.io/enforce: restricted
    pod-security.kubernetes.io/enforce-version: latest
    pod-security.kubernetes.io/audit: restricted
    pod-security.kubernetes.io/warn: restricted
```

Un pod conforme con el perfil restricted declara, además de límites y peticiones de CPU y memoria:

```yaml
spec:
  automountServiceAccountToken: false
  securityContext: { runAsNonRoot: true, runAsUser: 1000, seccompProfile: { type: RuntimeDefault } }
  containers:
    - { name: app, image: "company/app:v2.1@sha256:abc123...", securityContext: { allowPrivilegeEscalation: false, readOnlyRootFilesystem: true, capabilities: { drop: ["ALL"] } } }
```

## Paso 2: Identidad de carga de trabajo

Sustituye credenciales estáticas en los pods por un vínculo entre la cuenta de servicio de Kubernetes y un rol del proveedor.

```bash
# EKS: IAM Roles for Service Accounts (IRSA)
eksctl create iamserviceaccount --cluster production-cluster --namespace production \
  --name web-app-sa --attach-policy-arn arn:aws:iam::123456789012:policy/WebAppS3ReadOnly --approve
# GKE: Workload Identity
gcloud iam service-accounts add-iam-policy-binding web-app-sa@my-gcp-project.iam.gserviceaccount.com \
  --role roles/storage.objectViewer --member "serviceAccount:my-gcp-project.svc.id.goog[production/web-app-sa]"
kubectl annotate serviceaccount web-app-sa --namespace production iam.gke.io/gcp-service-account=web-app-sa@my-gcp-project.iam.gserviceaccount.com
# AKS: Azure AD Workload Identity
az identity federated-credential create --name web-app-federation --identity-name web-app-identity \
  --resource-group production-rg --subject system:serviceaccount:production:web-app-sa
```

## Paso 3: Políticas de red

Por defecto todos los pods se hablan entre sí: empieza con un deny total y abre solo lo necesario, sin olvidar la salida hacia DNS (sin esa regla el deny de egreso rompe la resolución de nombres y los pods parecen caídos).

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: default-deny-all, namespace: production }
spec: { podSelector: {}, policyTypes: [Ingress, Egress] }
---
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata: { name: allow-web-to-db, namespace: production }
spec:
  podSelector: { matchLabels: { app: web-app } }
  policyTypes: [Egress]
  egress:
    - { to: [{ podSelector: { matchLabels: { app: postgres } } }], ports: [{ protocol: TCP, port: 5432 }] }
    - { to: [{ namespaceSelector: {}, podSelector: { matchLabels: { k8s-app: kube-dns } } }], ports: [{ protocol: UDP, port: 53 }] }
```

## Paso 4: RBAC de mínimo privilegio

Acota los roles a un espacio de nombres y a recursos concretos. Evita ClusterRoleBinding para usuarios no administrativos y no concedas acceso a secretos si no es imprescindible.

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata: { name: developer-role, namespace: staging }
rules:
  - { apiGroups: [""], resources: ["pods", "pods/log", "services", "configmaps"], verbs: ["get", "list", "watch"] }
  - { apiGroups: ["apps"], resources: ["deployments"], verbs: ["get", "list", "watch", "update", "patch"] }
```

## Paso 5: Admisión de imágenes

Usa Kyverno u OPA/Gatekeeper para admitir solo imágenes de registros aprobados y siempre por digest, no por etiqueta mutable; una segunda política restringe los registros permitidos (el ECR de la cuenta, el registro del proyecto de GCP).

```yaml
apiVersion: kyverno.io/v1
kind: ClusterPolicy
metadata: { name: require-image-digest }
spec: { validationFailureAction: Enforce,
        rules: [{ name: require-digest, match: { any: [{ resources: { kinds: ["Pod"] } }] },
                  validate: { message: "Images must use digest references, not tags", pattern: { spec: { containers: [{ image: "*@sha256:*" }] } } } }] }
```

## Paso 6: Monitorización en runtime

```bash
helm repo add falcosecurity https://falcosecurity.github.io/charts
helm install falco falcosecurity/falco --namespace falco-system --create-namespace --set falcosidekick.enabled=true
kubectl apply -f https://raw.githubusercontent.com/aquasecurity/kube-bench/main/job-eks.yaml
kubectl logs -l app=kube-bench
```

Falco detecta procesos, escrituras en disco y conexiones anómalas; kube-bench compara la configuración con el CIS Kubernetes Benchmark y Trivy cubre vulnerabilidades de imagen y SBOM.

## Conceptos clave

- **Pod Security Standards**: perfiles Privileged, Baseline y Restricted, aplicados por Pod Security Admission.
- **Workload Identity**: IRSA en EKS, Workload Identity en GKE y Managed Identities en AKS, sin credenciales estáticas.
- **Network Policy** y **Admission Controller**: la primera define el tráfico permitido entre pods y la aplica el plugin de red; el segundo intercepta peticiones a la API antes de persistirlas para validarlas o mutarlas.

## Escenario y formato de informe

Criptominero en una imagen comprometida: GuardDuty señala un clúster comprometido porque un desarrollador desplegó una imagen pública con XMRig.

1. Aísla el pod afectado con una política de red que deniegue todo por etiquetas.
2. Captura el digest de la imagen y escanéala con Trivy para localizar el binario.
3. Revisa los registros de auditoría para saber quién y cuándo desplegó.
4. Aplica la política de registros privados con digest fijo y añade reglas de Falco para firmas de minero (xmrig, stratum).
5. No borres el pod antes de capturar el digest y los registros: destruye la evidencia, y bloquear solo una etiqueta permite al atacante reintentar con otra.

```text
Kubernetes Security Assessment Report
Cluster: production-cluster (EKS 1.29) | AWS us-east-1 | kube-bench v0.8.0
CIS Benchmark: 124 controles | 98 ok (79%) | 18 fallos (15%) | 8 avisos (6%)
CRITICAL [K8S-001] sin PSS en 3 namespaces | [K8S-002] tokens auto-montados | [K8S-003] sin politicas de red | HIGH [K8S-004] 5 pods como root | [K8S-005] imagenes con tag :latest
```

## Errores típicos

- Dejar el espacio de nombres `default` sin etiquetas de Pod Security Admission.
- Aplicar deny de egreso sin abrir DNS y diagnosticar después pods "caídos".
- Mantener montado el token de la cuenta de servicio por defecto en todo despliegue.
- Conceder cluster-admin al grupo de desarrolladores "temporalmente".
- Admitir imágenes por etiqueta y creer que el control sirve de algo.
- Desplegar Falco sin destino de alertas y no enterarse de nada.
- Borrar el pod comprometido antes de capturar el digest y los registros.
- Endurecer producción y olvidar staging y los espacios de nombres de monitorización.

## Checklist antes de entregar

1. ¿Todos los espacios de nombres de producción tienen el perfil restricted aplicado?
2. ¿Los pods corren sin privilegios y con sistema de ficheros de solo lectura?
3. ¿Está montado el token de cuenta de servicio solo donde hace falta?
4. ¿Cada carga que habla con la nube usa identidad de carga de trabajo?
5. ¿Hay un deny por defecto de entrada y salida con reglas de excepción explícitas?
6. ¿Existe una política de admisión que exija registros aprobados y digest?
7. ¿La detección en runtime alerta a un canal que alguien lee?
8. ¿Las correcciones están en el repositorio de infraestructura y no solo aplicadas a mano?

## Continuar el trabajo

- `kubernetes-operacion` para el día a día del clúster y sus despliegues.
- `devsecops` para integrar los controles en el pipeline de entrega.
- `terraform-infraestructura` para versionar el endurecimiento como código.
- `ciberseguridad` para el marco de controles y modelado de amenazas.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `cloud-kubernetes-security-hardening` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/securing-kubernetes-on-cloud/SKILL.md
