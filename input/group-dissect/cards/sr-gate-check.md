# Card: sr-gate-check

- **kind:** skill (01.7 de Ctx 01)
- **path:** skills_ctx01/sr-gate-check/SKILL.md
- **role:** Evalúa las siete compuertas (G01-1..5, NZC-1, NZC-2) con comandos de shell y veredictos citados; calcula el veredicto sin decidirlo.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Evaluate the seven gates and compute the verdict. The gate **computes and" — `skills_ctx01/sr-gate-check/SKILL.md:10`

## Triggers
- "Runs the seven gates of Ctx 01 as an evidence table — the mechanical part with shell commands, the judgement part with a cited verdict per gate — and computes the gate-1 verdict without deciding it; loaded by specify-requirements at 01.7, not invoked directly." — `skills_ctx01/sr-gate-check/SKILL.md:3`

## Inputs
- `problem-baseline.json` y `record.json` — kind: files; source: unspecified; required
  - "- `results/ctx00/problem-baseline.json` and `results/ctx01/record.json`." — `skills_ctx01/sr-gate-check/SKILL.md:16`
- comandos de cobertura y admisión de sr-coverage-contrast y del orquestador — kind: commands; source: member:sr-coverage-contrast, member:specify-requirements
  - "Run the coverage and admission commands of `sr-coverage-contrast` and the" — `skills_ctx01/sr-gate-check/SKILL.md:48`
- `templates.md` (redacción de las compuertas) — kind: file; source: unspecified (ausente)
  - "(the gate wording, which this skill reproduces identically)." — `skills_ctx01/sr-gate-check/SKILL.md:18`

## Outputs
- filas de compuerta en la sección 5 del DEE — kind: file section; consumer: unspecified (el DEE lo escribe sr-dee-report después)
  - "Fill the gate rows of the DEE (section 5) with `pass`/`FAIL`, the cited evidence," — `skills_ctx01/sr-gate-check/SKILL.md:62`
- veredicto calculado `AJUSTAR` / `SEGUIR` — kind: value; consumer: unspecified
  - "and the warnings separated from verdicts. Compute the verdict: `AJUSTAR` if any" — `skills_ctx01/sr-gate-check/SKILL.md:63`
  - "gate FAILs; otherwise `SEGUIR`." — `skills_ctx01/sr-gate-check/SKILL.md:64`
- evento `gate_evaluated` — kind: event; consumer: unspecified
  - "Emit `gate_evaluated` with the per-gate verdict." — `skills_ctx01/sr-gate-check/SKILL.md:67`

## References
- `sr-coverage-contrast` — target kind: member; relation: reads (comandos); instructed: yes
  - "Run the coverage and admission commands of `sr-coverage-contrast` and the" — `skills_ctx01/sr-gate-check/SKILL.md:48`

## Orchestrates
- none

## Assumptions
- El gate expone, no decide — category: other
  - "- Do not decide approval; present the verdict and the four human questions." — `skills_ctx01/sr-gate-check/SKILL.md:71`
- Los comandos se corren desde la raíz con `jq`, `comm`, `grep` — category: tooling
  - "## Mechanical evidence (shell; no script)" — `skills_ctx01/sr-gate-check/SKILL.md:32`

## Vocabulary
- `SEGUIR` como veredicto calculado, no aprobación humana
  - "Neither `SEGUIR` nor the DFR list is a human approval." — `skills_ctx01/sr-gate-check/SKILL.md:66`
- `NZC-1`, `NZC-2`, `G01-n`
  - "| NZC-1 | Transfer disposition: every transferred statement (category `constraints` or `expected results`, not discarded) is adopted by a REQ naming it in `deriva_de`, or discarded with a code. |" — `skills_ctx01/sr-gate-check/SKILL.md:29`

## Unknowns
- Dónde queda el resultado del gate antes de que exista el DEE.
- Las "four human questions" (definidas en `templates.md`, ausente).
