---
name: git-workflow-best-practices
description: "Flujo de Git de equipo: elige la estrategia de ramas (GitHub Flow, trunk-based o GitFlow), escribe commits convencionales que expliquen el porqué, decide entre merge y rebase, redacta pull requests revisables, resuelve conflictos sin romper el historial ajeno, limpia ramas y cierra versiones con etiquetas y changelog. Úsala con 'qué estrategia de ramas usamos', 'ordena el historial antes del PR', 'merge o rebase', 'cómo resuelvo este conflicto' o 'prepara la release'."
category: programacion
tags: ["git", "ramas", "commits", "rebase", "pull-request", "conflictos", "releases", "equipo"]
---

# Flujo de trabajo con Git

Decisiones de ramas, commits e historial que mantienen un repositorio legible
cuando trabaja más de una persona: el historial se escribe para quien lo lee
dentro de seis meses, no para quien lo genera.

## Cuándo usar

- Montar el flujo de Git de un proyecto nuevo.
- Elegir estrategia de ramas: GitFlow, trunk-based o GitHub Flow.
- Escribir mensajes de commit y descripciones de PR con criterio.
- Resolver un conflicto de fusión sin destruir trabajo de otros.
- Gestionar releases, etiquetas, changelog y altas de gente nueva en el equipo.
- Frases que la activan: "ordena el historial", "merge o rebase", "cómo
  nombramos las ramas", "prepara la release", "revisa este PR".

Si el encargo es revisar código a fondo, pasa a `auditoria-de-codigo`; si es
proteger el repositorio y sus credenciales, a `devsecops`.

## Estrategias de ramificación

| Estrategia | Equipo | Cadencia de release | Encaja en |
|---|---|---|---|
| GitHub Flow | Cualquiera | Continua | SaaS, aplicaciones web, startups |
| Trunk-based | 5+ con experiencia | Varias al día | Equipos de alta velocidad con feature flags |
| GitFlow | 10+ | Programada | Empresa y sectores regulados |

- **GitHub Flow**: `main` siempre desplegable; ramas `feature/` y `fix/` desde
  `main`; PR con revisión y CI en verde; fusión y despliegue inmediato.
- **Trunk-based**: integración en `main` o en ramas de 1-2 días como máximo; el
  trabajo incompleto se esconde tras feature flags y se publica varias veces al día.
- **GitFlow**: `main` solo con código listo para producción; `develop` integra;
  `feature/` sale y vuelve a `develop`; `release/` va a `main` y a `develop`;
  `hotfix/` sale de `main` y vuelve a las dos.

## Mensajes de commit

Formato `<type>(<scope>): <subject>`, con cuerpo y pie opcionales. El asunto va
en imperativo, sin punto final y de 50 caracteres como máximo; el cuerpo explica
el porqué, no el qué. Plantilla en `.gitmessage` y activación con
`git config commit.template .gitmessage`. Ejemplo: `fix(api): retry requests on
503 Service Unavailable`, con el motivo del reintento en el cuerpo y `Closes #123`
en el pie.

| Tipo | Para qué | Ejemplo |
|---|---|---|
| `feat` | Funcionalidad nueva | `feat(auth): add OAuth2 login` |
| `fix` | Corrección de error | `fix(api): handle null response in user endpoint` |
| `docs` | Documentación | `docs(readme): update installation instructions` |
| `style` | Formato sin cambio de código | `style: fix indentation in login component` |
| `refactor` | Reestructuración | `refactor(db): extract connection pool to module` |
| `test` | Pruebas | `test(auth): add unit tests for token validation` |
| `chore` | Mantenimiento | `chore(deps): update dependencies` |
| `perf` | Rendimiento | `perf(query): add index to users table` |
| `ci` | Integración continua | `ci: add PostgreSQL service to test workflow` |
| `revert` | Revertir un commit | `revert: revert "feat(auth): add OAuth2 login"` |

## Merge o rebase

| Situación | Elección |
|---|---|
| Fusionar una rama en `main`, o varios autores sobre ella | Merge: conserva la historia exacta |
| La rama ya está publicada y otros partieron de ella | Merge |
| Actualizar una rama local de un solo autor con `main` | Rebase: historial lineal |

```bash
git checkout feature/user-auth
git fetch origin
git rebase origin/main
git push --force-with-lease origin feature/user-auth
```

Nunca se reescribe historia de ramas publicadas, de ramas de las que otros
partieron, de ramas protegidas (`main`, `develop`) ni de ramas ya fusionadas. Para
deshacer algo público se usa `git revert`, no `push --force`.

## Pull requests y revisión

