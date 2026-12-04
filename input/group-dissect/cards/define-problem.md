# Card: define-problem

- **kind:** skill (orquestador de la etapa Ctx 00)
- **path:** SKILL_ctx00.md
- **role:** Orquesta los siete pasos de Ctx 00, carga una skill dp-* a la vez y guarda el orden, el estado y las reglas de parada.
- **entry point:** yes — su trigger lo declara punto de entrada de Ctx 00

## Stated purpose
- "Ctx 00 turns a heterogeneous intake into an approved, readable problem" — `SKILL_ctx00.md:8`
- "This skill orchestrates. It holds the flow order, where state lives, and the" — `SKILL_ctx00.md:17`

## Triggers
- "Use when starting the build-package process on a new problem. This is the only entry point; it loads the dp-* skills in order." — `SKILL_ctx00.md:3`

## Inputs
- `intake (idea, proposal, objectives, requirements document)` — kind: file/text; source: user; format: md/text; required
  - "turn a heterogeneous intake (an idea, a proposal, objectives, a requirements document)" — `SKILL_ctx00.md:3`
- `APROBAR` — kind: message; source: user; required before freeze
  - "Only the person decides `APROBAR`." — `SKILL_ctx00.md:25`

## Outputs
- `problem-definition.md` — kind: file; consumer: user; format: md
  - "`results/ctx00/problem-definition.md` (for the person) and" — `SKILL_ctx00.md:13`
- `problem-baseline.json` — kind: file; consumer: member:specify-requirements; format: json; final
  - "`results/ctx00/problem-baseline.json` (the frozen baseline, the input of Ctx 01)," — `SKILL_ctx00.md:14`
  - "The frozen baseline: the same items as the document, one by one, per `references/baseline-schema.md`." — `SKILL_ctx00.md:144`
- `CONTEXT-ctx00.md` — kind: file; consumer: member:specify-requirements (reading order)
  - "Status, paths and hashes, questions closed by forced closure, open assumptions with closure criterion, and the reading order for Ctx 01." — `SKILL_ctx00.md:146`
- `state.json` / `events.jsonl` — kind: file; consumer: member:dp-freeze-handoff (reads events.jsonl)
  - "`results/ctx00/events.jsonl` (execution state and history)," — `SKILL_ctx00.md:32`

## References
- `dp-order-material` — target kind: member; relation: invokes; instructed: yes
  - "| 1 | `dp-order-material` | `dp-verify-consistency` part A, on section 1 | Count equals N; section 1 without duplicates |" — `SKILL_ctx00.md:77`
- `dp-problem-objectives` — member; invokes; instructed: yes
  - "| 2 | `dp-problem-objectives` | `dp-verify-citations` on sections 2 and 3; `dp-gap-search` section mode | Problem, at least one objective with a measure, no solution or threshold |" — `SKILL_ctx00.md:78`
- `dp-stakeholders-environment` — member; invokes; instructed: yes
  - "| 3 | `dp-stakeholders-environment` | `dp-gap-search` section mode | Stakeholder and environment condition cited, or candidate question raised for each missing kind |" — `SKILL_ctx00.md:79`
- `dp-boundary-scope` — member; invokes; instructed: yes
  - "| 4 | `dp-boundary-scope` | `dp-verify-consistency` parts A and B on section 5; `dp-gap-search` section mode |" — `SKILL_ctx00.md:80`
- `dp-normative-sources` — member; invokes; instructed: yes
  - "| 5 | `dp-normative-sources` | `dp-verify-citations` on section 6, with the source copies; `dp-gap-search` section mode |" — `SKILL_ctx00.md:81`
- `dp-close-feedback` — member; invokes; instructed: yes
  - "| 6 | `dp-close-feedback` | `dp-verify-citations` and `dp-verify-consistency` (A, B and C) complete; structural checklist; `dp-gap-search` full mode |" — `SKILL_ctx00.md:82`
