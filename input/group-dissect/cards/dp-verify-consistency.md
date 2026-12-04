# Card: dp-verify-consistency

- **kind:** skill (transversal de Ctx 00)
- **path:** skills_ctx00/dp-verify-consistency/SKILL.md
- **role:** Audita la coherencia: Parte A (bloquea: cada STM una vez, sin doble clasificación, sin ítem a ambos lados del alcance), B (magnitudes, aviso), C (contradicciones, van al humano).
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Catch the ways the document can contradict itself or the material: a statement" — `skills_ctx00/dp-verify-consistency/SKILL.md:10`

## Triggers
- "Audits the document for classification errors, incompatible magnitudes and real contradictions, at three levels of strength; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-verify-consistency/SKILL.md:3`

## Inputs
- parte del documento en alcance — kind: file section; source: unspecified; required
  - "- The part of `results/ctx00/problem-definition.md` in scope (section 1 after ordering; sections 1 and 5 after boundary and scope; the whole document at closure and each feedback round)." — `skills_ctx00/dp-verify-consistency/SKILL.md:16`
- instrucción del invocador sobre partes y secciones — kind: message; source: unspecified
  - "The caller names which parts to run and over which sections." — `skills_ctx00/dp-verify-consistency/SKILL.md:21`

## Outputs
- veredicto GREEN/FAIL de la Parte A en la sección 10 — kind: file section; consumer: unspecified
  - "A `GREEN` or `FAIL` verdict for part A recorded in section 10, the magnitude" — `skills_ctx00/dp-verify-consistency/SKILL.md:48`
- preguntas `contradiction` en la sección 8 — kind: file section; consumer: unspecified
  - "8. A real contradiction becomes an **Open-question block** in section 8 with type `contradiction` and both citations." — `skills_ctx00/dp-verify-consistency/SKILL.md:40`

## References
- `dp-gap-search` — target kind: member; relation: reads (criterios de pregunta de precisión); instructed: yes
  - "- `../dp-gap-search/SKILL.md` for the criteria a precision question must meet." — `skills_ctx00/dp-verify-consistency/SKILL.md:19`

## Orchestrates
- none

## Assumptions
- Solo la Parte A puede dar FAIL — category: other
  - "Parts B and C never make the verdict `FAIL`: their output is warnings and section-8 questions." — `skills_ctx00/dp-verify-consistency/SKILL.md:44`
- `intake.md` no se edita — category: state
  - "- Do not edit `results/ctx00/intake.md` or relax part A." — `skills_ctx00/dp-verify-consistency/SKILL.md:71`

## Vocabulary
- `Total statements: N`; tipo de pregunta `contradiction`
  - "1. **A1.** Each `STM-nn` appears exactly once in section 1." — `skills_ctx00/dp-verify-consistency/SKILL.md:27`

## Unknowns
- Cómo se numera (`OQ-nn`) una pregunta `contradiction` escrita directamente en la sección 8.