Título con el mismo formato que los commits: `feat(auth): add SSO support for
enterprise users`. La descripción responde a qué, por qué, cómo y cómo se probó,
con capturas de antes y después en cambios de interfaz.

Antes de pedir revisión, el autor comprueba:

- Revisión propia hecha antes de asignar a nadie.
- CI en verde: pruebas, lint y tipos.
- PR de tamaño razonable: menos de 500 líneas es lo deseable.
- Un solo tema por PR y descripción que explique el cambio sin abrir el diff.

Quien revisa comprueba: si el código resuelve el problema declarado, qué casos
límite faltan, si es legible y mantenible, si hay pruebas suficientes y si hay
riesgo de seguridad.

## Conflictos y limpieza de ramas

```bash
git checkout main
git merge feature/user-auth --no-commit --no-ff   # detectar conflictos antes
git mergetool                                     # o editar a mano
git checkout --ours src/auth/login.ts             # quedarse con main
git checkout --theirs src/auth/login.ts           # o con la rama
```

Prevención: ramas cortas, rebase frecuente sobre `main`, avisar cuando se tocan
ficheros compartidos, feature flags en vez de ramas eternas y PR revisados sin
demora.

Nomenclatura: `feature/user-authentication`, `fix/login-redirect-loop`,
`hotfix/critical-security-patch`, `release/1.2.0`, `experiment/new-cache`.

```bash
git branch --merged main | grep -v "^\*\|main" | xargs -n 1 git branch -d
git fetch -p
git push origin --delete feature/user-auth
git stash push -m "WIP: user authentication" && git stash pop
```

## Versiones, releases y ganchos

- Versionado semántico `MAJOR.MINOR.PATCH`: mayor rompe compatibilidad, menor
  añade función compatible, parche corrige.
- Etiqueta anotada con funciones, correcciones y cambios rompientes:
  `git tag -a v1.2.0 -m "..."` y `git push origin v1.2.0`. Changelog con
  `git log v1.1.0..v1.2.0 --oneline --no-merges`.
- Gancho `pre-commit` para lint y pruebas, `pre-push` para la suite completa, y
  comprobación de secretos en el diff preparado.
- Ajustes útiles: `init.defaultBranch main`, `pull.rebase true`,
  `push.default current`, `diff.algorithm histogram` y `color.ui auto`.
- `.gitignore` con dependencias, artefactos, `.env`, IDE, logs, cobertura y caché.
- Deshacer: `git reset --soft HEAD~1` conserva cambios, `git revert HEAD` deshace
  en público y `git commit --amend` corrige el último commit.

## Errores típicos

- Commitear directamente en `main` y saltarse la revisión.
- Subir `.env` con claves y limpiarlo después con otro commit.
- PR de más de 1000 líneas imposible de revisar en serio.
- Mensajes del tipo "update", "fix" o "WIP" como historial permanente.
- `git push --force` sobre `main` o sobre una rama compartida.
- Ramas de semanas o meses que acumulan conflictos.
- Commitear `dist/`, `node_modules/` o cobertura generada.
- Rebase de una rama sobre la que ya trabaja otra persona.
- Silenciar un gancho con `--no-verify` en lugar de arreglar el fallo.

## Checklist antes de entregar

1. ¿La estrategia de ramas está escrita y la conoce el equipo?
2. ¿`main` es desplegable en cualquier momento?
3. ¿Los commits siguen el formato y explican el porqué?
4. ¿Las ramas tienen nombres según la convención acordada?
5. ¿Se eligió merge o rebase según si la rama estaba publicada?
6. ¿El PR es de un solo tema y de tamaño revisable?
7. ¿CI, lint y tipos están en verde antes de pedir revisión?
8. ¿Los conflictos se resolvieron revisando las dos versiones?
9. ¿Las ramas fusionadas y remotas obsoletas están limpias?
10. ¿La etiqueta de release y el changelog reflejan lo que se publica?
11. ¿Los ganchos de pre-commit y pre-push están activos en el equipo?

## Continuar el trabajo

- `auditoria-de-codigo` para revisar el contenido del cambio, no el flujo.
- `devsecops` para proteger ramas, firmar commits y vigilar secretos.
- `redaccion-tecnica` para descripciones, changelogs y documentación de release.
- `plugin-tool-github` si el flujo se opera desde agentes y automatizaciones.
- `workflow-automation` para encadenar CI, etiquetas y publicación.

## Origen y licencia

Traducción y adaptación al español, condensada, de la skill `git-workflow-best-practices-8` del repositorio
**affaan-m/ecc** (licencia MIT). El texto original sigue siendo de su autor.

- https://raw.githubusercontent.com/affaan-m/ecc/HEAD/skills/git-workflow/SKILL.md