- `dp-freeze-handoff` — member; invokes; instructed: yes
  - "| 7 | `dp-freeze-handoff` | Content checks and hash checks with `grep`, `jq` and `sha256sum` | Three hand-off files written; stop, Ctx 01 is not started |" — `SKILL_ctx00.md:83`
- `dp-gap-search`, `dp-verify-citations`, `dp-verify-consistency` — member; invokes (cross-cutting); instructed: yes
  - "| `dp-gap-search` | Cross-cutting: the criteria and the re-runnable gap pass. |" — `SKILL_ctx00.md:58`
  - "| `dp-verify-citations` | Cross-cutting: literal citation verification. |" — `SKILL_ctx00.md:59`
  - "| `dp-verify-consistency` | Cross-cutting: classification, magnitude and contradiction audit. |" — `SKILL_ctx00.md:60`
- `specify-requirements` (Ctx 01) — target kind: member; relation: hands_off_to (por archivos); instructed: yes (prohíbe arrancarlo)
  - "## Hand-off to Ctx 01" — `SKILL_ctx00.md:137`
  - "- Do not start Ctx 01 from this stage." — `SKILL_ctx00.md:155`
- `references/record-schema.md`, `references/baseline-schema.md`, `references/source-registry-schema.md`, `references/elicitation-guide.md`, `references/sufficiency-checklist-s00.md` — target kind: file; relation: reads; instructed: yes
  - "Formats shared across skills live in `references/record-schema.md`; the JSON shape lives in `references/baseline-schema.md`; the source snapshot rules live in `references/source-registry-schema.md`." — `SKILL_ctx00.md:62`
- `pipeline-layout` — target kind: member (skill raíz); relation: reads; instructed: yes
  - "Paths follow the root skill `pipeline-layout`." — `SKILL_ctx00.md:40`
- `AGENTS.md` principle 1 — target kind: file (documento de grupo); relation: mentions
  - "minimum-viable decision of `AGENTS.md` principle 1). Both kinds count as closed," — `SKILL_ctx00.md:91`

## Orchestrates
- dp-order-material, dp-problem-objectives, dp-stakeholders-environment, dp-boundary-scope, dp-normative-sources, dp-close-feedback, dp-freeze-handoff, dp-gap-search, dp-verify-citations, dp-verify-consistency
  - "not entry points — only this" — `SKILL_ctx00.md:46`
  - "orchestrator loads them." — `SKILL_ctx00.md:47`

## Assumptions
- Los siete pasos van en orden estricto — category: order
  - "Run the seven steps in order." — `SKILL_ctx00.md:69`
- Las verificaciones mecánicas usan sha256sum, grep y jq — category: tooling
  - "mechanical checks use `sha256sum`, `grep` and `jq`." — `SKILL_ctx00.md:11`
- La verificación corre en contexto independiente si hay subagentes — category: environment
  - "5. Run the two verification skills in an independent context when the environment offers subagents; otherwise run them in the same context with the evidence table." — `SKILL_ctx00.md:127`
- El estado se guarda en archivos y se retoma desde ellos — category: state
  - "Initialize or resume the execution records per **Execution state and events** in" — `SKILL_ctx00.md:66`

## Vocabulary
- `forced closure` — directiva literal del humano que cierra una pregunta sin elegir valor
  - "`CERRAR_FORZADO: <OQ-nn>`; a vague reply is neither, and leaves the question open." — `SKILL_ctx00.md:89`
- `adjustments` — cambios que el humano pide en la revisión (sin token literal)
  - "request adjustments, which counts as one feedback round" — `SKILL_ctx00.md:125`

## Unknowns
- Contenido de `references/*.md` y de `pipeline-layout` (no están en el grupo).
- Qué es "the guard" que niega escrituras tras `not_approved` (mecanismo externo).
- Si en el entorno real hay subagentes (decide el modo de verificación).
