# Card: dp-close-feedback

- **kind:** skill (sub-etapa 6 de Ctx 00)
- **path:** skills_ctx00/dp-close-feedback/SKILL.md
- **role:** Consolida el documento (secciones 9 a 11), verifica estructura, conduce hasta tres rondas de feedback humano y registra el log (sección 10); declara `not_approved` si no cierra.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "This is the only human review of the base flow." — `skills_ctx00/dp-close-feedback/SKILL.md:12`

## Triggers
- "Consolidates the document, checks its structure, leads the human feedback to zero open questions, and keeps the feedback log; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-close-feedback/SKILL.md:3`

## Inputs
- secciones 1–8 + respuestas del humano — kind: file + message; source: user; required
  - "- Sections 1 to 8 of `results/ctx00/problem-definition.md`, and the person's answers during feedback." — `skills_ctx00/dp-close-feedback/SKILL.md:16`
- `candidates.md` — kind: file; source: unspecified (lo alimentan las otras skills)
  - "2. Walk `../../references/sufficiency-checklist-s00.md` once and add each uncovered dimension to `results/ctx00/candidates.md`" — `skills_ctx00/dp-close-feedback/SKILL.md:23`
- literal `APROBAR` con nombre — kind: message; source: user
  - "ask the person to write `APROBAR` with their name, or to request adjustments, and present the document." — `skills_ctx00/dp-close-feedback/SKILL.md:26`

## Outputs
- `problem-definition.md` con once secciones — kind: file; consumer: member:dp-freeze-handoff
  - "`results/ctx00/problem-definition.md` with all eleven sections, every open question" — `skills_ctx00/dp-close-feedback/SKILL.md:109`
- `CONTEXT-ctx00.md` con `Status: not_approved` — kind: file; consumer: user / define-problem
  - "approved case, `results/ctx00/CONTEXT-ctx00.md` without a baseline." — `skills_ctx00/dp-close-feedback/SKILL.md:111`
- log de sección 10 con `FB-n/OQ-nn` — kind: file section; consumer: member:dp-freeze-handoff
  - "- each answer with its identifier `FB-n/OQ-nn`, its type (`content` or `forced`) and its text;" — `skills_ctx00/dp-close-feedback/SKILL.md:98`

## References
- `dp-freeze-handoff` — target kind: member; relation: hands_off_to; instructed: yes (solo con `APROBAR`)
  - "`../dp-freeze-handoff/SKILL.md`; without it the stage waits." — `skills_ctx00/dp-close-feedback/SKILL.md:119`
- `dp-gap-search` — target kind: member; relation: invokes; instructed: yes
  - "Then run `dp-gap-search` in full mode (initial pass)" — `skills_ctx00/dp-close-feedback/SKILL.md:23`
- `dp-verify-citations`, `dp-verify-consistency` — target kind: member; relation: invokes; instructed: yes
  - "3. Run `dp-verify-citations` and `dp-verify-consistency` (parts A, B and C) over the whole document." — `skills_ctx00/dp-close-feedback/SKILL.md:24`
- `define-problem` (`../../SKILL.md`) — target kind: member; relation: mentions (procedimiento de reinicio)
  - "input starts a new run through **Restart after a stopped stage** in `../../SKILL.md`." — `skills_ctx00/dp-close-feedback/SKILL.md:127`
- `AGENTS.md` principle 1 — target kind: file; relation: mentions
  - "(it overrides the minimum-viable decision of `AGENTS.md` principle 1 in this stage)" — `skills_ctx00/dp-close-feedback/SKILL.md:59`

## Orchestrates
- none (invoca otras skills pero no las secuencia como orquestador)

## Assumptions
- La aprobación es solo el literal `APROBAR` con nombre; el agente nunca la infiere — category: other
  - "Approval is only the person's literal `APROBAR` with their name; the agent never approves, never" — `skills_ctx00/dp-close-feedback/SKILL.md:66-67`
- Máximo tres rondas y dos re-ejecuciones de gap-search — category: order
  - "**Limits.** At most three feedback rounds; gap search re-runs at most twice" — `skills_ctx00/dp-close-feedback/SKILL.md:71`
- Los archivos de trabajo se preservan tras `not_approved` — category: state
  - "Preserve the working files" — `skills_ctx00/dp-close-feedback/SKILL.md:83`

## Vocabulary
- cierre forzado = directiva literal `CERRAR_FORZADO: OQ-nn`; "adjustments" sin token
  - "which is only the person's literal directive" — `skills_ctx00/dp-close-feedback/SKILL.md:50`
- `closed (answered)` / `closed (forced)`
  - "its question becomes `closed (forced)` and is never reformulated." — `skills_ctx00/dp-close-feedback/SKILL.md:59`

## Unknowns
- Plantillas "Final document layout", "Section 10 form", "CONTEXT template" (en `record-schema.md`, ausente).
- Cómo se numera una pregunta `contradiction` añadida por dp-verify-consistency tras la numeración de gap-search.
