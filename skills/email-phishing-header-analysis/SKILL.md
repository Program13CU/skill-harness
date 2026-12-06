---
name: email-phishing-header-analysis
description: "Analiza cabeceras de correo (cadena Received, Return-Path, Message-ID) para rastrear el origen real de un phishing y validar SPF, DKIM y DMARC hasta confirmar o descartar suplantación. Úsala con 'analiza esta cabecera', '¿este correo es falso?', 'comprueba el SPF', 'de dónde salió este phishing' o durante la respuesta a un incidente en el que alguien hizo clic."
category: seguridad
tags: ["seguridad", "phishing", "forense", "cabeceras", "spf", "dkim", "dmarc", "correo"]
---

# Análisis de cabeceras de correo para investigación de phishing

## Cuándo usar

- Hay un correo sospechoso y hay que determinar su origen real.
- Toca verificar la autenticidad del remitente o detectar suplantación.
- Un usuario hizo clic y hay que reconstruir la ruta de entrega y los indicadores.
- Se prepara el informe del incidente con evidencias reproducibles.

Punto de partida: cabeceras completas en crudo (EML o MSG), nociones de SMTP, herramientas DNS (dig, nslookup), Python con librerías de correo y acceso a reputación de IP y dominio. Si el hallazgo deriva en binarios, ve a analisis-malware; para preservar la evidencia del equipo, a forense-digital.

## Extraer las cabeceras en crudo

```
# Outlook: Archivo > Propiedades > Cabeceras de Internet
# Gmail: tres puntos > Mostrar original
# Thunderbird: Ver > Codigo del mensaje

cp /mnt/evidence/.../Outlook/phishing.eml /cases/case-2024-001/email/

# Dentro de un PST: pip install pypff y volcar get_transport_headers()
# de cada mensaje antes de analizarlo
```

Trabaja siempre sobre una copia: el EML original es evidencia.

## Parsear la cadena Received y los campos clave

```python
import email
from email import policy
msg = email.message_from_file(open('/cases/case-2024-001/email/phishing.eml'),
                              policy=policy.default)
for c in ('From','To','Subject','Date','Message-ID','Reply-To',
          'Return-Path','X-Mailer','X-Originating-IP'):
    print(f"{c}: {msg[c]}")
for i, h in enumerate(reversed(msg.get_all('Received') or [])):
    print(f"Hop {i+1}: {h.strip()}")   # abajo arriba: el origen es el ultimo
for r in msg.get_all('Authentication-Results') or []: print(r)
print(msg.get('Received-SPF','sin Received-SPF'), msg.get('DKIM-Signature','sin DKIM'))
```

Clave: el `From` lo escribe quien envía; la cadena `Received` la añaden los servidores y no se puede falsificar.

## SPF, DKIM y DMARC

```
SENDER_DOMAIN="example-corp.com"
dig TXT $SENDER_DOMAIN +short | grep "v=spf1"   # v=spf1 include:_spf.google.com ~all
dig TXT "selector1._domainkey.${SENDER_DOMAIN}" +short   # selector del campo s=
dig TXT _dmarc.${SENDER_DOMAIN} +short   # v=DMARC1; p=reject; pct=100

pip install pyspf
python3 - << 'PYEOF'
import spf
r, e = spf.check2(i='203.0.113.45', s='sender@example-corp.com', h='mail.example-corp.com')
print(r, e)   # pass, fail, softfail, neutral, none, temperror, permerror
PYEOF
```

| Escenario | Qué significa |
|---|---|
| SPF fail y DKIM ausente | IP no autorizada y sin firma: suplantación directa |
| SPF pass y DKIM válido | Infraestructura legítima: puede ser cuenta comprometida |
| SPF pass con dominio recién registrado | Servicio legítimo usado para phishing: el fraude está en el contenido |
| DMARC en `p=none` | El dominio no aplica política y los fallos no se bloquean |

## Dominio, infraestructura y suplantación

```
whois $SENDER_DOMAIN | grep -iE '(registrar|creation|expiration|registrant)'
dig A $SENDER_DOMAIN +short ; dig MX $SENDER_DOMAIN +short ; dig -x $SENDING_IP +short
```

- **Edad del dominio**: un registro de pocos días es indicador fuerte.
- **Reputación de IP**: consulta AbuseIPDB y VirusTotal con la IP del primer salto.
- **Dominios parecidos**: compara con el legítimo por distancia de edición; más de 0,8 avisa de typosquatting.
- **Desajuste From/Reply-To**: si apunta a un buzón gratuito distinto del `From`, es el patrón del fraude del CEO.

```python
import Levenshtein  # pip install python-Levenshtein
legitimo, sospechoso = "microsoft.com", "micr0soft.com"
print(Levenshtein.distance(legitimo, sospechoso), f"{Levenshtein.ratio(legitimo, sospechoso):.2%}")
```

