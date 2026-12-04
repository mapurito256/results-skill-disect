# Card: dp-problem-objectives

- **kind:** skill (sub-etapa 2 de Ctx 00)
- **path:** skills_ctx00/dp-problem-objectives/SKILL.md
- **role:** Escribe el problema (sección 2) y los objetivos `OBJ-nn` con su medida de éxito sin umbral (sección 3).
- **entry point:** no — "not invoked directly"

## Stated purpose
- "State the problem in one sentence and the objectives of the system, and give" — `skills_ctx00/dp-problem-objectives/SKILL.md:10`

## Triggers
- "Writes the problem statement and the objectives with their success measures; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-problem-objectives/SKILL.md:3`

## Inputs
- sección 1 + `intake.md` — kind: file; source: unspecified (no nombra a dp-order-material como productor de la sección 1); required
  - "- Section 1 of `results/ctx00/problem-definition.md` (the classified statements) and `results/ctx00/intake.md`." — `skills_ctx00/dp-problem-objectives/SKILL.md:16`
- línea `SOL-nn` de la sección 7 — kind: file section; source: member:dp-order-material
  - "`dp-order-material` already copied the solution fragment to section 7" — `skills_ctx00/dp-problem-objectives/SKILL.md:25`

## Outputs
- secciones 2 y 3 — kind: file section; consumer: unspecified; fields: `OBJ-nn`, measure (what, definition, unit, reference point, sense)
  - "Section 2 (the problem) and section 3 (`OBJ-nn` lines with success measures)" — `skills_ctx00/dp-problem-objectives/SKILL.md:35`
  - "3. For each `OBJ-nn` write one success measure, on the line under it, with these fields: what is measured, operational definition, unit, reference point, and sense" — `skills_ctx00/dp-problem-objectives/SKILL.md:23`

## References
- `dp-verify-citations` — target kind: member; relation: invokes; instructed: yes
  - "6. Run `dp-verify-citations` over sections 2 and 3." — `skills_ctx00/dp-problem-objectives/SKILL.md:26`
- `dp-gap-search` — target kind: member; relation: invokes; instructed: yes
  - "7. Run `dp-gap-search` in section mode over sections 2 and 3." — `skills_ctx00/dp-problem-objectives/SKILL.md:27`
- `dp-order-material` — target kind: member; relation: expects_from; instructed: yes
  - "`dp-order-material` already copied the solution fragment to section 7" — `skills_ctx00/dp-problem-objectives/SKILL.md:25`

## Orchestrates
- none

## Assumptions
- Sin umbral en las medidas (el umbral pertenece a la etapa siguiente) — category: order
  - "- Do not write a threshold, target or limit in any measure." — `skills_ctx00/dp-problem-objectives/SKILL.md:58`
- El propósito, alcance y prioridades son del humano — category: other
  - "- Do not decide the purpose, scope or priorities: they are the person's." — `skills_ctx00/dp-problem-objectives/SKILL.md:60`

## Vocabulary
- Marcas de procedencia `[P]`, `[R]`, `[D]`
  - "Anything you chose that is not in the material is `[P]` and is set apart visually; anything derived from cited material is `[R]`; anything quoted is `[D]` with its citation." — `skills_ctx00/dp-problem-objectives/SKILL.md:24`
- `unspecified (CAND-nn)` en un campo de medida
  - "write `unspecified (CAND-nn)` in that field, naming the candidate you raise through `dp-gap-search`" — `skills_ctx00/dp-problem-objectives/SKILL.md:24`

## Unknowns
- Los nombres de claves JSON de los campos de la medida (viven en `record-schema.md`/`baseline-schema.md`, ausentes).
