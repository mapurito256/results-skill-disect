# Card: sr-improvement-plan

- **kind:** skill (tras el feedback, Ctx 01)
- **path:** skills_ctx01/sr-improvement-plan/SKILL.md
- **role:** Construye el plan de mejora de una ronda (una fila por respuesta y por tema) antes de tocar ítems; clasifica cada cambio como R0 (escalar), R1 o R2; marca `relaxation`.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "set. Only `sr-draft-items` executes the plan's rows." — `skills_ctx01/sr-improvement-plan/SKILL.md:12`

## Triggers
- "Builds the improvement plan for a feedback round — one row per answer and per theme, with destination, change, provenance, re-entry sub-stage, impact set and disposition — before any item is touched, escalating changes that cross a frozen Ctx 00 boundary; loaded by specify-requirements after feedback, not invoked directly." — `skills_ctx01/sr-improvement-plan/SKILL.md:3`

## Inputs
- respuestas (`Q-id`) y temas (`T-id`) clasificados — kind: value; source: member:sr-feedback-cycle; required
  - "- The classified answers (`Q-id`) and themes (`T-id`) from `sr-feedback-cycle`." — `skills_ctx01/sr-improvement-plan/SKILL.md:16`
- `record.json` y `problem-baseline.json` — kind: files; source: unspecified
  - "- `results/ctx01/record.json` (for `deriva_de` chains) and `results/ctx00/problem-baseline.json`" — `skills_ctx01/sr-improvement-plan/SKILL.md:17`

## Outputs
- `improvement-plan.md` — kind: file; consumer: member:sr-draft-items; fields: destination, change, provenance, re-entry sub-stage, impact set, class, marks, disposition, reason
  - "`results/ctx01/rounds/O<n>/improvement-plan.md`: a table with columns destination, change," — `skills_ctx01/sr-improvement-plan/SKILL.md:43`
  - "provenance, re-entry sub-stage, impact set, class (`R0`/`R1`/`R2`), marks" — `skills_ctx01/sr-improvement-plan/SKILL.md:44`
- filas `relaxation` — kind: field; consumer: "the DEE" (no nombra a sr-dee-report)
  - "mark the row `relaxation`; the DEE then requests explicit confirmation." — `skills_ctx01/sr-improvement-plan/SKILL.md:35`
- cambios `R0` — kind: escalation; consumer: Ctx 00 (sin mecanismo descrito)
  - "- Do not apply an `R0` change; escalate it to Ctx 00." — `skills_ctx01/sr-improvement-plan/SKILL.md:52`
- evento `improvement_planned`
  - "8. Emit `improvement_planned` with the plan path and the row count by disposition." — `skills_ctx01/sr-improvement-plan/SKILL.md:39`

## References
- `sr-feedback-cycle` — target kind: member; relation: expects_from; instructed: yes
  - "- The classified answers (`Q-id`) and themes (`T-id`) from `sr-feedback-cycle`." — `skills_ctx01/sr-improvement-plan/SKILL.md:16`
- `sr-draft-items` — target kind: member; relation: hands_off_to; instructed: yes
  - "- Do not edit any item here; the plan is written first and `sr-draft-items`" — `skills_ctx01/sr-improvement-plan/SKILL.md:50`
- Ctx 00 — target kind: member (define-problem); relation: hands_off_to (escalación); instructed: yes
  - "- Do not apply an `R0` change; escalate it to Ctx 00." — `skills_ctx01/sr-improvement-plan/SKILL.md:52`

## Orchestrates
- none

## Assumptions
- Tras el plan se vuelve a correr la compuerta completa — category: order
  - "7. After the plan, the whole gate is re-run (not only the impact set)." — `skills_ctx01/sr-improvement-plan/SKILL.md:38`
- R1 y R2 son clases que se quedan dentro de Ctx 01 — category: other
  - "`R1` or `R2` and stays within Ctx 01." — `skills_ctx01/sr-improvement-plan/SKILL.md:33`

## Vocabulary
- `R0` / `R1` / `R2` como clases de ajuste
  - "the Ctx 00 boundary, classify it `R0`: escalate, do not apply. Otherwise it is" — `skills_ctx01/sr-improvement-plan/SKILL.md:32`
- `relaxation`
  - "- `references/item-schema.md` for the adjustment classes and the `relaxation` mark." — `skills_ctx01/sr-improvement-plan/SKILL.md:19`

## Unknowns
- Cómo viaja una escalación R0 hasta Ctx 00 y quién la recibe.
- Definición de las clases de ajuste (en `item-schema.md`, ausente).
