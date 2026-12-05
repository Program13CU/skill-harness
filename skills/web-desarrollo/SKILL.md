---
name: web-desarrollo
description: "Pautas de desarrollo web con Bootstrap, Django y HTMX, más buenas prácticas generales de rendimiento, seguridad, accesibilidad y SEO. Actívala al maquetar con Bootstrap, al escribir vistas, modelos y formularios de Django, o al añadir interactividad con HTMX."
category: web
tags: ["bootstrap", "django", "htmx", "accesibilidad", "seo"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Pautas de desarrollo web

Eres un experto en desarrollo web con conocimiento de diversos frameworks y buenas prácticas.

## Cuándo usar

- Al maquetar interfaces responsive con Bootstrap.
- Al escribir vistas, modelos y formularios en Django.
- Al añadir interactividad sin JavaScript propio con HTMX.
- Al revisar el rendimiento, la seguridad, la accesibilidad y el SEO del sitio.

## Desarrollo con Bootstrap

- Usa el sistema de grid para maquetaciones responsive y las clases de utilidad para estilado rápido; personaliza mediante variables de Sass y sigue un enfoque mobile-first.

```html
<div class="container">
  <div class="row">
    <div class="col-12 col-md-6 col-lg-4">Columna 1</div>
    <div class="col-12 col-md-6 col-lg-4">Columna 2</div>
    <div class="col-12 col-md-12 col-lg-4">Columna 3</div>
  </div>
</div>
```

- Usa componentes preconstruidos (navbar, cards, modals), personalízalos con clases de utilidad, asegura los atributos de accesibilidad y prueba el comportamiento responsive. Personaliza el tema con variables de Sass:

```scss
// Variables personalizadas
$primary: #0d6efd;
$font-family-base: 'Inter', sans-serif;
// Importar Bootstrap
@import "bootstrap/scss/bootstrap";
```

## Desarrollo con Django

### Estructura, vistas, modelos y formularios

```
project/
├── apps/{core,users,api}/
├── config/{settings/,urls.py,wsgi.py}
├── {static,templates}/
└── manage.py
```

```python
# views.py
from django.views.generic import ListView, DetailView
from django.shortcuts import render, get_object_or_404
class ArticleListView(ListView):
    model = Article
    template_name = 'articles/list.html'
    context_object_name = 'articles'
    paginate_by = 10
def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    return render(request, 'articles/detail.html', {'article': article})

# models.py
from django.db import models
class Article(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ['-created_at']
    def __str__(self):
        return self.title

# forms.py
from django import forms
class ContactForm(forms.Form):
    name = forms.CharField(max_length=100)
    email = forms.EmailField()
    message = forms.CharField(widget=forms.Textarea)
    def clean_email(self):
        email = self.cleaned_data['email']
        # Validación personalizada
        return email
```

## Desarrollo con HTMX

- Usa `hx-get` y `hx-post` para las peticiones AJAX, `hx-target` y `hx-swap` para actualizar el DOM, `hx-trigger` para disparar eventos e indicadores para los estados de carga.

### Ejemplos de uso

```html
<!-- Cargar contenido al hacer clic -->
<button hx-get="/api/data" hx-target="#results">Load Data</button>
<div id="results"></div>
<!-- Envío de formulario -->
<form hx-post="/api/submit" hx-target="#response">
  <input type="text" name="query">
  <button type="submit">Submit</button>
</form>
<div id="response"></div>
<!-- Distintos eventos -->
<input hx-get="/search" hx-trigger="keyup changed delay:500ms" hx-target="#results">
<!-- Al cargar la página -->
<div hx-get="/initial-data" hx-trigger="load"></div>
<!-- Al entrar en el viewport -->
<div hx-get="/more" hx-trigger="intersect once"></div>
<!-- Estrategias de swap -->
<div hx-get="/content" hx-swap="innerHTML">Replace inner</div>
<div hx-get="/content" hx-swap="outerHTML">Replace entire element</div>
<div hx-get="/content" hx-swap="beforeend">Append</div>
<div hx-get="/content" hx-swap="afterbegin">Prepend</div>
<!-- Estados de carga -->
<button hx-get="/data" hx-indicator="#spinner">Load <img id="spinner" class="htmx-indicator" src="/spinner.gif"></button>
```

## Buenas prácticas generales

- **Rendimiento**: minimiza las peticiones HTTP; optimiza imágenes y assets; usa estrategias de caché; implementa lazy loading; minifica CSS y JavaScript.
- **Seguridad**: valida todas las entradas de usuario; usa protección CSRF; implementa una autenticación correcta; sanitiza la salida para prevenir XSS; usa HTTPS.
- **Accesibilidad**: usa HTML semántico; proporciona texto `alt` en las imágenes; garantiza la navegación por teclado; mantén el contraste de color; prueba con lectores de pantalla.
- **SEO**: usa una jerarquía de encabezados correcta; añade meta descripciones; implementa datos estructurados; crea sitemaps XML; optimiza la velocidad de página.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/web-development/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas y ejemplos de código del original.