## Cuerpo, enlaces y adjuntos

- Extrae todas las URL del cuerpo (HTML y texto plano) y deduplica.
- Compara el texto visible de cada enlace con su `href`: un desajuste indica robo de credenciales.
- Calcula el SHA-256 de cada adjunto antes de abrirlo y consúltalo en VirusTotal.
- Envía las URL a URLhaus o PhishTank; los adjuntos HTML con formulario y JavaScript de exfiltración son el patrón habitual.

## Conceptos clave

| Concepto | Descripción |
|---|---|
| SPF | Registro DNS con los servidores autorizados a enviar por el dominio |
| DKIM | Firma criptográfica que verifica integridad del mensaje |
| DMARC | Política que combina SPF y DKIM y decide qué hacer con el fallo |
| Return-Path | Remitente del sobre para rebotes; puede diferir del From |
| Falsificación de cabeceras | Se puede falsificar From y Reply-To, no la cadena Received |

## Escenarios típicos

1. **Fraude del CEO**: dice venir del director, el Reply-To apunta a Gmail, SPF falla, no hay DKIM y el dominio es un parecido del real.
2. **Robo de credenciales**: el enlace muestra un dominio legítimo pero el href va a un parecido; el adjunto es HTML con página falsa y el dominio se registró tres días antes.
3. **Malware por adjunto**: SPF pasa porque la cuenta está comprometida, DKIM es válido y el SHA-256 coincide con malware conocido.
4. **Phishing con servicio legítimo**: el atacante usa una plataforma autorizada; SPF y DKIM pasan y el fraude solo aparece al analizar contenido y URL.

## Formato del informe

```
Email Header Analysis Report
  From:        accounting@examp1e-corp.com (SPOOFED)
  Reply-To:    payments.urgent@gmail.com (MISMATCH)
  Return-Path: <bounce@mail-server.xyz>

  Delivery Path: mail-server.xyz [203.0.113.45] -> relay1.isp.com -> mx.target-company.com

  Authentication
    SPF: FAIL (203.0.113.45 not authorized) | DKIM: NONE | DMARC: FAIL (p=none)

  Indicators
    - Lookalike domain, From/Reply-To mismatch, domain 2 days old
    - URL points to a credential harvesting page
    - invoice.xlsm SHA-256 matches known malware
  Risk Level: HIGH
```

## Errores típicos

- Leer la cadena Received de arriba abajo e invertir el origen.
- Confiar en el `From` sin mirar `Return-Path` ni el remitente del sobre.
- Dar por bueno un dominio por pasar SPF cuando la cuenta está comprometida.
- Consultar reputación con la IP del último salto en vez de la del primero.
- Analizar el EML original y contaminar la evidencia.
- Abrir adjuntos antes de calcular su hash.
- Ignorar los desajustes entre texto visible y href del enlace.
- Cerrar el caso porque DMARC esté en `p=none`.
- No revisar los selectores DKIM reales del campo `s=`.
- Comparar dominios a ojo, sin distancia de edición.
- Mezclar conclusiones con indicadores sin separar hechos de interpretación.

## Checklist antes de entregar

1. ¿Se trabajó sobre copia y se conserva el EML original intacto?
2. ¿Están extraídas todas las cabeceras, no solo las visibles en el cliente?
3. ¿Se reconstruyó la cadena Received en orden cronológico correcto?
4. ¿Se comprobaron SPF, DKIM y DMARC del dominio del sobre y su política?
5. ¿Se verificó la edad y el registro del dominio remitente?
6. ¿Se consultó reputación de la IP del primer salto?
7. ¿Se comparó From con Reply-To y con Return-Path?
8. ¿Se comparó el texto visible de cada enlace con su href?
9. ¿Quedaron los adjuntos con SHA-256 calculado y sin ejecutar?
10. ¿El informe separa hechos, indicadores y nivel de riesgo?
11. ¿Quedan anotadas las fuentes externas consultadas y su fecha?

## Continuar el trabajo

- forense-digital: para preservar y documentar la evidencia del equipo afectado.
- analisis-malware: si el adjunto o el enlace entrega código malicioso.
- ciberseguridad: para encajar el incidente en el marco de respuesta.
- threat-hunting: para buscar el mismo patrón en el resto del correo corporativo.
- seguridad-estandares: para fijar el criterio de autenticación del dominio propio.
- auditoria-web-seguridad: cuando haya que analizar la página de destino del enlace.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `email-phishing-header-analysis` del repositorio
**mukul975/anthropic-cybersecurity-skills** (licencia Apache-2.0). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/mukul975/anthropic-cybersecurity-skills/HEAD/skills/analyzing-email-headers-for-phishing-investigation/SKILL.md