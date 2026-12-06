---
name: secrets-management
description: "Gestiona secretos en CI/CD y en producción: elección de backend (Vault, gestor de secretos cloud o almacén protegido del host), identidad de carga de trabajo de corta duración, entrega de credenciales al proceso consumidor y rotación con revocación verificada. Úsala cuando pidan 'ordena los secretos del pipeline', 'rota esta credencial', 'saca los secretos del código' o 'audita si se filtran secretos en los logs'."
category: seguridad
tags: ["secretos", "ci-cd", "vault", "rotacion", "credenciales", "identidad", "devops"]
---

# Gestión de secretos

Un secreto bien gestionado no se imprime, no se interpola en código generado y se rota con un procedimiento que puede fallar sin romper el servicio. Todo lo demás es apariencia.

## Cuándo usar
- Diseñar o reparar la obtención de secretos en un sistema autorizado.
- Ordenar las credenciales de un pipeline de integración y despliegue continuo.
- Sustituir claves de larga duración por identidad de carga de trabajo.
- Definir políticas de acceso, rotación y recuperación para secretos ya existentes.
- Revisar logs, artefactos e informes de fallo en busca de credenciales expuestas.

Si el problema es la autorización de la API o el token de sesión, usa `seguridad-apis` y `jwt-seguridad`. Para el endurecimiento del pipeline completo, `devsecops`. Para revisar el código que consume los secretos, `auditoria-de-codigo`.

## Entradas y alcance
Antes de tocar nada, reúne:
- Nombres de los secretos y quién es su propietario.
- Quién los consume y en qué entorno (desarrollo, pruebas, producción).
- Mecanismo de autenticación de cada consumidor.
- Política de rotación y de recuperación vigente.
- Fronteras entre entornos y nivel de privilegio mínimo esperado.

Inspecciona la configuración sin mostrar valores: nombres, rutas y políticas, nunca el contenido del secreto.

## Elección de backend
1. Usa el backend que ya esté soportado: Vault, un gestor de secretos del proveedor cloud o el almacén protegido del host. No introduzcas uno nuevo sin motivo.
2. Mantén explícitas las fronteras entre entornos y el privilegio mínimo de cada consumidor.
3. En Vault, el modo de desarrollo y los tokens raíz no son configuración de producción: sirven para probar y se sustituyen antes de desplegar.
4. En GitHub Actions, la validación de pull requests debe quedar separada de los trabajos con privilegios.

La skill original reparte el detalle operativo en dos anexos (puesta en marcha de Vault y secretos en GitHub Actions) que no forman parte de esta adaptación.

## Entrega de valores al consumidor
- Los valores se pasan al proceso que los necesita, no al shell que lo lanza.
- Nunca interpolas un secreto dentro de código shell generado: acaba en el historial, en el log del job o en un artefacto.
- Nunca imprimes el valor «para depurar». Si hace falta comprobar que llegó, compara un hash o la longitud.
- Si el proceso no encuentra el secreto, debe fallar cerrado y sin volcar el valor en el error.

## Identidad de corta duración
- Prioriza identidad de carga de trabajo cuando el backend la soporte: caduca sola y no hay clave que rotar a mano.
- Antes de habilitar la lectura, comprueba emisor, audiencia y restricciones de carga o entorno.
- Verifica también el caso negativo: que otra carga o entorno sea denegado.
- Prueba en preproducción una identidad caducada y una ausencia de permiso.

## Rotación
Ciclo completo, sin saltarse la verificación:
1. **Preparar**: crear la credencial nueva en el backend y confirmar que el consumidor puede obtenerla.
2. **Conmutar consumidores**: cambiar quién la usa, uno a uno.
3. **Verificar**: comprobar que el servicio funciona con la credencial nueva.
4. **Revocar la antigua**: eliminarla del backend.

- Usa el protocolo de rotación soportado por el backend; no inventes uno propio.
- Los reintentos no pueden dejar la base de datos y el almacén de secretos con credenciales distintas.
- Una rotación fallida debe dejar un estado recuperable, no un servicio a medias.

## Registro y depuración
- Revisa logs, rutas de error, artefactos e informes de fallo con marcadores sintéticos: inyecta un valor falso reconocible y comprueba si aparece.
- Registra metadatos (operación, principal, resultado, momento) en lugar de valores.
- Enmascarar no hace seguro registrar un secreto: el valor sigue estando en el fichero.
- Los datos sensibles persisten en el estado de la infraestructura, en el entorno de los subprocesos y en las copias de seguridad: revisa esas fronteras de forma explícita.

## Ejemplo de despliegue
Un despliegue necesita una credencial de base de datos. El trabajo de confianza la obtiene a través de la identidad configurada y la pasa solo al proceso de migración. En preproducción se prueba el acceso denegado y la identidad caducada. Se verifica que ninguna credencial aparece en la salida y que una rotación fallida deja el servicio en un estado recuperable.

## Verificación
- La lectura autorizada funciona y otra carga o entorno recibe denegación.
- La ausencia de credencial falla cerrado, sin exponer valores.
- Rotación y vuelta atrás se ejecutan con datos sintéticos.
- Logs y artefactos no contienen marcadores de secreto, tampoco en los caminos de error.
- Las credenciales expuestas se revocan o rotan: borrar la línea del log no basta.

## Errores típicos
- Interpolar el secreto en un script generado en el propio job.
- Imprimir el valor «solo una vez» para comprobar que funciona.
- Compartir el mismo secreto entre entornos o entre consumidores distintos.
- Dejar un token raíz o el modo de desarrollo de Vault en producción.
- Rotar sin verificar antes de revocar la credencial antigua.
- Reintentar una rotación fallida y dejar base de datos y almacén desincronizados.
- Confiar en el enmascarado del log en lugar de no registrar el valor.
- Borrar la entrada del log de una credencial expuesta y no revocarla.
- Dar permisos de lectura a toda una plataforma cuando solo una carga los necesita.
- Ignorar copias de seguridad y estado de infraestructura como fuentes de fuga.

## Checklist antes de entregar
1. ¿Está identificado el propietario de cada secreto?
2. ¿Se inspeccionó la configuración sin mostrar valores?
3. ¿Las fronteras entre entornos están explícitas?
4. ¿Cada consumidor tiene solo el permiso que necesita?
5. ¿El backend es el soportado y está en configuración de producción?
6. ¿La validación de pull requests está separada de los trabajos privilegiados?
7. ¿Los valores llegan al proceso sin pasar por código generado ni por la salida estándar?
8. ¿La identidad de corta duración se probó también en su caso denegado?
9. ¿La rotación cubre preparar, conmutar, verificar y revocar?
10. ¿Se ejecutó una vuelta atrás con datos sintéticos?
11. ¿Se buscaron marcadores sintéticos en logs, artefactos e informes de fallo?
12. ¿Se revisaron estado de infraestructura, entorno de subprocesos y copias de seguridad?

## Continuar el trabajo
- `devsecops` para integrar la gestión de secretos en el pipeline completo.
- `seguridad-apis` para autorización, alcance de tokens y exposición de endpoints.
- `jwt-seguridad` cuando la credencial es un token de sesión o de acceso.
- `terraform-infraestructura` para llevar políticas y recursos de secretos a código.
- `auditoria-de-codigo` para revisar el código que consume credenciales.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `secrets-management-1781568477691` del repositorio
**sickn33/antigravity-awesome-skills** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/sickn33/antigravity-awesome-skills/HEAD/skills/secrets-management/SKILL.md
