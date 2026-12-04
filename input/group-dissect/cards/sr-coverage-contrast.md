# Card: sr-coverage-contrast

- **kind:** skill (01.6 de Ctx 01)
- **path:** skills_ctx01/sr-coverage-contrast/SKILL.md
- **role:** Calcula cobertura hacia atrás de objetivos, alcance y obligaciones activas y corre una revisión ciega independiente que produce candidatos de omisión.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Check that nothing upstream is left without a requirement, and contrast the draft" — `skills_ctx01/sr-coverage-contrast/SKILL.md:10`

## Triggers
- "Computes backward coverage of every objective, in-scope element and active obligation, and runs an independent blind review that sees only the input, to surface omissions the generator missed; loaded by specify-requirements at 01.6, not invoked directly." — `skills_ctx01/sr-coverage-contrast/SKILL.md:3`

## Inputs
- `problem-baseline.json` y `record.json` — kind: files; source: unspecified; required
  - "- `results/ctx00/problem-baseline.json` and `results/ctx01/record.json`." — `skills_ctx01/sr-coverage-contrast/SKILL.md:17`
- campos del baseline usados por `jq`: `.objectives[].id`, `.scope[]` con `side=="in"`, `.obligations[]` con `active==true`
  - "Each anchor must be disposed: covered by a requirement whose `deriva_de` names" — `skills_ctx01/sr-coverage-contrast/SKILL.md:33`

## Outputs
- tabla de cobertura y candidatos de omisión en `record.json` — kind: file; consumer: unspecified; fields: `{id, anchor_id, category, cita, disposition}`
  - "into `results/ctx01/record.json`. Emit `coverage_contrasted` with the" — `skills_ctx01/sr-coverage-contrast/SKILL.md:58`

## References
- `sr-draft-items` — target kind: member; relation: invokes (re-entrada); instructed: yes
  - "add the item (re-enter `sr-draft-items`), or reject it with a code from the" — `skills_ctx01/sr-coverage-contrast/SKILL.md:52`

## Orchestrates
- none

## Assumptions
- La lectura independiente no ve el borrador ni la procedencia — category: state
  - "the `SRC` snapshots and the obligation categories — never `results/ctx01/record.json`, no" — `skills_ctx01/sr-coverage-contrast/SKILL.md:41`
- Si no hay subagente, la revisión corre en línea y es más débil — category: environment
  - "record `independent_pass: inline`, which is weaker because the context is shared." — `skills_ctx01/sr-coverage-contrast/SKILL.md:46`

## Vocabulary
- `deriva_de`, "anchor", conjunto de exclusión de cobertura
  - "or excluded with a code from the coverage-exclusion set and a citation." — `skills_ctx01/sr-coverage-contrast/SKILL.md:34`
- códigos de omisión `already-covered`, `out-of-scope`, `not-a-gap`
  - "omission set (`already-covered`, `out-of-scope`, `not-a-gap`) and a reason." — `skills_ctx01/sr-coverage-contrast/SKILL.md:53`

## Unknowns
- Si en rondas posteriores a O1 se repite la revisión ciega (no se dice).
