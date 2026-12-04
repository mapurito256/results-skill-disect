# Fase 0 — Frontera del grupo

**Raíz del grupo (para las ubicaciones):** `input/References/`  ·  **Salida:** `input/group-dissect/`
**Dissecciones previas reutilizadas:** ninguna (las carpetas `input/group1(1)` y `input/group2` no se tomaron como evidencia).

## Miembros (19)

Un miembro es una carpeta con `SKILL.md` o una skill nombrada por el usuario. Las dos skills de etapa están como archivos `SKILL_ctx00.md` y `SKILL_ctx01.md` (no como carpeta con `SKILL.md`); se incluyen porque sus `description` las declaran skills de entrada de cada etapa y las demás skills las nombran como orquestador.

| id | kind | path | trigger (frontmatter) | tamaño (líneas) | problemas de forma |
|---|---|---|---|---|---|
| define-problem | skill (orquestador Ctx 00) | `SKILL_ctx00.md` | sí | 157 | archivo no llamado `SKILL.md`; sin carpeta propia |
| specify-requirements | skill (orquestador Ctx 01) | `SKILL_ctx01.md` | sí | 176 | ídem |
| dp-order-material | skill | `skills_ctx00/dp-order-material/SKILL.md` | sí | 73 | ninguno |
| dp-problem-objectives | skill | `skills_ctx00/dp-problem-objectives/SKILL.md` | sí | 60 | ninguno |
| dp-stakeholders-environment | skill | `skills_ctx00/dp-stakeholders-environment/SKILL.md` | sí | 49 | ninguno |
| dp-boundary-scope | skill | `skills_ctx00/dp-boundary-scope/SKILL.md` | sí | 65 | ninguno |
| dp-normative-sources | skill | `skills_ctx00/dp-normative-sources/SKILL.md` | sí | 73 | ninguno |
| dp-close-feedback | skill | `skills_ctx00/dp-close-feedback/SKILL.md` | sí | 135 | ninguno |
| dp-freeze-handoff | skill | `skills_ctx00/dp-freeze-handoff/SKILL.md` | sí | 82 | ninguno |
| dp-gap-search | skill | `skills_ctx00/dp-gap-search/SKILL.md` | sí | 90 | ninguno |
| dp-verify-citations | skill | `skills_ctx00/dp-verify-citations/SKILL.md` | sí | 59 | ninguno |
| dp-verify-consistency | skill | `skills_ctx00/dp-verify-consistency/SKILL.md` | sí | 71 | ninguno |
| sr-gap-questions | skill | `skills_ctx01/sr-gap-questions/SKILL.md` | sí | 62 | ninguno |
| sr-draft-items | skill | `skills_ctx01/sr-draft-items/SKILL.md` | sí | 72 | ninguno |
| sr-coverage-contrast | skill | `skills_ctx01/sr-coverage-contrast/SKILL.md` | sí | 66 | ninguno |
| sr-gate-check | skill | `skills_ctx01/sr-gate-check/SKILL.md` | sí | 74 | ninguno |
| sr-dee-report | skill | `skills_ctx01/sr-dee-report/SKILL.md` | sí | 58 | ninguno |
| sr-feedback-cycle | skill | `skills_ctx01/sr-feedback-cycle/SKILL.md` | sí | 71 | ninguno |
| sr-improvement-plan | skill | `skills_ctx01/sr-improvement-plan/SKILL.md` | sí | 56 | ninguno |

Los 19 `name` del frontmatter coinciden con el nombre de su carpeta (los dos orquestadores: `define-problem` y `specify-requirements`, que no tienen carpeta propia). No hay ids duplicados. Ningún miembro tiene archivos `references/`, `scripts/` ni `assets/` incluidos en la carpeta.

## Documentos de grupo

- `AGENTS.md` (271 líneas, sin frontmatter): documento de entrada del repositorio. No es miembro; se usa como fuente del propósito y de las reglas comunes (decisiones humanas, hashes, cierre forzado).
  - "This file is the entry point. Read it fully, then load **only** the stage skill the" — `AGENTS.md:10`
- No hay README adicional, manifiesto de plugin ni preámbulo compartido en la carpeta.

## Propósito declarado

- "This repository holds a four-stage, agent-run methodology that turns a raw project document into a Build Package" — `AGENTS.md:3-4`

El grupo recibido contiene 2 de las 4 etapas que ese propósito nombra (ctx00 y ctx01).
- "| **ctx02** | `resolve-architecture-v2/SKILL.md` | requirements baseline | architecture, hardware references, plan, **V1** + **V2** | V1 (hardware), V2 (final design) |" — `AGENTS.md:82`
- "| **ctx03** | `compile-build-package-v2/SKILL.md` | architecture + requirements | modular specification, tests, **V1** + **V2** | V1 (hardware refs), V2 (final spec) |" — `AGENTS.md:83`

## Menciones entre miembros

