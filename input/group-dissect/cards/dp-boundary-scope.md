# Card: dp-boundary-scope

- **kind:** skill (sub-etapa 4 de Ctx 00)
- **path:** skills_ctx00/dp-boundary-scope/SKILL.md
- **role:** Traza la frontera: entidades externas `EXT-nn` y alcance `SCP-nn` dentro/fuera con razón (sección 5).
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Draw the line between what the system does and what is left out." — `skills_ctx00/dp-boundary-scope/SKILL.md:10`
- "The agent never chooses the scope itself." — `skills_ctx00/dp-boundary-scope/SKILL.md:13-14`

## Triggers
- "Draws the boundary between what the system does and what is excluded, with external entities and scope; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-boundary-scope/SKILL.md:3`

## Inputs
- secciones 1–4 + `intake.md` — kind: file; source: unspecified; required
  - "- Sections 1 to 4 of `results/ctx00/problem-definition.md` and `results/ctx00/intake.md`." — `skills_ctx00/dp-boundary-scope/SKILL.md:18`
- `OBJ-nn` de la sección 3 — kind: field; source: unspecified (no nombra a dp-problem-objectives)
  - "3. List what is explicitly in scope as `SCP-nn` lines with `side: in`; each traces to one or more `OBJ-nn` of section 3 (`traces to`)." — `skills_ctx00/dp-boundary-scope/SKILL.md:25`

## Outputs
- sección 5 — kind: file section; consumer: unspecified; fields: `SCP-nn` (`side: in|out`, `traces to`, `reason`), `EXT-nn`
  - "Section 5 written: `SCP-nn` lines in scope (each tracing to an objective) and out" — `skills_ctx00/dp-boundary-scope/SKILL.md:42`
  - "4. List what is explicitly out of scope as `SCP-nn` lines with `side: out`; each carries its `reason`, citing the material or an objective." — `skills_ctx00/dp-boundary-scope/SKILL.md:26`

## References
- `dp-verify-consistency` — target kind: member; relation: invokes; instructed: yes
  - "7. Run `dp-verify-consistency` parts A and B over section 5." — `skills_ctx00/dp-boundary-scope/SKILL.md:29`
- `dp-gap-search` — target kind: member; relation: invokes; instructed: yes
  - "8. Run `dp-gap-search` in section mode over section 5." — `skills_ctx00/dp-boundary-scope/SKILL.md:30`

## Orchestrates
- none

## Assumptions
- La lista de exclusiones no se rellena sin fundamento; si no hay, se plantea la pregunta — category: other
  - "- Do not leave the exclusions empty without raising the open question, nor pad them with unfounded ones." — `skills_ctx00/dp-boundary-scope/SKILL.md:63`
- Un elemento no puede estar a ambos lados — category: state
  - "- Do not put one item on both sides, nor write an `in` item with no `traces to`." — `skills_ctx00/dp-boundary-scope/SKILL.md:64`

## Vocabulary
- `SCP-nn` con `side: in` / `side: out`
  - "`SCP` numbers run in one sequence across both sides, in the order written, with no gaps and no reuse." — `skills_ctx00/dp-boundary-scope/SKILL.md:26`

## Unknowns
- Formato exacto de líneas `EXT-nn` (en `record-schema.md`, ausente).
