# Card: dp-gap-search

- **kind:** skill (transversal de Ctx 00)
- **path:** skills_ctx00/dp-gap-search/SKILL.md
- **role:** Decide qué ausencias son brechas reales y las convierte en preguntas abiertas (`CAND-nn` en modo sección; `OQ-nn` en modo completo); re-ejecutable.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Turn the gaps in the input material into open questions — only the real ones." — `skills_ctx00/dp-gap-search/SKILL.md:10`

## Triggers
- "Decides which real gaps in the material become open questions and which are not, as a re-runnable pass; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-gap-search/SKILL.md:3`

## Inputs
- `problem-definition.md` (secciones escritas hasta ahora) — kind: file; source: unspecified; required
  - "- The current `results/ctx00/problem-definition.md` (the sections written so far, or all of them)." — `skills_ctx00/dp-gap-search/SKILL.md:17`
- `candidates.md` — kind: file; source: unspecified; optional (solo modo completo)
  - "- `results/ctx00/candidates.md`, the working list of candidates (full mode)." — `skills_ctx00/dp-gap-search/SKILL.md:19`
- log de sección 10 en re-ejecución — kind: file section; source: member:dp-close-feedback (implícito)
  - "- In a re-run, the feedback log in section 10." — `skills_ctx00/dp-gap-search/SKILL.md:20`

## Outputs
- líneas `CAND-nn` en `candidates.md` o "No gaps identified…" — kind: file; consumer: member:dp-gap-search (modo completo)
  - "1. **Section mode** — run when a sub-stage finishes its section." — `skills_ctx00/dp-gap-search/SKILL.md:56`
  - "Section mode: candidate lines in `results/ctx00/candidates.md`, or `No gaps identified…`" — `skills_ctx00/dp-gap-search/SKILL.md:67`
- bloques `OQ-nn` en la sección 8 — kind: file section; consumer: member:dp-close-feedback / dp-freeze-handoff (implícito)
  - "write the survivors as **Open-question block**s in section 8 of the document, numbered `OQ-nn` in order from 01." — `skills_ctx00/dp-gap-search/SKILL.md:57`
- enunciado `[R]` con cita para una brecha resoluble por fuente — kind: file section; consumer: unspecified
  - "Find it, verify it, and write it into the document as a statement marked `[R]` (derived from a verified source) with its citation. Do not raise an open question for it." — `skills_ctx00/dp-gap-search/SKILL.md:50`

## References
- `dp-normative-sources` — target kind: member; relation: mentions; instructed: no
  - "an obligation not named in the material stays `suggested` per `dp-normative-sources`." — `skills_ctx00/dp-gap-search/SKILL.md:50`
- consistency skill (`dp-verify-consistency`) — target kind: member; relation: mentions
  - "A `contradiction` is raised by the consistency skill, not here." — `skills_ctx00/dp-gap-search/SKILL.md:32`
- `record-schema.md` — target kind: file (ausente)
  - "1. **Four fields.** The question has the four fields of the **Open-question block** in `record-schema.md`." — `skills_ctx00/dp-gap-search/SKILL.md:28`

## Orchestrates
- none

## Assumptions
- No hay cuota de preguntas — category: other
  - "There is no minimum. Generate exactly the questions the material needs — not" — `skills_ctx00/dp-gap-search/SKILL.md:36`
- El contador de re-ejecuciones vive en la sección 10 y esta skill lo incrementa — category: state
  - "4. In a re-run, read the gap-search re-run counter in section 10, and increment it: this is re-run 1 of 2 after round 1, re-run 2 of 2 after round 2." — `skills_ctx00/dp-gap-search/SKILL.md:63`

## Vocabulary
- `CAND-nn` vs `OQ-nn`
  - "append each candidate question to `results/ctx00/candidates.md` as the next `CAND-nn` **Candidate line**" — `skills_ctx00/dp-gap-search/SKILL.md:56`
- tipos `information` / `precision` / `normative`
  - "`precision` (present but ambiguous wording) or `normative` (a source not provided is needed)." — `skills_ctx00/dp-gap-search/SKILL.md:32`

## Unknowns
- Cómo se obtiene y registra la fuente (`SRC-nn` + snapshot) de una brecha "source-resolvable" encontrada fuera del paso 5.
