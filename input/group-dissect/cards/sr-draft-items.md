# Card: sr-draft-items

- **kind:** skill (01.2–01.5 de Ctx 01)
- **path:** skills_ctx01/sr-draft-items/SKILL.md
- **role:** Redacta los ítems tipados (REQ, LIM, AC, DFR) con procedencia marcada y cita literal; adopta guardrails sembrados; ejecuta las filas de un plan de mejora aprobado.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "also executes the rows of an approved improvement plan (and only those rows)." — `skills_ctx01/sr-draft-items/SKILL.md:12`

## Triggers
- "Drafts the typed items of Ctx 01 — disposition of transferred material, limits, requirements, acceptance criteria and controlled deferrals — each with marked provenance and citation; loaded by specify-requirements at 01.2–01.5, not invoked directly." — `skills_ctx01/sr-draft-items/SKILL.md:3`

## Inputs
- `problem-baseline.json`, `intake.md`, `record.json` — kind: files; source: unspecified; required
  - "- `results/ctx00/problem-baseline.json`, `results/ctx00/intake.md` (the text of each `STM`) and `results/ctx01/record.json`." — `skills_ctx01/sr-draft-items/SKILL.md:16`
- `improvement-plan.md` — kind: file; source: member:sr-improvement-plan; optional (solo en ronda de feedback)
  - "- In a feedback round, `results/ctx01/rounds/O<n>/improvement-plan.md` from `sr-improvement-plan`." — `skills_ctx01/sr-draft-items/SKILL.md:18`
- `pipeline-layout/guardrails.md` — kind: file; source: external (ausente); required
  - "First adopt each guardrail of" — `skills_ctx01/sr-draft-items/SKILL.md:22`

## Outputs
- objetos en `record.json.items` (`REQ`/`LIM`/`AC`/`DFR`), `discards`, `exclusions`, `downgrades` — kind: file; consumer: unspecified; fields: `deriva_de`, `procedencia`, `cita`, `sembrado`
  - "Append or edit objects in `results/ctx01/record.json.items`, with `discards`, `exclusions` and" — `skills_ctx01/sr-draft-items/SKILL.md:59`
- evento `items_drafted` — kind: event; consumer: unspecified
  - "`downgrades` populated as above. Emit `items_drafted` with the ids written or" — `skills_ctx01/sr-draft-items/SKILL.md:60`

## References
- `sr-improvement-plan` — target kind: member; relation: expects_from; instructed: yes
  - "- In a feedback round, `results/ctx01/rounds/O<n>/improvement-plan.md` from `sr-improvement-plan`." — `skills_ctx01/sr-draft-items/SKILL.md:18`
- `references/item-schema.md` — target kind: file (ausente)
  - "- `references/item-schema.md` for fields, provenance, EARS/AC forms and codes." — `skills_ctx01/sr-draft-items/SKILL.md:17`

## Orchestrates
- none

## Assumptions
- Orden de dependencia, sin reordenar — category: order
  - "## Procedure (dependency order; do not reorder)" — `skills_ctx01/sr-draft-items/SKILL.md:20`
- Una LIM nunca es `propuesto`; sin valor en el corpus la brecha se vuelve pregunta — category: state
  - "with no value in the corpus there is no LIM, and the gap becomes a question." — `skills_ctx01/sr-draft-items/SKILL.md:39`
- `declarado` solo si valor, unidad y operador están en la cita — category: other
  - "Mark `declarado` only when the value, unit and operator all appear in the literal" — `skills_ctx01/sr-draft-items/SKILL.md:53`

## Vocabulary
- `declarado` / `derivado` / `propuesto`
  - "`cita`. Otherwise mark `derivado` (computed from cited material) or `propuesto`" — `skills_ctx01/sr-draft-items/SKILL.md:54`
- `deriva_de`, `sembrado`
  - "Every transferred statement ends adopted (a REQ names it" — `skills_ctx01/sr-draft-items/SKILL.md:34`

## Unknowns
- Si debe aceptar candidatos de omisión de sr-coverage-contrast como entrada (no los nombra).
- Qué hace cuando una nueva LIM sin valor aparece en O3–O6, donde no se permiten preguntas nuevas.
