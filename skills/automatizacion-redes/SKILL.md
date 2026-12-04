---
name: automatizacion-redes
description: "Automatiza Facebook, Instagram, TikTok y YouTube con sus APIs oficiales: publicar, programar, leer metricas y gestionar comentarios. Usala al montar un calendario automatico, al subir contenido a varias redes o al decidir que se puede automatizar sin riesgo de bloqueo."
category: marketing
tags: ["facebook", "instagram", "tiktok", "youtube", "api", "automatizacion", "publicacion"]
---

# Automatizacion de Facebook, TikTok, YouTube e Instagram

## Cuando usar
- Publicar o programar contenido en varias redes desde un panel propio.
- Leer metricas de forma programatica.
- Subir videos por lotes.
- Automatizar respuestas o moderacion.

## Regla previa
Cada plataforma tiene **API oficial** y terminos de uso. Lo que no esta en la API suele
prohibido (automatizar la interfaz, simular navegador, comprar seguidores). Automatizar
la UI con Selenium **viola los terminos** y acaba en bloqueo de cuenta.

## Estado real de las APIs
| Red | Publicacion | Metricas | Requisitos |
|---|---|---|---|
| YouTube | Data API v3: upload, playlists | Analytics API | Proyecto Google Cloud, OAuth con scope de upload, cuota diaria |
| Facebook Pages | Graph API: `/page/feed`, fotos, video | Insights | App de Meta, Page Access Token, revision de la app |
| Instagram | Content Publishing API (solo **Business/Creator**) | Insights | Cuenta profesional vinculada a una pagina, contenedor + publish |
| TikTok | Content Posting API | Display API | App aprobada por TikTok, scopes de upload, cuenta autorizada |
- Instagram **no** permite publicar sin cuenta profesional: si la cuenta es personal, la
  automatizacion no es viable.
- TikTok exige auditoria de la app para publicar en cuentas de terceros: sin aprobacion,
  solo puedes publicar en cuentas propias como borrador.

## Flujo tipico de publicacion
```
1. OAuth del dueno de la cuenta -> access token (y refresh token)
2. Subir media (video/imagen) -> id de contenedor en la plataforma
3. Crear la publicacion con titulo, descripcion, hashtags, miniatura
4. Esperar estado "publicado" (polling con backoff)
5. Guardar id externo, url y metricas iniciales
6. Renovar tokens antes de que caduquen (y guardarlos cifrados)
```

## YouTube (Data API v3)
```bat
:: subida resumable
curl -X POST "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status" ^
  -H "Authorization: Bearer %TOKEN%" -H "Content-Type: application/json" ^
  -d "{\"snippet\":{\"title\":\"Titulo\",\"description\":\"Desc\",\"tags\":[\"a\",\"b\"],\"categoryId\":\"22\"},\"status\":{\"privacyStatus\":\"private\"}}"
```
- Sube como `private`, revisa y programa con `status.publishAt`.
- Cuota: ~1600 unidades por subida; el limite diario es 10 000 por proyecto.
- Miniatura: `thumbnails.set` requiere canal verificado.

## Instagram (Content Publishing)
```
POST /{ig-user-id}/media           (image_url o video_url + caption)
POST /{ig-user-id}/media_publish   (creation_id)
GET  /{ig-user-id}/media           (metricas)
```
- Video: `media_type=REELS`, espera a que el contenedor este `FINISHED`.
- La imagen debe estar accesible por URL publica (no vale subida directa).
- Limite: 25 publicaciones por cuenta cada 24 h.

## Facebook Pages
```
POST /{page-id}/feed      (message, link)
POST /{page-id}/photos    (url, caption)
POST /{page-id}/videos    (file_url, description)
```
- Usa Page Access Token de larga duracion; el token de usuario caduca rapido.

## Programacion y colas
- Un job por publicacion, con idempotencia por `(cuenta, contenido, hora_objetivo)`.
- Reintentos con backoff solo en 429/5xx; respeta `Retry-After`.
- Registra el resultado por plataforma: una publicacion puede triunfar en YouTube y fallar
  en TikTok.
- Notifica al humano cuando una red rechaza el contenido (copyright, politica).

## Errores tipicos
- Automatizar el login con navegador: bloqueo por actividad sospechosa.
- Un solo token para varias cuentas y perder el mapeo.
- Publicar el mismo video sin adaptar proporcion ni duracion.
- Ignorar los limites de cuota y enterarse a mitad de campana.
- Guardar tokens en texto plano en el repositorio.

## Referencias
- YouTube Data API: https://developers.google.com/youtube/v3/docs
- Instagram Platform: https://developers.facebook.com/docs/instagram-platform
- TikTok for Developers: https://developers.tiktok.com/doc/overview
- Graph API: https://developers.facebook.com/docs/graph-api/