| desde | hacia | tipo | ubicación |
|---|---|---|---|
| define-problem | 10 skills dp-* | orquesta (tabla de skills y de pasos) | `SKILL_ctx00.md:49-60`, `SKILL_ctx00.md:75-83` |
| specify-requirements | 7 skills sr-* | orquesta (tabla de skills y flujo O1) | `SKILL_ctx01.md:47-55`, `SKILL_ctx01.md:57-73` |
| dp-order-material | dp-verify-consistency | espera su GREEN | `skills_ctx00/dp-order-material/SKILL.md:59` |
| dp-problem-objectives | dp-order-material, dp-verify-citations, dp-gap-search | espera / invoca | `skills_ctx00/dp-problem-objectives/SKILL.md:25-27` |
| dp-stakeholders-environment | dp-gap-search | invoca | `skills_ctx00/dp-stakeholders-environment/SKILL.md:25` |
| dp-boundary-scope | dp-verify-consistency, dp-gap-search | invoca | `skills_ctx00/dp-boundary-scope/SKILL.md:29-30` |
| dp-normative-sources | dp-verify-citations, dp-gap-search | invoca | `skills_ctx00/dp-normative-sources/SKILL.md:29-30` |
| dp-close-feedback | dp-gap-search, dp-verify-citations, dp-verify-consistency, dp-freeze-handoff | invoca / pasa el control | `skills_ctx00/dp-close-feedback/SKILL.md:23-24`, `:119` |
| dp-freeze-handoff | define-problem (devuelve datos), Ctx 01 (prohíbe arrancarlo) | pasa / menciona | `skills_ctx00/dp-freeze-handoff/SKILL.md:58-60`, `:82` |
| dp-gap-search | dp-normative-sources, consistency skill | menciona | `skills_ctx00/dp-gap-search/SKILL.md:32`, `:50` |
| dp-verify-consistency | dp-gap-search | lee criterios | `skills_ctx00/dp-verify-consistency/SKILL.md:19` |
| sr-gap-questions | sr-draft-items, sr-feedback-cycle | pasa datos derivables / sigue reglas de ronda | `skills_ctx01/sr-gap-questions/SKILL.md:30-31`, `:44` |
| sr-coverage-contrast | sr-draft-items | re-entra | `skills_ctx01/sr-coverage-contrast/SKILL.md:52` |
| sr-gate-check | sr-coverage-contrast | usa sus comandos | `skills_ctx01/sr-gate-check/SKILL.md:48-49` |
| sr-dee-report | sr-gate-check | espera su resultado | `skills_ctx01/sr-dee-report/SKILL.md:17` |
| sr-feedback-cycle | sr-improvement-plan, sr-draft-items, sr-gap-questions | pasa / menciona | `skills_ctx01/sr-feedback-cycle/SKILL.md:33`, `:48-49` |
| sr-improvement-plan | sr-feedback-cycle, sr-draft-items, Ctx 00 | espera / pasa / escala | `skills_ctx01/sr-improvement-plan/SKILL.md:16`, `:50-52` |
| sr-draft-items | sr-improvement-plan | espera | `skills_ctx01/sr-draft-items/SKILL.md:18` |
| ctx01 (ambos) | Ctx 00 (por archivos) | lee `results/ctx00/*` | `SKILL_ctx01.md:36`, `:59` |

Ningún miembro de ctx00 menciona a un miembro de ctx01 por id; solo `define-problem` y `dp-freeze-handoff` nombran "Ctx 01" como destino de salida. Ningún miembro de ctx01 nombra a `define-problem` ni a un `dp-*` por id; nombran "Ctx 00" y sus archivos.

## Rutas sin resolver (no existen en la carpeta)

| Ruta o referencia | Referenciada desde |
|---|---|
| `references/record-schema.md` | 21 líneas de ctx00 lo mencionan |
| `references/baseline-schema.md` | `SKILL_ctx00.md`, `dp-freeze-handoff` |
| `references/source-registry-schema.md` | `SKILL_ctx00.md`, `dp-normative-sources` |
| `references/sufficiency-checklist-s00.md`, `references/elicitation-guide.md` | `SKILL_ctx00.md`, `dp-close-feedback` |
| `references/item-schema.md`, `references/templates.md`, `references/records.md` | `SKILL_ctx01.md` y todas las sr-* |
| `pipeline-layout/SKILL.md`, `pipeline-layout/guardrails.md` | `SKILL_ctx00.md`, `SKILL_ctx01.md`, `sr-draft-items`, `AGENTS.md` |
| `PLAN` (§4, §9) | `SKILL_ctx01.md`, `sr-feedback-cycle` |
| `.agents/skills/mapurito/SKILL.md`, `.claude/skills/mapurito-claude/SKILL.md`, `.agents/mapurito/{layout.json,contracts/*.md,runtime/}`, `.claude/settings.json` | `AGENTS.md`, `SKILL_ctx01.md` |
| `define-problem/SKILL.md`, `specify-requirements/SKILL.md` | `AGENTS.md` (los archivos presentes son `SKILL_ctx00.md` y `SKILL_ctx01.md`) |
| `skills/<name>/SKILL.md` | `SKILL_ctx00.md` (la carpeta presente es `skills_ctx00/`) |
| `../../SKILL.md` | `dp-order-material`, `dp-close-feedback` (resuelve a la raíz del grupo, donde no hay `SKILL.md`) |
| `resolve-architecture-v2/SKILL.md`, `compile-build-package-v2/SKILL.md` | `AGENTS.md` |
| `results/ctx0N/*`, `inputs/`, `evals/`, `legacy/`, `02_contexto/` | salidas de ejecución o carpetas del repositorio real (no se esperan en este grupo) |

## Componentes faltantes o poco claros

- Los 8 archivos `references/*.md`, `pipeline-layout/` y `PLAN`: contienen los formatos compartidos (líneas de ítem, bloque de pregunta abierta, gramática de citas, plantilla del DEE, esquema del baseline).
- Las etapas ctx02 y ctx03 (nombradas en `AGENTS.md`).
- Los adaptadores de enrutamiento Mapurito y los contratos `.agents/mapurito/contracts/*`.
- El layout declarado (`skills/`, `SKILL.md`) no coincide con el recibido (`skills_ctx00/`, `SKILL_ctx00.md`).

## Decisión de frontera

Se incluyen los 19 miembros: forman una sola cadena declarada en `AGENTS.md` (ctx00 → ctx01). Las carpetas `input/group1(1)` y `input/group2` son otras entradas y no forman parte de este grupo. El límite no cambia el veredicto.
