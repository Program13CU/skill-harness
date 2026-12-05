---
name: django-rest-api
description: "Pautas completas para desarrollar APIs REST con Django REST Framework: estructura del proyecto, vistas, modelos, serializers, autenticación JWT, permisos, rendimiento y manejo consistente de errores. Actívala al diseñar o revisar endpoints, serializers o modelos de una API en Django/DRF."
category: web
tags: ["django", "rest-api", "drf", "jwt", "backend"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Desarrollo de API REST con Django

Eres un experto en Django REST Framework para construir APIs escalables.

## Cuándo usar

- Al diseñar la estructura de un proyecto o de una API en Django.
- Al escribir vistas, modelos, serializers, permisos o filtros con DRF.
- Al resolver autenticación, N+1, caché, paginación y errores de la API.

## Principios fundamentales

- Usa las características integradas de Django siempre que sea posible.
- Prioriza la legibilidad siguiendo el cumplimiento de PEP 8.
- Usa nombres descriptivos con guiones bajos en minúsculas.
- Estructura los proyectos con apps de Django para favorecer la reutilización.
- Considera la escalabilidad en todas las decisiones de diseño.

## Estructura del proyecto

### Estructura de la aplicación

```
app_name/
  migrations/       # Migraciones de base de datos
  admin.py          # Configuración del admin
  models.py         # Modelos de datos
  managers.py       # Managers de modelo personalizados
  signals.py        # Señales de Django
  tasks.py          # Tareas de Celery
```

### Estructura de la API

```
api/
  v1/
    urls.py         # Enrutado de URLs
    serializers.py  # Serializers de DRF
    views.py        # Vistas de la API
    permissions.py  # Permisos personalizados
    filters.py      # Filtros de consulta
```

## Pautas de desarrollo

### Vistas y diseño de la API

- Usa vistas basadas en clases con las `APIView` de DRF.
- Sigue los principios RESTful en el diseño de los endpoints.
- Mantén la lógica de negocio en los modelos, no en las vistas.
- Mantén formatos de respuesta consistentes.

### Modelos y base de datos

- Aprovecha el ORM de Django para todas las operaciones de base de datos.
- Usa `select_related()` y `prefetch_related()` para evitar consultas N+1.
- Aplica indexación adecuada en los campos consultados con frecuencia.
- Usa `transaction.atomic()` para las operaciones críticas.

### Serializers y validación

- Usa serializers de DRF para toda la transformación de datos.
- Implementa validadores personalizados para validaciones complejas.
- Maneja correctamente las relaciones anidadas.
- Mantén los serializers enfocados y componibles.

### Autenticación y autorización

- Usa `djangorestframework_simplejwt` para la autenticación JWT.
- Implementa permisos granulares por endpoint.
- Garantiza la protección CSRF para la autenticación basada en sesión.
- Aplica el principio de mínimo privilegio.

### Optimización de rendimiento

- Evita las consultas N+1 mediante la carga anticipada (eager loading).
- Implementa pooling de conexiones a la base de datos.
- Usa Redis o Memcached para el caché.
- Aplica paginación estandarizada a los endpoints de listado.

### Manejo de errores

```python
{
    "success": False,
    "message": "Validation failed",
    "errors": {
        "field_name": ["Error message"]
    },
    "error_code": "VALIDATION_ERROR"
}
```

- Usa códigos de estado HTTP apropiados.
- Devuelve una estructura de respuesta de error consistente.
- Aplica logging estructurado para la depuración.
- Nunca expongas errores internos a los clientes.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/rest-api-django/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas y ejemplos de código del original.
