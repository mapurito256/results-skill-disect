# Card: dp-freeze-handoff

- **kind:** skill (sub-etapa 7 de Ctx 00)
- **path:** skills_ctx00/dp-freeze-handoff/SKILL.md
- **role:** Tras `APROBAR`, registra la decisión, escribe `problem-baseline.json` desde el `.md`, comprueba equivalencia con shell, calcula hashes y escribe `CONTEXT-ctx00.md`.
- **entry point:** no — "not invoked directly"

## Stated purpose
- "Turn the approved `results/ctx00/problem-definition.md` into the frozen" — `skills_ctx00/dp-freeze-handoff/SKILL.md:10`

## Triggers
- "After the person's explicit APROBAR, records the decision, writes the frozen problem-baseline.json with its hash, checks it is equivalent to the document and writes CONTEXT-ctx00.md; loaded by define-problem, not invoked directly." — `skills_ctx00/dp-freeze-handoff/SKILL.md:3`

## Inputs
- `problem-definition.md` aprobado, `intake.md`, `sources/` — kind: files; source: member:dp-close-feedback (implícito); required
  - "- `results/ctx00/problem-definition.md` (approved), `results/ctx00/intake.md`, `results/ctx00/sources/`." — `skills_ctx00/dp-freeze-handoff/SKILL.md:17`
- decisión del humano con nombre — kind: message; source: user; required
  - "- The person's decision, in their own message, with their name." — `skills_ctx00/dp-freeze-handoff/SKILL.md:19`
- `events.jsonl` (último `VERIFICATION_RESULT` de dp-verify-citations, alcance whole) — kind: file; source: member:define-problem (el orquestador lo registra)
  - "- Citation verification covers the approved text:" — `skills_ctx00/dp-freeze-handoff/SKILL.md:47`
- `baseline-schema.md` — kind: file; source: unspecified (ausente)
  - "3. **Draft the JSON.** Write `results/ctx00/problem-baseline.json` from the `.md`, item by item, following `baseline-schema.md`." — `skills_ctx00/dp-freeze-handoff/SKILL.md:38`

## Outputs
- `problem-baseline.json`, `problem-baseline.sha256`, `CONTEXT-ctx00.md` — kind: files; consumer: unspecified en este archivo (define-problem los nombra como entrada de Ctx 01); final
  - "`results/ctx00/problem-baseline.json`, `results/ctx00/problem-baseline.sha256`," — `skills_ctx00/dp-freeze-handoff/SKILL.md:71`
  - "6. **Hashes.** `sha256sum results/ctx00/problem-definition.md results/ctx00/intake.md` (the `.md` is now final)." — `skills_ctx00/dp-freeze-handoff/SKILL.md:50`
- firmante, ruta y hash al orquestador — kind: message; consumer: member:define-problem
  - "9. **Record and stop.** Return the signer, baseline path and hash to the" — `skills_ctx00/dp-freeze-handoff/SKILL.md:58`

## References
- `define-problem` — target kind: member; relation: hands_off_to (devuelve datos); instructed: yes
  - "orchestrator, which records `STAGE_APPROVED`, updates execution state and" — `skills_ctx00/dp-freeze-handoff/SKILL.md:59`
- Ctx 01 (`specify-requirements`) — target kind: member; relation: mentions (prohibición)
  - "- Do not start Ctx 01 or edit any file of it." — `skills_ctx00/dp-freeze-handoff/SKILL.md:82`
- `record-schema.md` — target kind: file (ausente)
  - "closes step 7 per `record-schema.md`." — `skills_ctx00/dp-freeze-handoff/SKILL.md:60`
- contrato de handoff del arnés — target kind: external
  - "using the harness handoff contract." — `skills_ctx00/dp-freeze-handoff/SKILL.md:32`

## Orchestrates
- none

## Assumptions
- Los comandos se corren desde la raíz del repositorio — category: environment
  - "All commands run from the root." — `skills_ctx00/dp-freeze-handoff/SKILL.md:23`
- El estado de ejecución solo pasa a `approved` tras congelar con éxito — category: state
  - "execution `state.json` uses `approved` only after successful freeze." — `skills_ctx00/dp-freeze-handoff/SKILL.md:64`

## Vocabulary
- `status: frozen`
  - "`CONTEXT` and baseline `status: frozen` imply approval and closed questions;" — `skills_ctx00/dp-freeze-handoff/SKILL.md:63`
- claves JSON usadas: `.document.sha256`, `.intake.sha256`, `.statements[].id`, `.sources[]`
  - "`jq -r '.document.sha256' results/ctx00/problem-baseline.json` equals the first field of `sha256sum results/ctx00/problem-definition.md`" — `skills_ctx00/dp-freeze-handoff/SKILL.md:53`

## Unknowns
- Si el JSON incluye `approved.decision` / `approved.by` (esta skill no los nombra; depende de `baseline-schema.md`, ausente).
- Nombres de categorías de `statements[].category` (dependen de `record-schema.md`).
