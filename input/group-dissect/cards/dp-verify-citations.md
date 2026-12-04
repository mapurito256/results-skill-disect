# Card: dp-verify-citations

- **kind:** skill (transversal de Ctx 00)
- **path:** skills_ctx00/dp-verify-citations/SKILL.md
- **role:** Verifica que cada cita del documento sea literal contra el enunciado o la fuente a la que apunta; devuelve GREEN o FAIL.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Confirm that every citation in the document quotes exactly what it points to," — `skills_ctx00/dp-verify-citations/SKILL.md:10`

## Triggers
- "Verifies that every citation in the document is literal against the statement or source it points to; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-verify-citations/SKILL.md:3`

## Inputs
- parte del documento en alcance — kind: file section; source: unspecified (quien lo invoca fija el alcance); required
  - "- The part of `results/ctx00/problem-definition.md` in the verification scope (the sections just written, or the whole document at closure and in each feedback round)." — `skills_ctx00/dp-verify-citations/SKILL.md:16`
- `sources/SRC-nn.md` — kind: file; source: unspecified (no nombra a dp-normative-sources)
  - "- `results/ctx00/sources/SRC-nn.md` for `SRC-nn` quotes." — `skills_ctx00/dp-verify-citations/SKILL.md:18`
- sección 10 para respuestas `FB-n/OQ-nn` — kind: file section
  - "- Section 10 of the document for `FB-n/OQ-nn` answers." — `skills_ctx00/dp-verify-citations/SKILL.md:19`

## Outputs
- veredicto GREEN/FAIL en la sección 10 — kind: file section; consumer: member:define-problem / dp-close-feedback (implícito)
  - "A `GREEN` or `FAIL` verdict recorded in section 10, with the failing citations" — `skills_ctx00/dp-verify-citations/SKILL.md:38`

## References
- `define-problem` (Stop rule 3) — target kind: member; relation: mentions
  - "The orchestrator allows three correction attempts; if it still" — `skills_ctx00/dp-verify-citations/SKILL.md:51`
- `record-schema.md` — target kind: file (ausente)
  - "- `../../references/record-schema.md` for **Citation grammar** and **Matching rule**." — `skills_ctx00/dp-verify-citations/SKILL.md:20`

## Orchestrates
- none

## Assumptions
- La verificación es independiente si hay subagentes; si no, en línea con tabla de evidencia — category: environment
  - "1. Run this verification in a context independent from the one that wrote the sections when the environment offers subagents; otherwise run it in the same context" — `skills_ctx00/dp-verify-citations/SKILL.md:24`
- No hay verde parcial — category: other
  - "One failed citation is `FAIL`; there is no partial green." — `skills_ctx00/dp-verify-citations/SKILL.md:31`

## Vocabulary
- cuatro formas de cita (cita-texto STM, ancla STM, cita-texto SRC, cita FB)
  - "2. List every citation inside the verification scope, in each of the four forms of **Citation grammar**." — `skills_ctx00/dp-verify-citations/SKILL.md:25`

## Unknowns
- Gramática de citas y regla de coincidencia (en `record-schema.md`, ausente).
