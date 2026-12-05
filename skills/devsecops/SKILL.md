---
name: devsecops
description: "Integra seguridad en el ciclo de vida del software (SSDLC/AppSec): gestión de secretos, validación de entrada, higiene de dependencias, autenticación y herramientas de CI/CD (SAST, SCA, DAST, escaneo de secretos e IaC). Actívala al escribir código que trata credenciales, input de usuario, consultas a base de datos o autenticación, al montar un pipeline CI/CD o al revisar código e infraestructura."
category: seguridad
tags: ["devsecops", "ssdlc", "appsec", "ci-cd", "sast"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Seguridad / DevSecOps

Cubre código seguro, higiene de dependencias y secretos, autenticación y autorización, y las herramientas de seguridad de un ciclo de vida de desarrollo seguro (SSDLC): desde los hábitos locales hasta los controles en CI/CD y la monitorización en producción.

## Cuándo usar

- Al escribir código que maneja credenciales, input de usuario, consultas a base de datos o autenticación.
- Al configurar o modificar un pipeline CI/CD.
- Al revisar código o infraestructura buscando problemas de seguridad.
- Al añadir una dependencia nueva o cambiar auth/authz.

## Flujo para añadir una funcionalidad de forma segura

1. **Identifica las fronteras de confianza**: anota cada punto donde el código acepta input (usuario, servicio, fichero) y cada punto donde emite salida (HTML, logs, otro servicio).
2. **Valida y sanea en la frontera**: valida todo input no confiable a la entrada; escapa la salida según su destino (HTML, JS, SQL, shell).
3. **Usa las primitivas existentes**: recurre al framework de auth, ORM y gestión de secretos del proyecto en lugar de escribir nuevos.
4. **Mantén los secretos fuera del código y de los logs**: lee credenciales de variables de entorno o de un vault; confirma que nada sensible llega a logs ni errores.
5. **Ejecuta comprobaciones locales antes de subir**: lint, SAST y escaneo de secretos donde estén disponibles (`gitleaks`, `semgrep`, `npm audit`, `pip-audit`, etc.).
6. **Deja correr los controles de CI**: SAST, SCA, escaneo de secretos y de IaC en cada PR; un fallo es un bloqueante, no una sugerencia que se silencia.
7. **Documenta la decisión de seguridad**: anota en el PR cualquier cambio de auth/authz, dependencia nueva o desviación de un patrón seguro por defecto, para que sea auditable.

## Principios generales

- Nunca codifiques secretos, credenciales ni claves de API en el código. Usa variables de entorno o un vault (AWS Secrets Manager, HashiCorp Vault, Doppler).
- Nunca subas `.env`, configuración con secretos ni tokens no reconocidos al control de versiones; añádelos a `.gitignore` antes de que se lleguen a indexar (stage).
- Nunca registres datos sensibles, secretos ni tokens de sesión en los logs: redáctalos u omítelos en el punto de registro, no después.
- Valida y sanea todo input al entrar al sistema. Escapa la salida según su contexto: HTML-encode para HTML, JS-encode para scripts en línea, parametriza para SQL.
- Evita ejecución dinámica insegura: `exec`, `eval`, `Function()`, `pickle.loads` sobre datos no confiables o interpolación de input en el shell.

```python
# Inseguro: interpolación de cadenas en la consulta
query = f"SELECT * FROM users WHERE email = '{email}'"
cursor.execute(query)
# Seguro: consulta parametrizada
cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
```

## Gestión de secretos

- Carga los secretos desde variables de entorno (`process.env.API_KEY`, `os.environ["API_KEY"]`) o un cliente de vault, nunca como literales.
- Rota cualquier credencial que se haya subido al control de versiones, aunque el commit se eliminara después: el historial la conserva.
- Escanea secretos subidos por accidente antes del merge con `gitleaks`, `trufflehog` o el escaneo del proveedor de CI.
- Acota las credenciales: una clave de despliegue de CI debe poder desplegar, no administrar toda la cuenta cloud.

## Seguridad de base de datos

- Usa consultas parametrizadas u ORM para todo acceso a la BD. Nunca construyas consultas por concatenación ni f-strings con input de usuario.
- Da a los usuarios de BD el mínimo privilegio necesario (un servicio de reporting no debe tener derechos `DROP TABLE`).
- Revisa y actualiza periódicamente las políticas de acceso conforme cambian el equipo y las responsabilidades.

## Gestión de dependencias

- Añade paquetes solo de fuentes verificadas y reputadas: revisa descargas, mantenimiento e historial de CVE conocidos.
- No añadas dependencias sin aprobación explícita y una breve revisión de seguridad, sobre todo si correrán con privilegios elevados o procesarán input no confiable.
- Actualiza y escanea vulnerabilidades conocidas con herramientas SCA: `npm audit`, `pip-audit`, `Dependabot`, `Snyk` o `Trivy`.

```bash
npm audit --audit-level=high   # Node.js
pip-audit                      # Python
trivy image myapp:latest       # Imagen de contenedor
```

## Autenticación y autorización

- Usa frameworks de autenticación establecidos y auditados (Auth0, Passport, Devise, ASP.NET Identity); nunca implementes autenticación criptográfica propia.
- Almacena contraseñas con hashes fuertes, salados y adaptativos: Argon2id o bcrypt; nunca MD5, SHA1 ni SHA256 sin sal.
- Implementa RBAC (o control por atributos para más granularidad) en operaciones sensibles.
- Aplica mínimo privilegio en endpoints de API y acciones de UI: comprueba la autorización en el servidor en cada petición; nunca confíes en un elemento de UI oculto como control de acceso.
- Revalida la autorización en cada petición, incluso para acciones antes permitidas: la sesión y los roles pueden cambiar a mitad de sesión.

```js
// Incorrecto: falta la comprobación de autorización
app.get("/orders/:id", requireAuth, async (req, res) => {
  const order = await Order.findById(req.params.id); res.json(order);
});
// Correcto: verifica que el recurso pertenece al solicitante
app.get("/orders/:id", requireAuth, async (req, res) => {
  const order = await Order.findById(req.params.id);
  if (!order || order.userId !== req.user.id) return res.status(404).end();
  res.json(order);
});
```

## Prácticas de SSDLC

Intégralas en el pipeline CI/CD, no como checklist manual previa a la release:

- **SAST**: analiza el código fuente por patrones peligrosos conocidos en cada PR (Semgrep, CodeQL, SonarQube).
- **SCA**: analiza dependencias por vulnerabilidades conocidas y licencias (Snyk, Dependabot, OWASP Dependency-Check).
- **Escaneo de secretos**: analiza cada commit y diff de PR por credenciales accidentales antes del merge (Gitleaks, escaneo de GitHub, TruffleHog).
- **Escaneo de IaC**: analiza manifiestos de Terraform/CloudFormation/Kubernetes por malas configuraciones antes del apply (Checkov, tfsec, Trivy config scan).
- **DAST**: analiza una instancia en ejecución por comportamiento explotable en el pipeline de CD (OWASP ZAP, Burp Suite).
- **Policy as Code (PaC)**: codifica políticas de seguridad y cumplimiento como reglas versionadas y aplicadas automáticamente (OPA/Rego, Sentinel), no como un documento que nadie relee.

## Monitorización, cumplimiento y documentación

- Activa monitorización continua de vulnerabilidades y alertas sobre dependencias e infraestructura en ejecución.
- Integra RASP y un WAF cuando el objetivo de despliegue y el perfil de tráfico lo justifiquen.
- Programa evaluaciones de vulnerabilidad y pruebas de penetración periódicas, no solo auditorías puntuales antes de una release.
- Mantén un bucle de retroalimentación: las clases de vulnerabilidad recurrentes deben actualizar reglas de lint, políticas SAST y checklists de revisión, no solo parchearse una vez.
- Alinea los controles con OWASP Top 10, OWASP ASVS, NIST SSDF o ISO 27001, según el contexto regulatorio.
- Documenta controles y decisiones al tomarlas (modelado de amenazas, por qué se concedió una excepción, qué control compensa un riesgo conocido) para que sean auditables después.

## Clases de vulnerabilidad a vigilar

| Clase | Qué vigilar |
|---|---|
| Inyección (SQL/NoSQL/comandos) | Consultas o comandos shell construidos con input de usuario |
| Control de acceso roto | Falta de comprobación de autorización por petición, IDOR con IDs predecibles |
| Fallos criptográficos | Hashes débiles, claves embebidas, TLS ausente, criptografía propia |
| Deserialización insegura | `pickle`, `JSON.parse` sin comprobar hacia contextos ejecutables, YAML inseguro |
| Mala configuración | Credenciales por defecto, errores verbosos en producción, CORS permisivo |
| Dependencias vulnerables | Paquetes desactualizados con CVE conocidos, versiones sin fijar |
| Registro insuficiente | Sin auditoría de eventos de auth, datos sensibles en logs en claro |

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/security-devsecops/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción y condensación al español: Program13CU.
