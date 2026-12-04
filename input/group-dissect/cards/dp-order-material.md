# Card: dp-order-material

- **kind:** skill (sub-etapa 1 de Ctx 00)
- **path:** skills_ctx00/dp-order-material/SKILL.md
- **role:** Aplana el material, lo numera en enunciados inmutables `STM-nn` y clasifica cada uno en la sección 1; copia las sugerencias de solución a la sección 7.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Turn the readable input material into one numbered statement per line, each citable by a" — `skills_ctx00/dp-order-material/SKILL.md:10`

## Triggers
- "Flattens, numbers and classifies the input material into immutable numbered statements and section 1 of the document; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-order-material/SKILL.md:3`

## Inputs
- `input material` — kind: file; source: user; format: "any format, converted to plain text or Markdown"; required
  - "- The input material in any format, converted to plain text or Markdown." — `skills_ctx00/dp-order-material/SKILL.md:17`
  - "- One or several inputs selected through the common input-selection contract;" — `skills_ctx00/dp-order-material/SKILL.md:18`
- `record-schema.md` — kind: file; source: unspecified (no está en el grupo)
  - "- `../../references/record-schema.md` for **Identifiers**, **Item lines**, **Classification categories (section 1)** and **Provenance marks**." — `skills_ctx00/dp-order-material/SKILL.md:20`

## Outputs
- `intake.md` — kind: file; consumer: unspecified ("later citation"); fields: `Total statements: N`, `- STM-nn · <literal text>`; format: md
  - "A numbered, immutable `results/ctx00/intake.md` with its `Total statements: N` line," — `skills_ctx00/dp-order-material/SKILL.md:52`
  - "3. Number each statement and write the number into the file as `- STM-nn · <literal text>`." — `skills_ctx00/dp-order-material/SKILL.md:37`
- sección 1 de `problem-definition.md` — kind: file section; consumer: unspecified
  - "and section 1 of `results/ctx00/problem-definition.md` with every statement classified" — `skills_ctx00/dp-order-material/SKILL.md:53`
- líneas `SOL-nn` en la sección 7 — kind: file section; consumer: unspecified ("later steps")
  - "later steps reuse that line and never add a second one for the same fragment." — `skills_ctx00/dp-order-material/SKILL.md:44`
- candidatos en `candidates.md` por contenido ilegible — kind: file; consumer: unspecified
  - "candidate in `results/ctx00/candidates.md` with origin `absence: unreadable" — `skills_ctx00/dp-order-material/SKILL.md:30`

## References
- `dp-verify-consistency` — target kind: member; relation: expects_from; instructed: yes (condición de salida)
  - "and `dp-verify-consistency` part A over section 1 is `GREEN`." — `skills_ctx00/dp-order-material/SKILL.md:59`
- `define-problem` (`../../SKILL.md`) — target kind: member; relation: mentions
  - "a restart is a new run with a new `intake.md` (**Restart after a stopped stage** in `../../SKILL.md`), never an edit of this one." — `skills_ctx00/dp-order-material/SKILL.md:42`
- `common input-selection contract` — target kind: file (externo, sin ruta)
  - "- One or several inputs selected through the common input-selection contract;" — `skills_ctx00/dp-order-material/SKILL.md:18`

## Orchestrates
- none

## Assumptions
- El numerado es definitivo; nada posterior lo edita — category: state
  - "citation depends on this numbering, so it is written once and never changed." — `skills_ctx00/dp-order-material/SKILL.md:13`
  - "5. Immutability: once numbering is finished, never edit `results/ctx00/intake.md`." — `skills_ctx00/dp-order-material/SKILL.md:42`
- El material llega convertido a texto/Markdown (quién lo convierte no se dice) — category: tooling
  - "- The input material in any format, converted to plain text or Markdown." — `skills_ctx00/dp-order-material/SKILL.md:17`

## Vocabulary
- `STM-nn` — enunciado numerado e inmutable
  - "3. Number each statement and write the number into the file as `- STM-nn · <literal text>`." — `skills_ctx00/dp-order-material/SKILL.md:37`
- `discard: solution` / `discard: noise`
  - "A statement that is entirely a solution suggestion is discarded as `discard: solution`." — `skills_ctx00/dp-order-material/SKILL.md:44`

## Unknowns
- Los nombres exactos de las categorías de la sección 1 (definidos en `record-schema.md`, ausente).
- Quién convierte formatos no textuales a Markdown.
