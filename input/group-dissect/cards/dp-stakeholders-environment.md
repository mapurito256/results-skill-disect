# Card: dp-stakeholders-environment

- **kind:** skill (sub-etapa 3 de Ctx 00)
- **path:** skills_ctx00/dp-stakeholders-environment/SKILL.md
- **role:** Identifica stakeholders `STK-nn` y condiciones de entorno `ENV-nn`, tipados y citados (sección 4).
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Identify who uses, operates, maintains, regulates, is affected by or pays for" — `skills_ctx00/dp-stakeholders-environment/SKILL.md:10`

## Triggers
- "Identifies the typed stakeholders and the environment conditions of the system; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:3`

## Inputs
- secciones 1–3 + `intake.md` — kind: file; source: unspecified; required
  - "- Sections 1 to 3 of `results/ctx00/problem-definition.md` and `results/ctx00/intake.md`." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:16`

## Outputs
- sección 4 — kind: file section; consumer: unspecified; fields: `STK-nn`, `ENV-nn`
  - "Section 4 written: `STK-nn` and `ENV-nn` lines, typed, each cited and" — `skills_ctx00/dp-stakeholders-environment/SKILL.md:29`

## References
- `dp-gap-search` — target kind: member; relation: invokes; instructed: yes
  - "5. Run `dp-gap-search` in section mode over section 4." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:25`
- `record-schema.md` — target kind: file (ausente)
  - "- `../../references/record-schema.md` for **Identifiers**, **Item lines**, **Stakeholder and environment types (section 4)**, **Citation grammar** and **Provenance marks**." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:17`

## Orchestrates
- none

## Assumptions
- Un hecho de hardware es condición de entorno, no un límite de diseño — category: other
  - "A hardware fact is an environment condition, never a design limit." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:22`

## Vocabulary
- `STK-nn`, `ENV-nn`
  - "1. Identify the stakeholders named in the material and write each as the next `STK-nn` line (from 01, no gaps, no reuse), typed from **Stakeholder and environment types (section 4)**." — `skills_ctx00/dp-stakeholders-environment/SKILL.md:21`

## Unknowns
- La lista de tipos de stakeholder/entorno (vive en `record-schema.md`, ausente).
