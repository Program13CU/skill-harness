---
name: angular-developer-pro
description: "Guía y genera código Angular: componentes y plantillas con el flujo de control integrado, reactividad con signals, linkedSignal y resource, formularios, inyección de dependencias, enrutado con carga diferida y guards, accesibilidad, estilos, pruebas y CLI. Actívala con 'crea un componente Angular', 'migra este estado a signals', 'por qué no compila el ng build' o 'cómo enruto esta pantalla'."
category: web
tags: ["angular", "typescript", "signals", "componentes", "frontend", "enrutado", "testing"]
---

# Desarrollo profesional con Angular

Guía de arquitectura y generación de código Angular. La primera comprobación no
es de código: es la versión del proyecto, porque las prácticas y las funciones
disponibles cambian mucho entre versiones.

## Cuándo usar

- Trabajar en cualquier proyecto o biblioteca Angular.
- Generar componentes, servicios, directivas, pipes, guards o resolvers.
- Adoptar reactividad con signals, `linkedSignal` o `resource`.
- Decidir la estrategia de formularios, inyección o enrutado.
- Añadir accesibilidad, animaciones, estilos o pruebas específicas de Angular.

Si el proyecto es React, Vue o Svelte, usa `react-estandares`,
`vue-typescript` o `svelte-estandares`; si el trabajo es CSS puro,
`css-estandares`; si es accesibilidad transversal, `accesibilidad-a11y`.

## Regla cero: mirar la versión

Antes de dar cualquier recomendación, comprueba la versión de Angular del
proyecto. `linkedSignal`, `resource` y los formularios con signals solo existen
en versiones recientes; sugerirlos en un proyecto antiguo rompe el build.

- Sigue la guía de estilo oficial y usa la CLI para generar piezas.
- Al terminar de generar código, ejecuta `ng build` y corrige los errores antes
  de continuar: es la única comprobación que garantiza que el código compila.
- Si creas un proyecto nuevo, no fijes versión salvo que el usuario lo pida.

## Crear proyectos con la CLI

```bash
npx @angular/cli@17 new mi-app    # version explicita pedida por el usuario
ng version                        # comprobar instalacion local o global
ng new mi-app                     # usar la instalacion existente
npx @angular/cli@latest new mi-app  # sin instalacion local: ultima estable
```

Orden de decisión: versión explícita del usuario, luego instalación existente,
luego `latest` mediante `npx`. Para un proyecto nuevo se prefiere la última
versión estable; los formularios con signals solo si la versión objetivo los
soporta.

## Componentes y plantillas

- Plantilla con el flujo de control integrado: `@if`, `@for` y `@switch`.
- Entradas basadas en signals, con transformaciones y entradas de tipo modelo.
- Salidas basadas en signals para los eventos del componente.
- Enlaces de anfitrión e inyección de atributos para personalizar el elemento.
- Respeta la encapsulación de estilos del componente por defecto.

`@for` exige una traza estable (`track item.id`). En bucles anidados no existe
`$parent`: captura el índice exterior con `let outerIdx = $index`.

## Reactividad con signals

| Pieza | Uso |
|---|---|
| `signal` | Estado reactivo de escritura. |
| `computed` | Estado derivado; nunca uses `effect` para esto. |
| `untracked` | Leer sin registrar dependencia. |
| `linkedSignal` | Estado escribible ligado a un signal fuente. |
| `resource` | Cargar datos asíncronos en estado de signal. |
| `effect` | Efectos secundarios: registro, DOM de terceros. |

Para manipulación del DOM tras el render, usa `afterRenderEffect`. Un `effect`
que escribe estado derivado es un error de diseño: eso es `computed`.

## Formularios

En aplicaciones nuevas, prefiere los formularios con signals cuando la versión
los soporte. Para aplicaciones antiguas o formularios existentes, mantén la
estrategia actual del proyecto.

| Estrategia | Cuándo |
|---|---|
| Con signals | Estado de formulario reactivo en proyectos compatibles. |
| Dirigidos por plantilla | Formularios simples. |
| Reactivos | Formularios complejos con validaciones cruzadas. |

Los valores iniciales de los campos son `''`, `0` o `[]`, nunca `null`. El
estado se lee invocando el campo (`form.campo().valid()`), no como propiedad.
Los atributos `min`, `max`, `value`, `disabled` y `readonly` de una entrada con
`[formField]` se declaran como reglas del esquema, no como atributos HTML.

