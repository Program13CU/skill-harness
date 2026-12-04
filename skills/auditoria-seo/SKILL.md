---
name: auditoria-seo
description: "Audita el SEO tecnico de una web: rastreo, indexacion, canonicas, redirecciones, datos estructurados, Core Web Vitals y enlaces rotos, con hallazgos priorizados por impacto. Usala antes de una campana, tras una migracion o cuando el trafico organico cae."
category: marketing
tags: ["seo", "tecnico", "rastreo", "indexacion", "core web vitals", "schema", "sitemap"]
---

# Auditoria SEO tecnica

## Cuando usar
- El trafico organico cae sin motivo aparente.
- Antes y despues de una migracion o rediseno.
- Antes de invertir en contenido: si el sitio no se rastrea, el contenido no sirve.
- Se hereda un sitio y hay que saber su estado real.

## Orden de la auditoria
Primero **accesibilidad al rastreador**, luego **indexacion**, luego **calidad de pagina**,
y al final contenido. Un sitio bonito que no se indexa no existe.

## 1. Rastreo
```bat
:: robots.txt y sitemap
curl -s https://ejemplo.com/robots.txt
curl -s https://ejemplo.com/sitemap.xml | more

:: cabeceras de una URL clave
curl -sI https://ejemplo.com/pagina
```
- `robots.txt` no debe bloquear CSS/JS ni rutas internas importantes.
- El `sitemap.xml` debe estar declarado en `robots.txt` y contener solo URLs 200 canonicas.
- Comprueba `Disallow` heredados de entornos de pruebas.
- Rastrea con Screaming Frog (escritorio, sin Docker) o `wget --spider` para sitios pequenos.

## 2. Indexacion
- `site:ejemplo.com` en Google da una idea (no es exacto).
- Search Console → **Páginas** → motivos de "no indexada". Ahi estan los problemas reales.
- Revisa:
  - `noindex` accidental (cabecera `X-Robots-Tag` o meta).
  - Canonicas que apuntan a otra URL (la tipica en paginacion y filtros).
  - Redirecciones encadenadas (301 → 301 → 200) y bucles.
  - `404` en URLs con enlaces internos.
  - Contenido duplicado entre `www` / no-`www` / `http` / `https` / con y sin barra final.

## 3. Arquitectura y enlazado
- Profundidad: ninguna pagina importante a mas de 3 clics de la home.
- Enlaces internos con texto descriptivo (no "clic aqui").
- Paginacion con `rel=next/prev` no es requisito, pero no debe generar canonicas erroneas.
- Breadcrumbs visibles y con datos estructurados.

## 4. Datos estructurados
- `Organization`, `WebSite` con `SearchAction`, `BreadcrumbList`.
- `Product` con `offers` y `aggregateRating` (solo si son reales).
- `Article` con `author` y `datePublished`.
- Valida en https://validator.schema.org/ y en la prueba de resultados enriquecidos.

## 5. Core Web Vitals
| Metrica | Objetivo | Donde se mide |
|---|---|---|
| LCP | < 2,5 s | PageSpeed Insights / CrUX |
| INP | < 200 ms | CrUX / laboratorio |
| CLS | < 0,1 | laboratorio |
- Comprueba **movil primero**: ahi esta el trafico y ahi duele.
- Causas tipicas: imagenes sin dimensiones, fuentes que bloquean, JS de terceros.
- Optimiza primero lo que mueve LCP en las plantillas mas visitadas.

## 6. Contenido y metadatos
- Un `title` unico por pagina, 50-60 caracteres, con la intencion de busqueda.
- `meta description` util (no afecta ranking directo, si al CTR).
- Un solo `h1` y jerarquia correcta.
- `alt` en imagenes de contenido.
- URLs legibles y estables; si cambias una, redireccion 301.

## 7. Internacional y movil
- `hreflang` correcto y reciproco si hay idiomas.
- Viewport correcto, sin scroll horizontal.
- Contenido equivalente en movil y escritorio (no ocultes lo importante).

## Informe
```
Resumen: estado general y 3 acciones de mayor impacto
Hallazgos por bloque (rastreo / indexacion / rendimiento / contenido)
Cada uno: URL de ejemplo, evidencia (captura o codigo), impacto, esfuerzo, prioridad
Plan: quick wins (< 1 dia) y proyectos
Metricas de control: paginas indexadas, LCP movil, clics organicos
```

## Errores tipicos
- Bloquear el sitio en `robots.txt` mientras se rediseña y olvidarlo.
- Canonicas mal generadas que desindexan categorias enteras.
- Optimizar contenido mientras el LCP movil es de 6 s.
- Comprar enlaces: penalizacion y perdida de confianza.
- Cambiar URLs sin redirecciones.

## Referencias
- Google Search Central: https://developers.google.com/search/docs
- PageSpeed Insights: https://pagespeed.web.dev/
- Schema.org: https://schema.org/
- web.dev Vitals: https://web.dev/articles/vitals