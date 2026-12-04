# Card: dp-normative-sources

- **kind:** skill (sub-etapa 5 de Ctx 00)
- **path:** skills_ctx00/dp-normative-sources/SKILL.md
- **role:** Cataloga y verifica fuentes normativas y obligaciones; guarda copias en `sources/SRC-nn.md` y escribe la sección 6.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Catalogue the norms, regulations and technical sources that govern the project," — `skills_ctx00/dp-normative-sources/SKILL.md:10`

## Triggers
- "Catalogues and verifies the normative sources and obligations governing the project, searching the web when needed; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-normative-sources/SKILL.md:3`

## Inputs
- secciones 1–5 + `intake.md` — kind: file; source: unspecified; required
  - "- Sections 1 to 5 of `results/ctx00/problem-definition.md` and `results/ctx00/intake.md`." — `skills_ctx00/dp-normative-sources/SKILL.md:16`
- búsqueda web — kind: tool; source: external; optional ("when the rules below call for it")
  - "- Web search, when the rules below call for it." — `skills_ctx00/dp-normative-sources/SKILL.md:17`
- respuesta `FB-n/OQ-nn` del humano que confirma una obligación sugerida — kind: message; source: user (vía feedback)
  - "It becomes `active: true` only when an answer `FB-n/OQ-nn` of the person confirms it and its source has a snapshot; ask it as an open question." — `skills_ctx00/dp-normative-sources/SKILL.md:27`

## Outputs
- `sources/SRC-nn.md` — kind: file; consumer: member:dp-verify-citations; format: md
  - "save its governing passage as `results/ctx00/sources/SRC-nn.md` — this exact name is mandatory, because citation verification reads it." — `skills_ctx00/dp-normative-sources/SKILL.md:25`
- sección 6 (líneas `SRC-nn` y `OBL-nn` con `status` y `active`) — kind: file section; consumer: unspecified
  - "Section 6 written: `SRC-nn` lines, verified ones with a saved" — `skills_ctx00/dp-normative-sources/SKILL.md:52`
  - "write each concrete obligation it imposes as the next `OBL-nn` line, `source: SRC-nn`, `status: verified`, and `active: true` only if it applies to the scope of section 5, otherwise `active: false`." — `skills_ctx00/dp-normative-sources/SKILL.md:25`

## References
- `dp-verify-citations` — target kind: member; relation: invokes; instructed: yes
  - "7. Run `dp-verify-citations` over section 6, against the source copies." — `skills_ctx00/dp-normative-sources/SKILL.md:29`
- `dp-gap-search` — target kind: member; relation: invokes; instructed: yes
  - "8. Run `dp-gap-search` in section mode over section 6." — `skills_ctx00/dp-normative-sources/SKILL.md:30`
  - "record it in section 6 as an `SRC-nn` line with `status: unverified` (no snapshot, no hash) and raise an open question of type `normative` through `dp-gap-search`." — `skills_ctx00/dp-normative-sources/SKILL.md:26`
- `source-registry-schema.md` — target kind: file (ausente)
  - "- `../../references/source-registry-schema.md` for the `SRC` fields and how to make a snapshot." — `skills_ctx00/dp-normative-sources/SKILL.md:19`

## Orchestrates
- none

## Assumptions
- Ninguna norma se cita de memoria — category: other
  - "Never cite a norm or regulation from memory." — `skills_ctx00/dp-normative-sources/SKILL.md:32`
- Hay acceso web en el entorno — category: tooling
  - "- The scope covers a typically regulated domain (telecommunications, personal data, emissions, regulatory evidence) and the material does not mention the applicable regulations." — `skills_ctx00/dp-normative-sources/SKILL.md:43`

## Vocabulary
- `status: verified | unverified | suggested`, `active: true | false`
  - "record it in section 6 as an `SRC-nn` line with `status: unverified` (no snapshot, no hash)" — `skills_ctx00/dp-normative-sources/SKILL.md:26`

## Unknowns
- Disponibilidad real de la herramienta de búsqueda web.
- Campos exactos de `SRC` (en `source-registry-schema.md`, ausente).
