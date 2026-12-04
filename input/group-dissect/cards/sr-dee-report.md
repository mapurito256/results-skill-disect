# Card: sr-dee-report

- **kind:** skill (tras el gate, Ctx 01)
- **path:** skills_ctx01/sr-dee-report/SKILL.md
- **role:** Escribe el DEE de seis secciones y el formulario de respuesta vacío que la persona completa.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Produce the single document a person reads in the stage — the DEE — and the" — `skills_ctx01/sr-dee-report/SKILL.md:10`

## Triggers
- "Writes the Stage Delivery Document (DEE 01) for an output and the response form the person fills, from the record and the gate result; loaded by specify-requirements after the gate, not invoked directly." — `skills_ctx01/sr-dee-report/SKILL.md:3`

## Inputs
- `record.json`, `state.json` y el resultado del gate — kind: files + value; source: member:sr-gate-check (el resultado del gate); required
  - "- `results/ctx01/record.json`, `results/ctx01/state.json` and the gate result from `sr-gate-check`." — `skills_ctx01/sr-dee-report/SKILL.md:17`
- `templates.md` — kind: file; source: unspecified (ausente)
  - "- `references/templates.md` for the DEE and the response-form layouts." — `skills_ctx01/sr-dee-report/SKILL.md:18`

## Outputs
- `rounds/O<n>/dee.md` y `response-form.md` — kind: files; consumer: user → member:sr-feedback-cycle (implícito vía el humano)
  - "`results/ctx01/rounds/O<n>/dee.md` (six sections, from the template) and" — `skills_ctx01/sr-dee-report/SKILL.md:49`
  - "`results/ctx01/rounds/O<n>/response-form.md` (empty, for the person)." — `skills_ctx01/sr-dee-report/SKILL.md:50`
- sección 5 del DEE "Gate result" — kind: file section
  - "- **5 Gate result** — the seven gate rows with cited evidence, the per-anchor" — `skills_ctx01/sr-dee-report/SKILL.md:36`
- sección 6 "Pending decision"
  - "- **6 Pending decision** — the four human questions and the computed verdict," — `skills_ctx01/sr-dee-report/SKILL.md:39`
- evento `dee_emitted`
  - "4. Emit `dee_emitted` with the DEE path and the candidate hash." — `skills_ctx01/sr-dee-report/SKILL.md:45`

## References
- `sr-gate-check` — target kind: member; relation: expects_from; instructed: yes
  - "- `results/ctx01/record.json`, `results/ctx01/state.json` and the gate result from `sr-gate-check`." — `skills_ctx01/sr-dee-report/SKILL.md:17`

## Orchestrates
- none

## Assumptions
- El DEE es la única narrativa que ve la persona por salida — category: other
  - "`results/ctx01/events.jsonl`, not in prose; the DEE is the only narrative the person sees per" — `skills_ctx01/sr-dee-report/SKILL.md:12`
- La persona firma; el agente no decide el veredicto — category: other
  - "- Do not decide the verdict or sign; the person signs." — `skills_ctx01/sr-dee-report/SKILL.md:57`

## Vocabulary
- `Q-id` para cada `OQ` abierta; `APROBAR` / `AJUSTAR` como petición de firma
  - "listing each open `OQ` as a `Q-id` to answer and leaving the themes open." — `skills_ctx01/sr-dee-report/SKILL.md:44`
  - "with the request to sign `APROBAR` or `AJUSTAR`." — `skills_ctx01/sr-dee-report/SKILL.md:40`

## Unknowns
- Dónde está almacenado "the gate result" que consume (no se nombra archivo).
- Si el DEE debe pedir confirmación de una fila `relaxation` (no se menciona).
