# Card: sr-feedback-cycle

- **kind:** skill (entre salidas, Ctx 01)
- **path:** skills_ctx01/sr-feedback-cycle/SKILL.md
- **role:** Lee el formulario de respuesta, aplica la tabla de rondas, cierra preguntas (con cierre forzado automático en O3) y limita la etapa a seis salidas.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Lead the rounds. Read the person's answers and themes, enforce the round table," — `skills_ctx01/sr-feedback-cycle/SKILL.md:10`

## Triggers
- "Reads a round's feedback form, drives the outputs through the round table, forces closure of open questions at O3, and caps the stage at six outputs; loaded by specify-requirements between outputs, not invoked directly." — `skills_ctx01/sr-feedback-cycle/SKILL.md:3`

## Inputs
- `response-form.md` — kind: file; source: user (llenado); required
  - "- `results/ctx01/rounds/O<n>/response-form.md` (the person's answers by `Q-id`, themes by" — `skills_ctx01/sr-feedback-cycle/SKILL.md:17`
- `state.json` — kind: file; source: unspecified; required
  - "- `results/ctx01/state.json` for the round and question-run counters." — `skills_ctx01/sr-feedback-cycle/SKILL.md:19`

## Outputs
- `state.json` actualizado, `OQ` cerradas/convertidas en `record.json`, lista clasificada de respuestas y temas — kind: files + value; consumer: member:sr-improvement-plan
  - "Updated `results/ctx01/state.json`; closed/converted `OQ` objects in `results/ctx01/record.json`; a classified" — `skills_ctx01/sr-feedback-cycle/SKILL.md:63`
  - "list of answers and themes passed to `sr-improvement-plan`." — `skills_ctx01/sr-feedback-cycle/SKILL.md:64`

## References
- `sr-improvement-plan` — target kind: member; relation: hands_off_to; instructed: yes
  - "4. Hand every answer and every theme to `sr-improvement-plan`; it writes the plan" — `skills_ctx01/sr-feedback-cycle/SKILL.md:48`
- `sr-draft-items` — target kind: member; relation: mentions (ejecuta las filas del plan)
  - "before any item is touched. Only `sr-draft-items` then executes its rows." — `skills_ctx01/sr-feedback-cycle/SKILL.md:49`
- `sr-gap-questions` — target kind: member; relation: mentions
  - "- New questions only in the runs that produce O1 and O2 (`sr-gap-questions`)," — `skills_ctx01/sr-feedback-cycle/SKILL.md:33`
- orquestador (`specify-requirements`) — target kind: member; relation: hands_off_to (APROBAR → congelado)
  - "`APROBAR` → hand to the orchestrator's freeze (all gates must pass, zero open OQ," — `skills_ctx01/sr-feedback-cycle/SKILL.md:56`
- `PLAN §4` — target kind: file (ausente)
  - "## The round table (identical to the orchestrator and PLAN §4)" — `skills_ctx01/sr-feedback-cycle/SKILL.md:22`

## Orchestrates
- none

## Assumptions
- Esta skill es dueña de la tabla de rondas y no debe divergir del orquestador — category: order
  - "outputs. This skill owns the round table; it must not diverge from the" — `skills_ctx01/sr-feedback-cycle/SKILL.md:12`
- En O3 se cierran por la fuerza todas las `OQ` abiertas, sin directiva humana en el texto — category: state
  - "3. **Forced closure at O3.** When the output being prepared is O3, every still-open" — `skills_ctx01/sr-feedback-cycle/SKILL.md:45`
  - "`OQ` is closed as a forced assumption, with an owner and a closure criterion," — `skills_ctx01/sr-feedback-cycle/SKILL.md:46`

## Vocabulary
- `Q-id` / `T-id`; `APROBAR` / `AJUSTAR` / `DETENER` como decisión humana
  - "`AJUSTAR` → run the improvement plan and produce the next output." — `skills_ctx01/sr-feedback-cycle/SKILL.md:58`
- "forced closure" para el caso con directiva y para el caso automático de O3
  - "2. Close questions. A content answer closes its `OQ` as answered and feeds a row" — `skills_ctx01/sr-feedback-cycle/SKILL.md:43`

## Unknowns
- Quién es el "owner" de una suposición forzada en O3.
- Cómo se expresa una cierre forzado en el formulario de respuesta (en `templates.md`, ausente).
