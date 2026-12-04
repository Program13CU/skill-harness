---
name: ciberseguridad
description: "Ejecuta trabajo de seguridad defensiva y ofensiva autorizada: reconocimiento, modelado de amenazas, revision de configuracion, pruebas de penetracion con evidencia y reporte. Usala para planificar una auditoria, revisar la postura de un sistema o redactar hallazgos con severidad y remediacion."
category: seguridad
tags: ["ciberseguridad", "pentest", "hardening", "osint", "owasp", "mitre att&ck"]
---

# Ciberseguridad aplicada

## Cuando usar
- Hay que evaluar la seguridad de una app, servidor o red **con autorizacion**.
- Hay que revisar configuracion (TLS, cabeceras, permisos, expuestos).
- Hay que redactar un reporte de hallazgos con severidad y remediacion.
- Hay que priorizar que arreglar primero.

## Regla cero
Sin alcance escrito no hay prueba. Antes de tocar nada, deja claro: activos incluidos,
ventana de tiempo, tecnicas permitidas, contacto de emergencia y que **no** se toca
(produccion, datos personales, terceros).

## Modelado de amenazas (30 minutos que ahorran semanas)
1. **Activos**: que vale algo aqui (datos, credenciales, disponibilidad).
2. **Actores**: quien querria atacarlo y con que recursos.
3. **Superficies**: entradas de red, autenticacion, subidas, APIs, dependencias, paneles.
4. **STRIDE** por superficie: suplantacion, manipulacion, repudio, divulgacion, denegacion,
   elevacion.
5. **Controles** existentes y huecos. De ahi salen los casos de prueba, no de una lista
   generica.

## Reconocimiento
```bat
nmap -sV -sC -p- --min-rate 1000 objetivo
nmap -sU --top-ports 50 objetivo
curl -sI https://objetivo | findstr /i "server x-powered strict-transport content-security"
```
- OSINT solo con datos publicos y dentro del alcance.
- Inventario de subdominios y versiones: lo que no esta inventariado no se protege.

## Web: donde se rompe de verdad
| Riesgo | Como se comprueba | Arreglo |
|---|---|---|
| Control de acceso roto (IDOR) | cambiar ids de otro usuario | autorizacion en servidor por objeto |
| Inyeccion SQL | parametros con comillas y errores | consultas parametrizadas |
| XSS | entrada reflejada/almacenada | escapado por contexto + CSP |
| SSRF | URLs que el servidor pide | allowlist de destinos, sin metadata |
| Subida de ficheros | extension y tipo real | validar, renombrar, fuera del webroot |
| Autenticacion | fuerza bruta, sesion fija | rate limit, rotacion de sesion, MFA |
| Deserializacion | payloads en cookies/campos | no deserializar datos de usuario |

## Servidores y red
- SSH: solo claves, `PermitRootLogin no`, fail2ban, puerto no estandar (ayuda poco).
- Firewall: denegar por defecto, abrir solo lo necesario; revisa IPv6.
- TLS: TLS 1.2+, cifrados modernos, HSTS; prueba con `ssllabs`.
- Parches: SO y dependencias; `npm audit` / `composer audit` / `pip check`.
- Copias: 3-2-1 y **probadas**; un backup sin restauracion probada no existe.
- Registro: logs centralizados, retencion suficiente, alertas en accesos anomalos.

## Reporte
```
Resumen ejecutivo (para direccion, sin jerga)
Alcance y metodologia (fechas, tecnicas, limites)
Hallazgos: ID, titulo, severidad (CVSS + criterio), activo, evidencia, impacto,
           reproduccion paso a paso, remediacion concreta, referencia CWE/OWASP
Anexos: salidas, capturas, hashes
```
- Severidad honesta: "critico" es ejecucion remota o datos de todos los usuarios.
- Un hallazgo sin pasos de reproduccion no es un hallazgo, es una opinion.
- Separa **detectado** de **explotado**: probar que existe no autoriza a sacar datos.

## Errores tipicos
- Lanzar escaneos agresivos en horario de produccion.
- Reportar "cabecera ausente" sin comprobar si hay un proxy que la pone.
- Confundir version vulnerable con vulnerabilidad explotable en ese despliegue.
- Arreglar sintomas en el WAF y dejar la causa en el codigo.

## Referencias
- OWASP Top 10: https://owasp.org/Top10/
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- MITRE ATT&CK: https://attack.mitre.org/
- CVSS 4.0: https://www.first.org/cvss/