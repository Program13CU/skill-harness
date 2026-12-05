---
name: svelte-estandares
description: "Desarrollo moderno con Svelte 5 y SvelteKit: reactividad basada en runes, snippets, SSR/SSG, estado, i18n y pruebas, con notas de migración desde la sintaxis legacy de Svelte 4. Actívala al escribir o revisar componentes Svelte, al elegir entre runes y reactividad legacy, o al migrar un proyecto de Svelte 4 a Svelte 5."
category: web
tags: ["svelte", "sveltekit", "runes", "ssr", "migracion"]
version: 1.0.0
license: Apache-2.0
author: Mindrally (traducción: Program13CU)
---

# Svelte / SvelteKit

Esta skill cubre el desarrollo con Svelte y SvelteKit con conocimiento profundo de SSR, SSG y patrones web modernos, incluido el sistema de runes de Svelte 5 y en qué se diferencia de la reactividad legacy de Svelte 4.

## Cuándo usar

- Al escribir o revisar componentes Svelte.
- Al decidir entre runes y sentencias reactivas legacy.
- Al construir rutas y funciones `load` de SvelteKit.
- Al migrar una base de código de Svelte 4 a Svelte 5.

## Principios fundamentales

- Escribe componentes concisos y técnicos, con ejemplos precisos de SvelteKit.
- Enfatiza las capacidades de SSR/SSG y la optimización de rendimiento.
- Usa TypeScript con convenciones de nombres adecuadas.
- Prioriza el mínimo JavaScript en el cliente mediante renderizado en servidor.
- Sigue patrones de programación funcional y declarativa.

## Runes de Svelte 5

Svelte 5 introduce las runes: primitivas a nivel de compilador que hacen explícita la reactividad, reemplazando la reactividad implícita de `let`/`$:` de Svelte 4.

- Usa `$state` para estado reactivo (reemplaza los bindings con `let` simple que necesitaban reactividad).
- Usa `$derived` para valores computados (reemplaza `$: computed = ...`).
- Usa `$effect` para efectos secundarios (reemplaza los bloques `$: { ... }`).
- Usa `$props` para las propiedades del componente (reemplaza `export let prop`).
- Usa `$bindable` para props bindables en dos direcciones (reemplaza el soporte implícito de `bind:` en props exportadas).
- Usa `$inspect` durante el desarrollo para registrar los cambios de valores reactivos.
- Las runes son sintaxis del compilador, no importaciones: nunca hagas `import { $state } from 'svelte'`. Importa solo utilidades reales que aún lo requieren, como `tick`, `untrack`, `mount` o `unmount`.

### Svelte 4 frente a Svelte 5

**Svelte 4 (reactividad legacy):**

```svelte
<script>
  let count = 0;
  $: double = count * 2;
  $: {
    if (count > 10) alert('Too high!');
  }
</script>
<button on:click={() => count++}>{count} / {double}</button>
```

**Svelte 5 (runes):**

```svelte
<script>
  let count = $state(0);
  let double = $derived(count * 2);

  $effect(() => {
    if (count > 10) alert('Too high!');
  });
</script>
<button onclick={() => count++}>{count} / {double}</button>
```

Diferencias clave que debes aplicar al escribir o revisar componentes:

1. **La reactividad es explícita**: `$state()` marca las variables reactivas, `$derived()` reemplaza a `$:` para valores computados y `$effect()` reemplaza a los bloques `$: {}` para efectos secundarios.
2. **El manejo de eventos está estandarizado**: Svelte 5 trata los manejadores como propiedades HTML normales (`onclick={handler}`) en lugar de directivas propias (`on:click={handler}`). Ya no existen modificadores como `|preventDefault`; llama a `e.preventDefault()` en línea: `onclick={e => { e.preventDefault(); handler(e); }}`.
3. **Las props del componente** usan `let { propName } = $props()` en lugar de múltiples declaraciones `export let propName`. Marca una prop como bindable desde el padre con `$bindable()`.
4. **Los snippets reemplazan a los slots** para la mayor parte del marcado reutilizable: `{#snippet name(params)}...{/snippet}` y `{@render name(args)}` reducen la duplicación y son más componibles que los slots con nombre. El uso existente de `<slot>` sigue funcionando, pero prefiere los snippets en código nuevo de Svelte 5.

Al mantener una base de código existente en Svelte 4, sigue usando `export let`, `on:event` y sentencias reactivas `$:` de forma consistente dentro de esa base, en lugar de mezclar paradigmas: las migraciones completas a runes deben ser deliberadas, no incidentales.

## Estilado

- Usa estilos con scope mediante las etiquetas `<style>` de Svelte.
- Integra Tailwind CSS sin directivas `@apply`.
- Mantén los estilos junto a los componentes.

## Gestión de estado

- Usa stores de Svelte (o `$state` exportado en módulos `.svelte.js`/`.svelte.ts` con Svelte 5) para el estado compartido.
- Implementa la gestión de estado mediante clases para escenarios complejos, con campos `$state` para las propiedades reactivas de la clase.
- Aprovecha el sistema de reactividad de Svelte en lugar de recurrir por defecto a librerías externas de estado.

## Características de SvelteKit

- Usa enrutado basado en archivos.
- Implementa funciones `load` correctas.
- Maneja los errores adecuadamente.
- Usa form actions para las mutaciones.
- Aprovecha la carga de datos en el servidor.

## Rendimiento

- Céntrate en la optimización de Web Vitals.
- Minimiza el JavaScript en el cliente.
- Usa preloading para una navegación más rápida.
- Implementa lazy loading donde sea apropiado.

## Internacionalización

- Usa Paraglide.js para el soporte de i18n.
- Implementa un manejo correcto de locales.

## Pruebas

- Usa Vitest para pruebas unitarias.
- Usa Lighthouse para auditar el rendimiento.
- Escribe pruebas de componentes completas.

## Accesibilidad

- Garantiza el cumplimiento de accesibilidad.
- Usa HTML semántico.
- Implementa atributos ARIA correctos.

## Origen y licencia

- Fuente original: https://raw.githubusercontent.com/Mindrally/skills/HEAD/svelte/SKILL.md
- Repositorio: https://github.com/Mindrally/skills (autor: Mindrally)
- Licencia: Apache-2.0.
- Traducción y condensación al español: Program13CU. Se conservan todas las reglas y ejemplos de código del original.
