---
name: auditoria-web-seguridad
description: "Audita la seguridad de una pagina web con autorizacion: cabeceras, TLS, cookies, exposicion de ficheros, OWASP Top 10 y configuracion del servidor, con hallazgos priorizados. Usala para revisar el sitio propio o uno concertado antes de publicar o tras un incidente."
category: seguridad
tags: ["web", "auditoria", "owasp", "tls", "cabeceras", "nuclei", "pentest web"]
---

# Auditoria de seguridad web

## Cuando usar
- Revisar la seguridad de un sitio propio o con autorizacion escrita.
- Antes de publicar una web nueva o tras un cambio grande.
- Tras un incidente: comprobar que el agujero esta cerrado.
- Preparar un informe para un cliente.

## Alcance (minutos que ahorran problemas)
Deja por escrito: dominios incluidos, subdominios, ventana de pruebas, tecnicas permitidas
(escaneo pasivo / activo), y contacto. Sin esto, un escaneo agresivo puede tumbar produccion
o violar un contrato.

## 1. Reconocimiento pasivo
```bat
nslookup ejemplo.com
curl -sI https://ejemplo.com
curl -s https://ejemplo.com/robots.txt
curl -s https://ejemplo.com/.well-known/security.txt
```
- Identifica: servidor, CDN/WAF, CMS, versiones, subdominios publicos.
- `nmap -sV -p 80,443 ejemplo.com` solo con autorizacion.

## 2. Cabeceras y TLS
```bat
curl -sI https://ejemplo.com | findstr /i "strict-transport content-security x-frame x-content referrer permissions-policy server"
```
| Cabecera | Esperado |
|---|---|
| `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |
| `Content-Security-Policy` | politica real, sin `unsafe-inline` |
| `X-Content-Type-Options` | `nosniff` |
| `X-Frame-Options` / `frame-ancestors` | `DENY` o el origen permitido |
| `Referrer-Policy` | `strict-origin-when-cross-origin` |
| `Permissions-Policy` | camara/microfono/geolocalizacion cerrados |
- TLS: solo 1.2/1.3, sin cifrados debiles, certificado vigente y cadena completa.
  Comprueba en https://www.ssllabs.com/ssltest/.
- **Cuidado con el WAF**: si un proxy anade cabeceras, la aplicacion puede seguir siendo
  vulnerable aunque `curl` las muestre. Verifica tambien la respuesta directa al origen si
  tienes acceso.

## 3. Superficie de aplicacion (OWASP)
| Riesgo | Prueba | Evidencia a guardar |
|---|---|---|
| Control de acceso (IDOR) | cambiar ids de otro usuario | peticion y respuesta |
| Inyeccion SQL | comillas y errores en parametros | stack trace o diferencia de tiempo |
| XSS | payload inocuo `<script>alert(1)</script>` | donde se refleja |
| SSRF | URL que el servidor pide | callback a tu servidor de prueba |
| Subida de ficheros | extension/tipo real | fichero aceptado |
| Autenticacion | rate limit, sesion fija | numero de intentos |
| Exposicion de datos | `.env`, `.git`, backups, `phpinfo` | listado de rutas 200 |
| Deserializacion | campos serializados | comportamiento anomalo |
```bat
:: rutas que no deberian existir
for %p in (/.env /.git/config /backup.zip /phpinfo.php /server-status /wp-config.php) do @curl -s -o NUL -w "%p %{http_code}\n" https://ejemplo.com%p
```

## 4. Cookies y sesion
- `Secure`, `HttpOnly`, `SameSite=Lax/Strict`.
- Rotacion del id de sesion al iniciar sesion.
- Caducidad razonable; cierre de sesion invalida en servidor.

## 5. Herramientas sin Docker
- **nuclei**: `nuclei -u https://ejemplo.com -severity critical,high,medium` (plantillas
  comunitarias; valida cada hallazgo, hay falsos positivos).
- **ZAP** en modo escritorio o `zap.sh`/`zap.bat` (no requiere contenedor).
- **nikto** para comprobaciones basicas de servidor.
- **testssl.sh** para TLS.
- Registra version de firmas/plantillas y fecha: sin eso el informe no es reproducible.

## 6. Informe
```
Alcance y fecha | Metodologia y herramientas (con version)
Hallazgos: ID, titulo, severidad (CVSS + criterio), URL, evidencia, impacto,
           reproduccion, remediacion concreta, referencia CWE/OWASP
Riesgos aceptados por el cliente (si los hay)
Anexos: salidas de herramientas, capturas con fecha
```
- Separa **detectado** de **explotado**. No extraigas datos de usuarios para "demostrar" el fallo.
- Un hallazgo sin pasos de reproduccion no es accionable.

## Errores tipicos
- Escanear en horario de produccion sin ventana acordada.
- Reportar "falta cabecera" sin comprobar si el proxy la anade.
- Confiar en el escaner sin validar a mano cada hallazgo.
- Probar inyeccion en formularios reales con datos de clientes.
- Entregar 200 hallazgos sin priorizar: nadie los arregla.

## Referencias
- OWASP Top 10: https://owasp.org/Top10/
- OWASP WSTG: https://owasp.org/www-project-web-security-testing-guide/
- Security headers: https://securityheaders.com/
- SSL Labs: https://www.ssllabs.com/ssltest/