## Inyección de dependencias

- `inject()` dentro del contexto de inyección del componente.
- Servicios con `providedIn: 'root'` salvo que necesites otro alcance.
- `InjectionToken` con `useClass`, `useValue` o `useFactory` para proveer.
- `runInInjectionContext` para inyectar fuera de un constructor y
  `assertInInjectionContext` para fallar pronto si falta el contexto.
- Jerarquía: `EnvironmentInjector` frente a `ElementInjector`; modificadores
  `optional` y `skipSelf`; `providers` frente a `viewProviders` según el DOM.

Llamar a `inject()` fuera del contexto lanza error en ejecución; no se corrige
con un `try`, se corrige moviendo la llamada.

## Enrutado y renderizado

- Rutas con segmentos estáticos y dinámicos, comodín y redirecciones.
- Carga diferida por ruta y carga según contexto.
- `<router-outlet>` simple, anidado y con salida con nombre.
- Navegación declarativa con `RouterLink` y programática con `Router`.
- Control de acceso con `CanActivate` y `CanMatch`.
- Precarga de datos con `ResolveFn` antes de activar la ruta.
- Estrategias de renderizado: cliente, generación estática y servidor con
  hidratación; transiciones de ruta con la API de transiciones de vista.

Conoce el orden cronológico de los eventos de navegación: depurar un guard que
no salta casi siempre es un problema de orden, no de lógica.

## Estilos, animaciones y accesibilidad

- Tailwind CSS se integra con Angular sin conflicto con los estilos de componente.
- Para animaciones dinámicas, CSS nativo (recomendado) o el DSL heredado.
- Los estilos de componente y su encapsulación son la primera herramienta; el
  `::ng-deep` es el último recurso.
- Hay componentes accesibles sin estilo propio para acordeón, lista de opciones,
  cuadro combinado, menú, pestañas, barra de herramientas, árbol y rejilla:
  gestionan ARIA y navegación por teclado.

## Pruebas y herramientas

- `TestBed` para pruebas unitarias y patrones asíncronos.
- Arnés de componente para interacciones robustas en lugar de consultas frágiles
  al DOM, y `RouterTestingHarness` para pruebas de navegación fiables.
- Extremo a extremo con Cypress o Playwright, fuera del ciclo unitario.
- La CLI y el servidor MCP de Angular cubren generación y herramientas auxiliares.

## Errores típicos

- Usar `null` o `undefined` como valor inicial de un campo de signal.
- Leer el estado del campo sin invocarlo: `form.field.valid()` en lugar de
  `form.field().valid()`.
- Empezar un formulario nuevo con API antiguas cuando la versión soporta signals.
- Declarar `min`, `max`, `disabled` o `readonly` como atributos HTML en una
  entrada `[formField]`.
- Llamar a `inject()` fuera del contexto de inyección.
- Usar `effect()` para estado derivado que corresponde a `computed()`.
- Referenciar `$parent.$index` en un `@for` anidado.
- Generar componentes a mano o entregar sin haber ejecutado `ng build`.

## Checklist antes de entregar

1. ¿Se comprobó la versión de Angular del proyecto antes de proponer código?
2. ¿Se generaron las piezas con la CLI y en la ubicación que marca la guía?
3. ¿`ng build` pasa sin errores?
4. ¿El estado derivado usa `computed` y los efectos solo para efectos?
5. ¿`@for` tiene traza estable y ningún `$parent`?
6. ¿La estrategia de formularios coincide con la versión y con el resto del
   proyecto?
7. ¿Las inyecciones ocurren dentro de un contexto válido?
8. ¿Las rutas nuevas son de carga diferida y tienen guard cuando hace falta?
9. ¿Los componentes interactivos son accesibles por teclado y lector?
10. ¿Hay prueba de componente para la lógica nueva y de navegación si toca
    enrutado?
## Continuar el trabajo

- `desarrollo-frontend` para el criterio general de componentes y estado.
- `estandares-typescript` para los tipos y el estilo del código.
- `accesibilidad-a11y` para la revisión de accesibilidad completa.
- `e2e-testing-patterns` para la estrategia de pruebas de extremo a extremo.
- `tailwindcss-estandares` y `css-estandares` para la capa de estilos.
- `firebase-basics` si el backend es Firebase.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `angular-developer-pro` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/angular-developer/SKILL.md