# Card: sr-gap-questions

- **kind:** skill (01.1 y 01.6 de Ctx 01)
- **path:** skills_ctx01/sr-gap-questions/SKILL.md
- **role:** Decide qué ausencias del input son brechas reales mediante tres pruebas anti-sesgo; levanta como máximo 8 `OQ` por ejecución y guarda el resto en `not_asked`.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Turn absences in the material into open questions — only the real ones." — `skills_ctx01/sr-gap-questions/SKILL.md:10`

## Triggers
- "Decides which absences in the Ctx 01 input are real gaps that become open questions, applying three anti-bias tests so no gap is invented; loaded by specify-requirements at 01.1 and 01.6, not invoked directly." — `skills_ctx01/sr-gap-questions/SKILL.md:3`

## Inputs
- `problem-baseline.json` + `intake.md` — kind: files; source: unspecified (no nombra a dp-freeze-handoff); required
  - "- `results/ctx00/problem-baseline.json` (objectives, scope, stakeholders, environment," — `skills_ctx01/sr-gap-questions/SKILL.md:17`
- `record.json` — kind: file; source: unspecified; optional (solo pasada 01.6)
  - "- `results/ctx01/record.json` for what has already been drafted (used only in the 01.6 pass)." — `skills_ctx01/sr-gap-questions/SKILL.md:19`

## Outputs
- objetos `OQ` y `not_asked` en `record.json` — kind: file; consumer: unspecified
  - "In `results/ctx01/record.json`: `items` gains the raised `OQ` objects; `not_asked` gains the" — `skills_ctx01/sr-gap-questions/SKILL.md:51`
- evento `questions_raised` — kind: event; consumer: unspecified
  - "6. Emit `questions_raised` with the asked ids and the `not_asked` count." — `skills_ctx01/sr-gap-questions/SKILL.md:47`

## References
- `sr-draft-items` — target kind: member; relation: hands_off_to (datos derivables); instructed: yes
  - "the doubt, cite that reading and discard `derivable`; the datum is then drafted" — `skills_ctx01/sr-gap-questions/SKILL.md:30`
  - "by `sr-draft-items`, not asked." — `skills_ctx01/sr-gap-questions/SKILL.md:31`
- `sr-feedback-cycle` — target kind: member; relation: expects_from (reglas de ronda); instructed: yes
  - "5. In the 01.6 re-run, respect the round rules of `sr-feedback-cycle`: never" — `skills_ctx01/sr-gap-questions/SKILL.md:44`
- `references/item-schema.md` — target kind: file (ausente)
  - "- `references/item-schema.md` for the `OQ` fields and the question discard codes." — `skills_ctx01/sr-gap-questions/SKILL.md:20`

## Orchestrates
- none

## Assumptions
- Tope de 8 preguntas por ejecución; ninguna pregunta nueva en O3–O6 — category: order
  - "3. Rank survivors by impact. Raise at most 8 as `OQ` this run; record the rest in" — `skills_ctx01/sr-gap-questions/SKILL.md:41`
  - "- Do not raise more than 8 questions in a run, and do not raise any new question" — `skills_ctx01/sr-gap-questions/SKILL.md:60`
- Algo que el agente puede derivar se redacta, no se pregunta — category: other
  - "3. **Not decidable by the agent.** If a reasonable reading of the source answers" — `skills_ctx01/sr-gap-questions/SKILL.md:29`

## Vocabulary
- `OQ` con `estado: abierta`; códigos de descarte `already-stated`, `no-impact`, `derivable`
  - "4. Each raised `OQ` carries its four descriptive fields and `estado: abierta`." — `skills_ctx01/sr-gap-questions/SKILL.md:43`

## Unknowns
- Si el tope de 8 cuenta por invocación (01.1 y 01.6) o por salida; "run" no se define.
- Campos de `OQ` y códigos (en `item-schema.md`, ausente).
