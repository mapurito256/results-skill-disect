# Card: specify-requirements

- **kind:** skill (orquestador de la etapa Ctx 01)
- **path:** SKILL_ctx01.md
- **role:** Orquesta Ctx 01: admite el baseline de Ctx 00, carga las skills sr-* en orden para la salida O1, fija rondas, invariantes y cierre (gate 1).
- **entry point:** yes — su trigger lo declara punto de entrada de Ctx 01 (requiere un baseline de Ctx 00 congelado)

## Stated purpose
- "This skill orchestrates. It holds the flow order, the rounds, the invariants and" — `SKILL_ctx01.md:15`

## Triggers
- "turn a frozen Ctx 00 problem baseline into a Versioned Requirements Baseline" — `SKILL_ctx01.md:3`
- "This is the only entry point; it loads the sr-* skills in order." — `SKILL_ctx01.md:3`

## Inputs
- `results/ctx00/*` (baseline, hash, definición, intake, sources, CONTEXT) — kind: files; source: member:define-problem; required
  - "1. **Admit (01.1).** Read `results/ctx00/CONTEXT-ctx00.md` first, then the baseline JSON, `results/ctx00/intake.md` and `results/ctx00/sources/` (its reading order)." — `SKILL_ctx01.md:59`
  - "read-only in `results/ctx00/` (`problem-baseline.json`, `problem-baseline.sha256`," — `SKILL_ctx01.md:36`
- `pipeline-layout/guardrails.md` — kind: file; source: external (no está en el grupo); required
  - "seeded requirements come from `pipeline-layout/guardrails.md`, not from Ctx 00" — `SKILL_ctx01.md:173`
- Decisión humana `APROBAR` — kind: message; source: user
  - "- At most six outputs. After O6 the only decision is `APROBAR` (with the forced" — `SKILL_ctx01.md:141`

## Outputs
- `requirements-baseline.json` (+ `.sha256`, `.md`) — kind: file; consumer: unspecified en este archivo (AGENTS.md nombra ctx02); final de la etapa
  - "Write `results/ctx01/requirements-baseline.json` with" — `SKILL_ctx01.md:150`
- `CONTEXT-ctx01.md` — kind: file; consumer: unspecified
  - "and write `results/ctx01/CONTEXT-ctx01.md`." — `SKILL_ctx01.md:154`
- `rounds/O<n>/dee.md` y `response-form.md` — kind: files; consumer: user (vía sr-dee-report)
  - "Then load `sr-dee-report` to write `results/ctx01/rounds/O1/dee.md` and the response form." — `SKILL_ctx01.md:71-72`

## References
- `sr-gap-questions`, `sr-draft-items`, `sr-coverage-contrast`, `sr-gate-check`, `sr-dee-report`, `sr-feedback-cycle`, `sr-improvement-plan` — target kind: member; relation: invokes; instructed: yes
  - "| `sr-gap-questions` | 01.1 and 01.6: real gaps, anti-bias tests, open questions |" — `SKILL_ctx01.md:49`
  - "| `sr-draft-items` | 01.2–01.5: draft REQ/LIM/AC/DFR with provenance |" — `SKILL_ctx01.md:50`
  - "| `sr-coverage-contrast` | 01.6: backward coverage and the independent blind review |" — `SKILL_ctx01.md:51`
  - "| `sr-gate-check` | 01.7: the seven gates as an evidence table |" — `SKILL_ctx01.md:52`
  - "| `sr-dee-report` | the DEE and the response form |" — `SKILL_ctx01.md:53`
  - "| `sr-feedback-cycle` | read the feedback, run the rounds, force closure |" — `SKILL_ctx01.md:54`
  - "| `sr-improvement-plan` | build the improvement plan from a round's feedback |" — `SKILL_ctx01.md:55`
- `define-problem` / Ctx 00 — target kind: member; relation: expects_from (archivos); instructed: yes
  - "a content problem is an R0 return to Ctx 00." — `SKILL_ctx01.md:60-61`
- `references/records.md`, `references/item-schema.md`, `references/templates.md` — target kind: file; relation: reads
  - "`results/ctx01/requirements-baseline.md` (reading copy) and `results/ctx01/CONTEXT-ctx01.md`. Formats shared across skills live" — `SKILL_ctx01.md:40`
- `PLAN §9` — target kind: file (no está en el grupo); relation: mentions
  - "## Assumptions carried from PLAN §9" — `SKILL_ctx01.md:169`
- `.agents/mapurito/contracts/handoff.md` — target kind: file (externo); relation: reads
  - "compatibility review in `.agents/mapurito/contracts/handoff.md`; absence is" — `SKILL_ctx01.md:84`

## Orchestrates
- sr-gap-questions, sr-draft-items, sr-coverage-contrast, sr-gate-check, sr-dee-report (flujo base O1); sr-feedback-cycle, sr-improvement-plan (rondas)
  - "## Base flow (output O1)" — `SKILL_ctx01.md:57`
  - "3. **Contrast (01.6).** Load `sr-coverage-contrast` (coverage + independent" — `SKILL_ctx01.md:69`

## Assumptions
- Orden de dependencia: límites antes que requisitos, requisitos antes que criterios — category: order
  - "Order is a dependency: limits before requirements, requirements before" — `SKILL_ctx01.md:67`
- Estado en archivos — category: state
  - "Defined in `references/records.md`. State lives in `results/ctx01/state.json` and" — `SKILL_ctx01.md:34`
- Artefactos en inglés — category: language
  - "- Every artifact is in English." — `SKILL_ctx01.md:30`
- Revisión independiente en subagente si el entorno lo ofrece — category: environment
  - "3. Run the independent review and gate in a fresh subagent context when the" — `SKILL_ctx01.md:166`

## Vocabulary
- `declarado` / `sembrado` / `cita`
  - "- A value, unit or operator not in the literal `cita` is never `declarado`." — `SKILL_ctx01.md:23`
  - "- Seeded requirements enter with their `sembrado` flag and are never deleted." — `SKILL_ctx01.md:26`
- `DFR` (deferral)
  - "A `DFR` is proposed here, never born at close." — `SKILL_ctx01.md:68`

## Unknowns
- Contenido de `references/*.md`, `pipeline-layout/*`, `PLAN` y los contratos `.agents/mapurito/*`.
- Qué etapa consume `requirements-baseline.json` (el archivo no la nombra).
- El flujo de las salidas O2–O6 no aparece como lista de pasos en este archivo.
