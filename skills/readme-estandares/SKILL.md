---
name: readme-estandares
description: "Convenciones de estructura, tono y contenido para escribir README eficaces (gancho, inicio rápido, características, insignias y secciones habituales); actívala al escribir un README nuevo, reescribir uno existente o revisar su calidad."
category: programacion
tags: ["readme", "documentacion", "open-source", "insignias", "markdown"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Estándares de README

Esta skill cubre cómo escribir un README que se lea como una página de aterrizaje y no como una referencia de API: el lector decide si sigue leyendo en 3-5 segundos, así que la primera pantalla tiene que ganarse el resto.

## Cuándo usar

- Al escribir el README de un repositorio, librería o herramienta CLI nuevo.
- Al reescribir o revisar un README existente por su calidad.
- Al preparar un proyecto para publicarlo y captar usuarios.
- Al corregir un README que empieza por la instalación y no explica el valor.

## Flujo de trabajo para escribir un README

1. **Redacta el eslogan de una línea** — Escribe una frase en negrita y concreta que diga qué hace el proyecto y por qué debería importarle a alguien. Evita "Una herramienta que..."; busca un remate.
2. **Escribe primero un ejemplo de código funcional** — Coloca un ejemplo listo para copiar y pegar en las primeras 5-10 líneas de contenido, antes de las instrucciones de instalación. Muestra la propuesta de valor de inmediato.
3. **Añade las insignias** — Estado de compilación, versión, licencia y cobertura, justo debajo del título, si el proyecto tiene CI o publicación configurados.
4. **Escribe el inicio rápido** — De cero a funcionando en menos de 30 segundos, sin valores de marcador de posición que el lector deba sustituir mentalmente.
5. **Rellena las secciones de apoyo** — Características, uso, configuración, contribución y licencia, con la estructura de abajo, incluyendo solo las secciones que aporten información real.
6. **Verifica cada recurso y enlace** — Confirma que las imágenes referenciadas (capturas, demo.gif) existen en disco y que los enlaces internos resuelven antes de publicar.
7. **Léelo en frío** — Relee la primera pantalla como si vieras el proyecto por primera vez; corta todo lo que no ayude a decidir si seguir leyendo o parar.

## Gancho de apertura

- Empieza con un eslogan contundente que diga qué hace el proyecto y por qué importa; no "Una herramienta que...", sino un remate.
- Pon un ejemplo de código funcional en las primeras 5 líneas. Muestra la propuesta de valor de inmediato, antes de explicar la instalación.
- No abras nunca con "En el vertiginoso mundo actual..." ni fórmulas similares de relleno.
- No cierres con "¡Feliz programación!" ni despedidas de relleno.
- Evita palabras de marketing de IA: "seamless", "robust", "comprehensive", "cutting-edge", "powerful", "effortless". Di lo que hace en lugar de lo impresionante que suena.

## Estructura estándar

Un README típico se beneficia de estas secciones, aproximadamente en este orden; incluye solo las que aporten información real para este proyecto:

1. **Título + eslogan de una línea** — nombre del proyecto y la frase de gancho en negrita.
2. **Insignias** — estado de compilación, última versión, licencia y cobertura de pruebas.
3. **Demostración rápida** — un fragmento de código, un GIF o una captura que muestre el proyecto funcionando.
4. **Características** — una tabla de dos columnas, no un muro de viñetas (ver abajo).
5. **Instalación** — los comandos exactos de instalación, por gestor de paquetes si hay más de uno.
6. **Inicio rápido / Uso** — ejemplo mínimo listo para copiar y pegar, y después un par de ejemplos más avanzados.
7. **Configuración** — opciones, variables de entorno y formato del archivo de configuración, con los valores por defecto indicados.
8. **Referencia de la API** (o un enlace a ella) — para librerías con una superficie pública no trivial.
9. **FAQ / Solución de problemas** — las 3-5 preguntas que la gente plantea de verdad en los issues.
10. **Contribución** — cómo montar el entorno de desarrollo, ejecutar las pruebas y enviar un PR; enlaza a `CONTRIBUTING.md` si existe.
11. **Licencia** — nombre y enlace al archivo de licencia.
12. **Autor / Agradecimientos** — acredita a los mantenedores y a las dependencias principales.

## Presentación de características

- Usa tablas de características (dos columnas: característica, descripción) en lugar de listas de viñetas con `**Característica:**`: las tablas se escanean más rápido que las viñetas con prefijo en negrita repetido.

```markdown
| Característica | Descripción |
|---|---|
| Cero configuración | Funciona de fábrica con valores predeterminados sensatos |
| Streaming | Maneja archivos de gigabytes sin cargarlos en memoria |
| Con tipos | Definiciones completas de TypeScript, sin `any` en la API pública |
```

## Requisitos del inicio rápido

- Debe estar listo para copiar y pegar: de cero a funcionando en 30 segundos.
- No prefijes los comandos de shell con `$`, porque rompe el copiar y pegar.
- Muestra el comando de instalación y el ejemplo de uso mínimo juntos, no separados en secciones distantes.

```bash
npm install awesome-lib

awesome-lib run --input data.csv --output report.json
```

```js
import { parse } from "awesome-lib";

const result = parse("data.csv");
console.log(result.summary);
```

## Prosa y formato

- Varía la longitud y la estructura de las frases: mezcla líneas sueltas con párrafos cortos y tablas. Los muros de viñetas de la misma longitud se leen como relleno.
- Usa encabezados para que el lector salte directamente a la sección que necesita; no le obligues a una lectura lineal.
- Prefiere ejemplos ejecutables antes que descripciones en prosa del comportamiento, siempre que sean posibles ambos.
- Mantén un formato consistente a nivel de línea: un bloque de código por lenguaje o comando y etiquetas de lenguaje explícitas (```` ```bash ````, ```` ```json ````) para el resaltado de sintaxis.

## Insignias

- Usa insignias para hechos objetivos y verificables por máquina: estado de CI, versión publicada, licencia, descargas y cobertura.
- Mantén la fila de insignias corta: 3-6. Un muro de insignias es tan ruidoso como un muro de viñetas.
- Fuentes habituales: shields.io para insignias personalizadas, el propio markdown de insignia del proveedor de CI y los fragmentos oficiales de npm o PyPI.

## Recursos y enlaces

- Comprueba que los recursos referenciados (`demo.gif`, capturas) existen realmente en disco antes de añadir enlaces de imagen: una imagen rota en la primera pantalla destruye la credibilidad al instante.
- Verifica que los enlaces internos de ancla (tabla de contenidos, "ver Configuración más abajo") apuntan a encabezados reales.
- Prefiere rutas relativas para los recursos locales del repositorio, de modo que se rendericen igual en el host de git y en los registros de paquetes.

## Sección de autor y contacto

- Incluye una tarjeta visual o una insignia del autor o mantenedor en lugar de texto plano como "Hecho por usuario": una insignia de perfil de GitHub, un avatar pequeño con enlace o un botón de patrocinio se leen como algo más intencionado.
- En proyectos con varios mantenedores, lístalos con su rol o área de responsabilidad, no como una lista plana de nombres.

## Errores comunes que evitar

- Empezar por la instalación en lugar del valor: el lector todavía no sabe por qué debería instalarlo.
- Documentar cada opción de configuración en prosa en lugar de en una tabla.
- Dejar que el README se desvíe de la superficie real de la CLI o la API: los ejemplos obsoletos que ya no se ejecutan son peores que no tener ejemplos.
- Mezclar lenguaje de marketing ("blazing fast", "enterprise-grade") con documentación técnica: elige un registro y mantente técnico.
- Duplicar la documentación completa de la API en el README cuando ya existe una referencia generada (TypeDoc, Sphinx, godoc): enlázala en su lugar.

## Origen y licencia

- Original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/readme-best-practices/SKILL.md
- Licencia: Apache-2.0.
- Autor original: Mindrally. Traducción al español: Program13CU.
