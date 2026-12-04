# Group Dissect Report: metodología Build-Package, etapas Ctx 00 y Ctx 01

**Date:** 2026-11-25  **Root:** `input/References`  **Members analyzed:** 19
**Prior dissections reused:** none

## 1. Group boundary

| Member | Kind | Path | Status |
|---|---|---|---|
| define-problem | skill (orquestador Ctx 00) | `SKILL_ctx00.md` | unclear |
| specify-requirements | skill (orquestador Ctx 01) | `SKILL_ctx01.md` | unclear |
| dp-order-material | skill | `skills_ctx00/dp-order-material/SKILL.md` | missing part |
| dp-problem-objectives | skill | `skills_ctx00/dp-problem-objectives/SKILL.md` | missing part |
| dp-stakeholders-environment | skill | `skills_ctx00/dp-stakeholders-environment/SKILL.md` | missing part |
| dp-boundary-scope | skill | `skills_ctx00/dp-boundary-scope/SKILL.md` | missing part |
| dp-normative-sources | skill | `skills_ctx00/dp-normative-sources/SKILL.md` | missing part |
| dp-close-feedback | skill | `skills_ctx00/dp-close-feedback/SKILL.md` | missing part |
| dp-freeze-handoff | skill | `skills_ctx00/dp-freeze-handoff/SKILL.md` | missing part |
| dp-gap-search | skill | `skills_ctx00/dp-gap-search/SKILL.md` | missing part |
| dp-verify-citations | skill | `skills_ctx00/dp-verify-citations/SKILL.md` | missing part |
| dp-verify-consistency | skill | `skills_ctx00/dp-verify-consistency/SKILL.md` | missing part |
| sr-gap-questions | skill | `skills_ctx01/sr-gap-questions/SKILL.md` | missing part |
| sr-draft-items | skill | `skills_ctx01/sr-draft-items/SKILL.md` | missing part |
| sr-coverage-contrast | skill | `skills_ctx01/sr-coverage-contrast/SKILL.md` | missing part |
| sr-gate-check | skill | `skills_ctx01/sr-gate-check/SKILL.md` | missing part |
| sr-dee-report | skill | `skills_ctx01/sr-dee-report/SKILL.md` | missing part |
| sr-feedback-cycle | skill | `skills_ctx01/sr-feedback-cycle/SKILL.md` | missing part |
| sr-improvement-plan | skill | `skills_ctx01/sr-improvement-plan/SKILL.md` | missing part |

`missing part` indica que el miembro remite a archivos `references/*.md` o `pipeline-layout/` que no están en la carpeta. `unclear` indica que el archivo no se llama `SKILL.md` y que su ubicación no coincide con la que otros archivos declaran (ver F-010).

**Missing or unclear components:** los 8 archivos `references/*.md`, `pipeline-layout/` (incluido `guardrails.md`), `PLAN`, los adaptadores de enrutamiento y contratos `.agents/mapurito/*`, y las etapas ctx02 y ctx03 que `AGENTS.md` nombra. `AGENTS.md` es documento de grupo (sin frontmatter), no miembro. Detalle en `boundary.md`.

**Stated purpose:**
- "This repository holds a four-stage, agent-run methodology that turns a raw project document into a Build Package" — `AGENTS.md:3-4`

La carpeta recibida contiene dos de esas cuatro etapas.

## 2. Members

**define-problem** — orquesta los siete pasos de Ctx 00 y carga una skill `dp-*` a la vez. Entra: el intake del usuario y el literal `APROBAR`. Sale: `problem-definition.md` y `problem-baseline.json` ("the input of Ctx 01").
- "Use when starting the build-package process on a new problem." — `SKILL_ctx00.md:3`

**dp-order-material** — numera el intake en enunciados `STM-nn` inmutables, los clasifica (sección 1) y copia las sugerencias de solución a la sección 7. Entra: material en texto o Markdown. Sale: `intake.md`, sección 1, líneas `SOL-nn`.
- "Flattens, numbers and classifies the input material into immutable numbered statements and section 1 of the document" — `skills_ctx00/dp-order-material/SKILL.md:3`

**dp-problem-objectives** — escribe el problema y los objetivos `OBJ-nn` con medida de éxito sin umbral. Entra: sección 1 e `intake.md`. Sale: secciones 2 y 3.
- "Writes the problem statement and the objectives with their success measures" — `skills_ctx00/dp-problem-objectives/SKILL.md:3`

**dp-stakeholders-environment** — identifica `STK-nn` y `ENV-nn`. Entra: secciones 1–3. Sale: sección 4.
- "Identifies the typed stakeholders and the environment conditions of the system" — `skills_ctx00/dp-stakeholders-environment/SKILL.md:3`

**dp-boundary-scope** — traza `SCP-nn` dentro/fuera y `EXT-nn`. Entra: secciones 1–4. Sale: sección 5.
- "Draws the boundary between what the system does and what is excluded, with external entities and scope" — `skills_ctx00/dp-boundary-scope/SKILL.md:3`

**dp-normative-sources** — cataloga y verifica fuentes y obligaciones. Entra: secciones 1–5 y búsqueda web. Sale: `sources/SRC-nn.md` y sección 6.
- "Catalogues and verifies the normative sources and obligations governing the project, searching the web when needed" — `skills_ctx00/dp-normative-sources/SKILL.md:3`

**dp-close-feedback** — consolida el documento, conduce hasta tres rondas de feedback y llama al congelado solo con `APROBAR`. Entra: secciones 1–8 y respuestas humanas. Sale: documento de once secciones o `CONTEXT-ctx00.md` con `not_approved`.
- "Consolidates the document, checks its structure, leads the human feedback to zero open questions, and keeps the feedback log" — `skills_ctx00/dp-close-feedback/SKILL.md:3`

**dp-freeze-handoff** — tras `APROBAR`, escribe el baseline JSON, sus hashes y la nota `CONTEXT-ctx00.md`. Entra: documento aprobado e `intake.md`. Sale: los tres archivos de hand-off.
- "After the person's explicit APROBAR, records the decision, writes the frozen problem-baseline.json with its hash" — `skills_ctx00/dp-freeze-handoff/SKILL.md:3`

**dp-gap-search** — decide qué ausencias son preguntas abiertas reales (`CAND-nn`, luego `OQ-nn`). Entra: el documento y `candidates.md`. Sale: líneas de candidatos y la sección 8.
- "Decides which real gaps in the material become open questions and which are not, as a re-runnable pass" — `skills_ctx00/dp-gap-search/SKILL.md:3`

**dp-verify-citations** — comprueba que cada cita sea literal. Entra: el documento en alcance, `intake.md`, `sources/`. Sale: veredicto GREEN/FAIL en la sección 10.
- "Verifies that every citation in the document is literal against the statement or source it points to" — `skills_ctx00/dp-verify-citations/SKILL.md:3`

**dp-verify-consistency** — audita clasificación, magnitudes y contradicciones (Partes A, B, C). Entra: el documento en alcance. Sale: veredicto de la Parte A y preguntas `contradiction`.
- "Audits the document for classification errors, incompatible magnitudes and real contradictions, at three levels of strength" — `skills_ctx00/dp-verify-consistency/SKILL.md:3`

**specify-requirements** — orquesta Ctx 01 sobre un baseline de Ctx 00 congelado, con flujo base para la salida O1, tabla de rondas y cierre en el gate 1. Entra: `results/ctx00/*` y `guardrails.md`. Sale: `requirements-baseline.json` y `CONTEXT-ctx01.md`.
- "turn a frozen Ctx 00 problem baseline into a Versioned Requirements Baseline" — `SKILL_ctx01.md:3`

**sr-gap-questions** — decide brechas reales con tres pruebas anti-sesgo; máximo 8 preguntas por ejecución. Entra: baseline e `intake.md`. Sale: objetos `OQ` y `not_asked` en `record.json`.
- "Decides which absences in the Ctx 01 input are real gaps that become open questions, applying three anti-bias tests so no gap is invented" — `skills_ctx01/sr-gap-questions/SKILL.md:3`

**sr-draft-items** — redacta REQ, LIM, AC y DFR con procedencia y cita; adopta los guardrails sembrados. Entra: baseline, `intake.md`, `record.json`, plan de mejora. Sale: ítems en `record.json`.
- "Drafts the typed items of Ctx 01 — disposition of transferred material, limits, requirements, acceptance criteria and controlled deferrals" — `skills_ctx01/sr-draft-items/SKILL.md:3`

**sr-coverage-contrast** — calcula cobertura hacia atrás y corre una revisión ciega que devuelve candidatos de omisión. Entra: baseline y `record.json`. Sale: tabla de cobertura y candidatos en `record.json`.
- "Computes backward coverage of every objective, in-scope element and active obligation" — `skills_ctx01/sr-coverage-contrast/SKILL.md:3`

**sr-gate-check** — evalúa las siete compuertas y calcula el veredicto sin decidirlo. Entra: baseline y `record.json`. Sale: filas de la sección 5 del DEE y el veredicto `AJUSTAR`/`SEGUIR`.
- "Runs the seven gates of Ctx 01 as an evidence table" — `skills_ctx01/sr-gate-check/SKILL.md:3`

**sr-dee-report** — escribe el DEE de seis secciones y el formulario de respuesta. Entra: `record.json`, `state.json` y "the gate result". Sale: `dee.md` y `response-form.md`.
- "Writes the Stage Delivery Document (DEE 01) for an output and the response form the person fills" — `skills_ctx01/sr-dee-report/SKILL.md:3`

**sr-feedback-cycle** — lee el formulario, aplica la tabla de rondas y limita la etapa a seis salidas. Entra: `response-form.md`. Sale: respuestas y temas clasificados hacia `sr-improvement-plan`.
- "Reads a round's feedback form, drives the outputs through the round table, forces closure of open questions at O3, and caps the stage at six outputs" — `skills_ctx01/sr-feedback-cycle/SKILL.md:3`

**sr-improvement-plan** — escribe el plan de mejora antes de tocar ítems y clasifica cambios como `R0` (escalar), `R1` o `R2`. Entra: respuestas y temas clasificados. Sale: `improvement-plan.md`.
- "Builds the improvement plan for a feedback round — one row per answer and per theme" — `skills_ctx01/sr-improvement-plan/SKILL.md:3`

## 3. Group map

**Hand-offs** (tabla completa con basis y quotes en `map.md`; aquí id, par y estado):

| id | from → to | status | mismatches |
|---|---|---|---|
| H1 | dp-order-material → dp-problem-objectives | explicit | — |
| H2–H4 | dp-order-material → dp-stakeholders-environment / dp-boundary-scope / dp-normative-sources | implicit | orden solo en la tabla de `define-problem` |
| H5–H8 | dp-problem-objectives → dp-stakeholders-environment, dp-boundary-scope; dp-stakeholders-environment → dp-boundary-scope; dp-boundary-scope → dp-normative-sources | implicit | ídem |
| H9 | dp-normative-sources → dp-verify-citations | explicit | — |
| H10–H12 | skills de sección → dp-gap-search; dp-gap-search → dp-close-feedback; dp-verify-consistency ↔ dp-gap-search | explicit | numeración de preguntas `contradiction` no dicha |
| H13–H16 | dp-close-feedback → dp-freeze-handoff / define-problem; dp-freeze-handoff → define-problem; define-problem → dp-freeze-handoff | explicit | — |
| H17 | dp-freeze-handoff → specify-requirements | explicit | claves del baseline (F-008) |
| H18 | specify-requirements → sr-gap-questions | explicit | — |
| H19 | sr-gap-questions → sr-draft-items | one_sided_producer | el consumidor no lista la entrada |
| H20 | sr-draft-items → sr-coverage-contrast | implicit | orden solo en el orquestador |
| H21 | sr-coverage-contrast → sr-draft-items | one_sided_producer | F-002 |
| H22 | sr-draft-items, sr-coverage-contrast, sr-gap-questions → sr-gate-check | implicit | orden solo en el orquestador |
| H23 | sr-gate-check → sr-dee-report | one_sided_consumer | F-001 |
| H24–H26 | sr-dee-report → sr-feedback-cycle (vía persona); sr-feedback-cycle → sr-improvement-plan; sr-improvement-plan → sr-draft-items | explicit | — |
| H27 | sr-improvement-plan → sr-dee-report | one_sided_producer | F-003 |
| H28 | sr-improvement-plan → Ctx 00 | one_sided_producer | F-007 |
| H29–H30 | sr-feedback-cycle → specify-requirements (freeze); sr-feedback-cycle → sr-gap-questions | explicit | — |
| H31 | sr-coverage-contrast → sr-gate-check | one_sided_consumer | — |

**Matrix, Ctx 00** (rows = producer, columns = consumer; E explicit, I implicit):

| from \ to | obj | stk | bnd | nrm | vci | gap | clo | frz | dpr | sre |
|---|---|---|---|---|---|---|---|---|---|---|
| ord | H1 E | H2 I | H3 I | H4 I | | | | | | |
| obj | | H5 I | H6 I | | | H10 E | | | | |
| stk | | | H7 I | | | H10 E | | | | |
| bnd | | | | H8 I | | H10 E | | | | |
| nrm | | | | | H9 E | H10 E | | | | |
| vco | | | | | | H12 E | | | | |
| gap | | | | | | | H11 E | | | |
| clo | | | | | | | | H13 E | H14 E | |
| frz | | | | | | | | | H15 E | H17 E |
| dpr | | | | | | | | H16 E | | |

**Matrix, Ctx 01** (P one-sided producer; C one-sided consumer; R control hacia Ctx 00):

| from \ to | gap | drf | cov | gat | dee | fbk | imp | sre | dpr |
|---|---|---|---|---|---|---|---|---|---|
| sre | H18 E | | | | | | | | |
| gap | | H19 P | | H22 I | | | | | |
| drf | | | H20 I | H22 I | | | | | |
| cov | | H21 P | | H31 C | | | | | |
| gat | | | | | H23 C | | | | |
| dee | | | | | | H24 E | | | |
| fbk | H30 E | | | | | | H25 E | H29 E | |
| imp | | H26 E | | | H27 P | | | | H28 P (R) |

**Entry points:** `define-problem`, `specify-requirements` (ambos `yes`); sin miembros `unclear`.  **Orchestrator(s):** `define-problem` (Ctx 00) y `specify-requirements` (Ctx 01), sin competidores; la cadena ctx00 → ctx01 la secuencia `AGENTS.md`, no un miembro.  **Subgroups (components):** 1 componente (Ctx 00 y Ctx 01 unidos por H17) más el documento `AGENTS.md`; dos cúmulos densos: Ctx 00 (11 miembros) y Ctx 01 (8 miembros).
**Hand-off status summary:** 16 explicit, 6 one-sided (4 producer, 2 consumer), 9 implicit, 1 unmet input (el "gate result" de `sr-dee-report`), 3 orphan outputs señalados (H21, H27, H28) más salidas informativas sin lector (`not_asked`, eventos) y el consumidor externo de `requirements-baseline.*`.

## 4. Concept and trip

**Intended division of labor:** la metodología convierte un documento de proyecto en un paquete de construcción en cuatro etapas estrictas; cada etapa tiene un orquestador que carga sus sub-skills una a una, y la persona decide cada compuerta con un token literal. Ctx 00 ordena el material en enunciados numerados e inmutables, redacta el problema, los objetivos, los interesados, el alcance y las fuentes, pasa por una revisión humana final y congela un baseline JSON con hash. Ctx 01 admite ese baseline sin volver a elicitarlo, redacta requisitos, límites, criterios de aceptación y diferimientos con procedencia, comprueba cobertura hacia atrás con una revisión ciega, evalúa siete compuertas, presenta un DEE a la persona y repite hasta seis salidas con un plan de mejora antes de tocar nada. Los hand-offs entre etapas viajan solo por archivos.

**Trace of request 1:** "Run ctx00 with @inputs/<doc>"
1. `AGENTS.md` enruta la petición: "| `Run ctx00 with @inputs/<doc>` | Run **only** ctx00 on that document. Stop when it ends. |" — `AGENTS.md:138`. Antes de elegir etapa pide leer un adaptador que no está en el grupo: "For running, resuming or inspecting Mapurito, read" — `AGENTS.md:15`.
2. `define-problem` recibe la petición porque "This is the only entry point; it loads the dp-* skills in order." — `SKILL_ctx00.md:3`. Paso 1: "| 1 | `dp-order-material` | `dp-verify-consistency` part A, on section 1 | Count equals N; section 1 without duplicates |" — `SKILL_ctx00.md:77`. Produce `intake.md` y la sección 1.
3. Pasos 2 a 5 (`dp-problem-objectives`, `dp-stakeholders-environment`, `dp-boundary-scope`, `dp-normative-sources`) escriben las secciones 2 a 6 en orden. La tabla fija el orden de los pasos: "| 5 | `dp-normative-sources` | `dp-verify-citations` on section 6, with the source copies; `dp-gap-search` section mode | Each source named, verified, or marked unverified with a question |" — `SKILL_ctx00.md:81`. Cada sección lee las anteriores del mismo documento (hand-offs implícitos H2–H8).
4. Paso 6, `dp-close-feedback`, consolida, corre las verificaciones completas y presenta el documento a la persona: "ask the person to write `APROBAR` with their name, or to request adjustments, and present the document." — `skills_ctx00/dp-close-feedback/SKILL.md:26`.
5. Con `APROBAR` carga `dp-freeze-handoff`: "`../dp-freeze-handoff/SKILL.md`; without it the stage waits." — `skills_ctx00/dp-close-feedback/SKILL.md:119`. Escribe baseline, hash y `CONTEXT-ctx00.md`.
Stops at: "Three hand-off files written; stop, Ctx 01 is not started" `SKILL_ctx00.md:83`. El siguiente miembro lo arranca la persona con `Run ctx01`; ningún miembro de Ctx 00 lo arranca.

**Trace of request 2:** "Run ctx01" (tras un Ctx 00 congelado)
1. `AGENTS.md`: "| `Run ctx01` / `Run ctx02` / `Run ctx03` | Run **only** that stage on the existing `results/` of the previous one. |" — `AGENTS.md:139`.
2. `specify-requirements` admite el baseline: "1. **Admit (01.1).** Read `results/ctx00/CONTEXT-ctx00.md` first, then the baseline JSON, `results/ctx00/intake.md` and `results/ctx00/sources/` (its reading order)." — `SKILL_ctx01.md:59`. Carga `sr-gap-questions`.
3. Carga `sr-draft-items` (01.2–01.5), después `sr-coverage-contrast` y de nuevo `sr-gap-questions` (01.6), después `sr-gate-check` y `sr-dee-report` (01.7). Orden leído en la lista de pasos del flujo base de O1.
4. Cierra con "5. Present the DEE. A person decides." — `SKILL_ctx01.md:73`.
5. Con feedback: `sr-feedback-cycle` → `sr-improvement-plan` → `sr-draft-items` (órdenes leídas en cada skill); el tramo posterior hasta el siguiente `sr-dee-report` es **[INFERRED ORDER]**.
Stops at: tras `sr-draft-items` ejecutar las filas del plan, ningún archivo dice qué miembro arranca a continuación (F-005). Con `APROBAR` el orquestador congela el baseline; el consumidor (ctx02) no está en el grupo.

**Trace of request 3:** una ronda de Ctx 01 con un tema que toca el alcance de Ctx 00
1. `sr-feedback-cycle` clasifica el tema y lo pasa: "4. Hand every answer and every theme to `sr-improvement-plan`; it writes the plan" — `skills_ctx01/sr-feedback-cycle/SKILL.md:48`.
2. `sr-improvement-plan` lo clasifica `R0`: "- Do not apply an `R0` change; escalate it to Ctx 00." — `skills_ctx01/sr-improvement-plan/SKILL.md:52`.
Stops at: ningún miembro de Ctx 00 recibe esa escalación (F-007).

## 5. Findings

### F-001 — El resultado del gate no tiene un lugar donde exista antes de que `sr-dee-report` lo lea
**Scope:** group
**Type:** execution error
**Category:** G1 Hand-off mismatch
**Members:** sr-gate-check → sr-dee-report
**Observation:** `sr-gate-check` escribe su resultado en filas de la sección 5 del DEE; `sr-dee-report` crea el DEE después y declara que toma "the gate result" sin nombrar archivo. Las dos skills listan la sección 5 como su propia salida.
**Evidence**
- "Fill the gate rows of the DEE (section 5) with `pass`/`FAIL`, the cited evidence," — `skills_ctx01/sr-gate-check/SKILL.md:62`
- "- `results/ctx01/record.json`, `results/ctx01/state.json` and the gate result from `sr-gate-check`." — `skills_ctx01/sr-dee-report/SKILL.md:17`
- "1. Fill the six sections of the DEE template exactly in order into" — `skills_ctx01/sr-dee-report/SKILL.md:23`
- "- **5 Gate result** — the seven gate rows with cited evidence, the per-anchor" — `skills_ctx01/sr-dee-report/SKILL.md:36`
- "Then load `sr-dee-report` to write `results/ctx01/rounds/O1/dee.md` and the response form." — `SKILL_ctx01.md:71-72`
- (absent) searched `skills_ctx01/sr-gate-check/SKILL.md` for any output file besides the DEE section 5 and the event `gate_evaluated`
**Impact:** al correr `sr-gate-check` el DEE de la salida no existe; al correr `sr-dee-report` no hay archivo nombrado del que leer el resultado, y ambas skills reclaman la sección 5.

### F-002 — Los candidatos de omisión no tienen entrada declarada en `sr-draft-items`
**Scope:** group
**Type:** execution error
**Category:** G2 Unwired hand-off
**Members:** sr-coverage-contrast → sr-draft-items
**Observation:** `sr-coverage-contrast` instruye incorporar el ítem re-entrando a `sr-draft-items`; la lista de entradas de `sr-draft-items` no incluye candidatos de omisión. El orquestador envía los "new candidates" a otro miembro (`sr-gap-questions`), de modo que quién atiende el candidato no queda dicho.
**Evidence**
- "add the item (re-enter `sr-draft-items`), or reject it with a code from the" — `skills_ctx01/sr-coverage-contrast/SKILL.md:52`
- "- `results/ctx00/problem-baseline.json`, `results/ctx00/intake.md` (the text of each `STM`) and `results/ctx01/record.json`." — `skills_ctx01/sr-draft-items/SKILL.md:16`
- "also executes the rows of an approved improvement plan (and only those rows)." — `skills_ctx01/sr-draft-items/SKILL.md:12`
- "review), then `sr-gap-questions` again to attend new candidates." — `SKILL_ctx01.md:70`
- (absent) searched `skills_ctx01/sr-draft-items/SKILL.md` for "omission", "coverage" and "blind"; the only "candidate" is a candidate for Ctx 02
**Impact:** un candidato de omisión sin código de rechazo lleva a una re-entrada que `sr-draft-items` no describe como entrada suya; hay dos miembros con instrucción de "attend" sobre candidatos.

### F-003 — La marca `relaxation` no la lee el miembro que arma el DEE
**Scope:** group
**Type:** execution error
**Category:** G2 Unwired hand-off
**Members:** sr-improvement-plan → sr-dee-report
**Observation:** `sr-improvement-plan` dice que el DEE pedirá confirmación explícita cuando una fila lleve `relaxation`. `sr-dee-report` no lee `improvement-plan.md` entre sus entradas ni tiene un paso que pida esa confirmación.
**Evidence**
- "mark the row `relaxation`; the DEE then requests explicit confirmation." — `skills_ctx01/sr-improvement-plan/SKILL.md:35`
- "- `results/ctx01/record.json`, `results/ctx01/state.json` and the gate result from `sr-gate-check`." — `skills_ctx01/sr-dee-report/SKILL.md:17`
- "- **6 Pending decision** — the four human questions and the computed verdict," — `skills_ctx01/sr-dee-report/SKILL.md:39`
- (absent) searched `skills_ctx01/sr-dee-report/SKILL.md` for "relax", "confirm" and "improvement"
**Impact:** la confirmación que `sr-improvement-plan` promete pedir no tiene un miembro que la produzca; si la marca vive en `record.json` el texto no lo dice.

### F-004 — Una brecha resoluble por fuente no tiene camino para crear el `SRC-nn` que su cita necesita
**Scope:** group
**Type:** execution error
**Category:** G2 Unwired hand-off
**Members:** dp-gap-search, dp-normative-sources, dp-verify-citations
**Observation:** `dp-gap-search` ordena escribir el dato como enunciado `[R]` "with its citation" en vez de preguntar. La verificación de una cita de fuente se resuelve contra `sources/SRC-nn.md`, que solo `dp-normative-sources` numera y guarda (paso 5 del orquestador). `dp-gap-search` corre en modo sección en los pasos 2 a 4, antes de ese paso.
**Evidence**
- "Find it, verify it, and write it into the document as a statement marked `[R]` (derived from a verified source) with its citation. Do not raise an open question for it." — `skills_ctx00/dp-gap-search/SKILL.md:50`
- "save its governing passage as `results/ctx00/sources/SRC-nn.md` — this exact name is mandatory, because citation verification reads it." — `skills_ctx00/dp-normative-sources/SKILL.md:25`
- "- `results/ctx00/sources/SRC-nn.md` for `SRC-nn` quotes." — `skills_ctx00/dp-verify-citations/SKILL.md:18`
- "| 2 | `dp-problem-objectives` | `dp-verify-citations` on sections 2 and 3; `dp-gap-search` section mode | Problem, at least one objective with a measure, no solution or threshold |" — `SKILL_ctx00.md:78`
- (absent) searched `skills_ctx00/dp-gap-search/SKILL.md` for any instruction to create an `SRC-nn`, save a snapshot or load `dp-normative-sources`; its only mention of that member is passive
**Impact:** un enunciado `[R]` escrito por `dp-gap-search` cita una fuente cuyo archivo `SRC-nn.md` ningún miembro está instruido a crear en ese punto; la verificación de citas no encuentra dónde comprobarla.

### F-005 — El flujo de las salidas O2 a O6 de Ctx 01 no está escrito como secuencia
**Scope:** group
**Type:** execution error
**Category:** G8 Orchestration gap
**Members:** specify-requirements, sr-feedback-cycle, sr-improvement-plan, sr-draft-items, sr-coverage-contrast, sr-gate-check, sr-dee-report
**Observation:** el orquestador dice que guarda "the flow order" y escribe una lista de pasos solo para O1. Para las demás salidas hay una tabla de rondas y órdenes sueltas en tres skills (`sr-feedback-cycle`, `sr-improvement-plan`, `sr-draft-items`); no se dice dónde entran de nuevo `sr-coverage-contrast` (incluida la revisión ciega), `sr-gap-questions` (la tabla permite preguntas nuevas en O2) y `sr-dee-report`. **[INFERRED ORDER]** para ese tramo.
**Evidence**
- "This skill orchestrates. It holds the flow order, the rounds, the invariants and" — `SKILL_ctx01.md:15`
- "## Base flow (output O1)" — `SKILL_ctx01.md:57`
- "| O2 (after F1) | Allowed — new-question run 2 | Feedback F2 |" — `SKILL_ctx01.md:137`
- "7. After the plan, the whole gate is re-run (not only the impact set)." — `skills_ctx01/sr-improvement-plan/SKILL.md:38`
- (absent) searched `SKILL_ctx01.md` for a sequence of steps for outputs O2 to O6; it holds only the round table and the close section
**Impact:** en una ronda posterior a O1 ningún archivo fija el orden entre ejecutar el plan, repetir la cobertura y la revisión ciega, repetir `sr-gap-questions`, correr el gate y emitir el DEE; la frase "After the plan" admite leerse como antes o después de ejecutar las filas.

### F-006 — La regla de que una brecha se vuelve pregunta choca con la prohibición de preguntas nuevas desde O3
**Scope:** group
**Type:** execution error
**Category:** G6 Contradiction
**Members:** sr-draft-items, sr-feedback-cycle, sr-improvement-plan, specify-requirements
**Observation:** `sr-draft-items` dice que una LIM sin valor en el corpus genera una pregunta. `sr-improvement-plan` permite reentrar en 01.2–01.5 en cualquier ronda, y la tabla de rondas y `sr-feedback-cycle` prohíben preguntas nuevas desde O3. Para una LIM sin valor que aparezca en O4, dos reglas dan resultados opuestos y ninguna dice qué ocurre.
**Evidence**
- "with no value in the corpus there is no LIM, and the gap becomes a question." — `skills_ctx01/sr-draft-items/SKILL.md:39`
- "provenance, the re-entry sub-stage (01.2–01.5), the impact set, and the" — `skills_ctx01/sr-improvement-plan/SKILL.md:27`
- "- Do not raise or re-ask a question in O3–O6, and do not exceed six outputs." — `skills_ctx01/sr-feedback-cycle/SKILL.md:68`
- "| O3 (after F2) | No — every open question is force-closed | F3 (improvement or approval only) |" — `SKILL_ctx01.md:138`
**Impact:** el caso LIM sin valor en O3–O6 queda sin regla aplicable; el texto no dice si se difiere, se omite o se pregunta.

### F-007 — La escalación `R0` de Ctx 01 no tiene receptor en Ctx 00
**Scope:** group
**Type:** unverifiable
**Category:** G2 Unwired hand-off
**Members:** sr-improvement-plan, specify-requirements → define-problem
**Observation:** `sr-improvement-plan` y el orquestador de Ctx 01 mandan cambios y problemas de contenido a Ctx 00 como `R0`. `AGENTS.md` dice que la persona reabre la etapa anterior como cambio controlado. Ningún miembro de Ctx 00 describe esa reapertura; su único procedimiento de reinicio es para una corrida detenida.
**Evidence**
- "- Do not apply an `R0` change; escalate it to Ctx 00." — `skills_ctx01/sr-improvement-plan/SKILL.md:52`
- "a content problem is an R0 return to Ctx 00." — `SKILL_ctx01.md:60-61`
- "must reopen the earlier stage as a controlled change" — `AGENTS.md:247`
- "an action, apply `.agents/mapurito/contracts/stage-routing.md` and `handoff.md`:" — `AGENTS.md:227`
- "## Restart after a stopped stage" — `SKILL_ctx00.md:101`
- (absent) searched `SKILL_ctx00.md` and every `skills_ctx00/*/SKILL.md` for "R0", "escalat", "reopen" and "returned_upstream"
**Impact:** una fila `R0` se escala "to Ctx 00" sin un miembro que la reciba ni un estado que la registre dentro del grupo.
**Unverifiable because:** el procedimiento de reapertura puede estar en `.agents/mapurito/contracts/stage-routing.md` o `handoff.md`, que no están en la carpeta.

### F-008 — El contrato de claves del baseline entre Ctx 00 y Ctx 01 vive fuera del grupo
**Scope:** group
**Type:** unverifiable
**Category:** G1 Hand-off mismatch
**Members:** dp-freeze-handoff → specify-requirements
**Observation:** Ctx 01 verifica `.approved.decision`, `.approved.by` y selecciona enunciados por `category` con los valores `constraints` y `expected results`. `dp-freeze-handoff` escribe el JSON "following `baseline-schema.md`" y no nombra una clave `approved`; Ctx 00 no usa esos nombres de categoría en plural.
**Evidence**
- "jq -e '.status=="frozen" and .approved.decision=="APROBAR"" — `SKILL_ctx01.md:101`
- "3. **Draft the JSON.** Write `results/ctx00/problem-baseline.json` from the `.md`, item by item, following `baseline-schema.md`." — `skills_ctx00/dp-freeze-handoff/SKILL.md:38`
- "2. **Record the decision.** In section 11 write `Decision: APROBAR`, `Approved by:` the name as the person wrote it, and `Date:` from `date -I`." — `skills_ctx00/dp-freeze-handoff/SKILL.md:37`
- "`statements` of the baseline with category `constraints` or `expected results`" — `skills_ctx01/sr-draft-items/SKILL.md:27`
- (absent) searched `SKILL_ctx00.md` and every `skills_ctx00/*/SKILL.md` for a JSON key `approved` and for the category names `constraints` and `expected results`
**Impact:** si `baseline-schema.md` no define `approved.decision` o los nombres de categoría, la admisión de Ctx 01 no puede dar `true` en su primera comprobación y la selección de material transferido queda vacía.
**Unverifiable because:** las claves exactas están definidas, si lo están, en `references/baseline-schema.md` y `references/record-schema.md`, ausentes.

### F-009 — Los formatos compartidos que todos los miembros usan están en archivos que no están en el grupo
**Scope:** group
**Type:** unverifiable
**Category:** G3 Dangling reference
**Members:** todos los miembros
**Observation:** ambos orquestadores y las 17 skills remiten a `references/*.md` y a `pipeline-layout/` para líneas de ítem, bloque de pregunta abierta, gramática de citas, plantillas del DEE y del formulario, esquemas del baseline y guardrails. Dos skills remiten a `PLAN`.
**Evidence**
- "Formats shared across skills live in `references/record-schema.md`; the JSON shape lives in `references/baseline-schema.md`; the source snapshot rules live in `references/source-registry-schema.md`." — `SKILL_ctx00.md:62`
- "in `references/item-schema.md` (fields and closed codes) and" — `SKILL_ctx01.md:41`
- "Paths follow the root skill `pipeline-layout`." — `SKILL_ctx00.md:40`
- "## Assumptions carried from PLAN §9" — `SKILL_ctx01.md:169`
- "## The round table (identical to the orchestrator and PLAN §4)" — `skills_ctx01/sr-feedback-cycle/SKILL.md:22`
- (absent) searched the folder `input/References` for a `references/` directory, a `pipeline-layout/` directory and a `PLAN` file
**Impact:** los hand-offs H12, H16, H17 y H24 dependen de formatos que el grupo no muestra; sus campos no se pueden comparar productor contra consumidor.
**Unverifiable because:** el contenido de esos archivos decide si los campos y los formatos concuerdan.

### F-010 — El layout recibido no coincide con el declarado y faltan dos etapas
**Scope:** group
**Type:** unverifiable
**Category:** G12 Unclear boundary
**Members:** define-problem, specify-requirements, dp-order-material, dp-close-feedback
**Observation:** los archivos declaran `skills/<name>/SKILL.md`, `define-problem/SKILL.md` y `../../SKILL.md`; la carpeta recibida tiene `skills_ctx00/`, `skills_ctx01/`, `SKILL_ctx00.md` y `SKILL_ctx01.md`. `AGENTS.md` nombra además las etapas ctx02 y ctx03 y un producto final que solo ctx03 produce.
**Evidence**
- "Load each from its folder under `skills/` (`skills/<name>/SKILL.md`); each" — `SKILL_ctx00.md:44`
- "define-problem/                ← ctx00  (SKILL.md, skills/dp-*, references/)" — `AGENTS.md:106`
- "input starts a new run through **Restart after a stopped stage** in `../../SKILL.md`." — `skills_ctx00/dp-close-feedback/SKILL.md:127`
- "| **ctx02** | `resolve-architecture-v2/SKILL.md` | requirements baseline | architecture, hardware references, plan, **V1** + **V2** | V1 (hardware), V2 (final design) |" — `AGENTS.md:82`
- "Final product: `results/ctx03/final-spec.md` (the implementation document for the" — `AGENTS.md:94`
- (absent) searched `input/References` for folders named `define-problem`, `specify-requirements`, `skills`, `resolve-architecture-v2` and `compile-build-package-v2`, and for a `SKILL.md` at the root
**Impact:** las rutas relativas citadas no resuelven dentro de la carpeta; el orquestador y las skills subordinadas no se pueden emparejar por ruta, y el propósito declarado (hasta un paquete de construcción) no puede cumplirse con los miembros presentes.
**Unverifiable because:** el repositorio real puede tener el layout declarado y las etapas ausentes; la carpeta no lo muestra.

### F-011 — Los tokens de decisión se usan con dos significados y Ctx 00 no usa `AJUSTAR`
**Scope:** group
**Type:** execution error
**Category:** G10 Vocabulary drift
**Members:** sr-gate-check, sr-dee-report, sr-feedback-cycle, dp-close-feedback, define-problem
**Observation:** `AGENTS.md` fija `APROBAR`, `AJUSTAR`, `DETENER` como decisiones humanas literales y excluye `SEGUIR` como aprobación. `sr-gate-check` usa `AJUSTAR` y `SEGUIR` como veredicto calculado. Ctx 00 no emplea `AJUSTAR`: pide a la persona "request adjustments" en texto libre.
**Evidence**
- "(`APROBAR`, `AJUSTAR`, `DETENER`) are human decisions. These tokens are literal:" — `AGENTS.md:36`
- "`SEGUIR`, `pass` or a vague reply." — `AGENTS.md:39`
- "and the warnings separated from verdicts. Compute the verdict: `AJUSTAR` if any" — `skills_ctx01/sr-gate-check/SKILL.md:63`
- "gate FAILs; otherwise `SEGUIR`." — `skills_ctx01/sr-gate-check/SKILL.md:64`
- "ask the person to write `APROBAR` with their name, or to request adjustments, and present the document." — `skills_ctx00/dp-close-feedback/SKILL.md:26`
- (absent) searched `SKILL_ctx00.md` and every `skills_ctx00/*/SKILL.md` for the token `AJUSTAR`
**Impact:** el mismo token es veredicto de máquina en un lugar y respuesta humana en otro; en Ctx 00 la petición de ajustes no usa el token literal que `AGENTS.md` exige para toda decisión.

### F-012 — El cierre forzado (forced closure) nombra tres mecanismos distintos
**Scope:** group
**Type:** execution error
**Category:** G6 Contradiction
**Members:** define-problem, dp-close-feedback, sr-feedback-cycle
**Observation:** en `AGENTS.md` es una directiva de la persona tras la cual el agente decide el valor; en Ctx 00 es la misma directiva pero sin elegir valor; en Ctx 01, en O3, es un cierre de toda pregunta abierta que el texto describe sin directiva humana.
**Evidence**
- "decision: it is a per-question directive by which the person closes one question" — `AGENTS.md:40`
- "without giving content. The agent then decides by the minimum-viable criterion" — `AGENTS.md:41`
- "In ctx00 a forced closure chooses no value (this stage overrides the" — `SKILL_ctx00.md:90`
- "`OQ` is closed as a forced assumption, with an owner and a closure criterion," — `skills_ctx01/sr-feedback-cycle/SKILL.md:46`
**Impact:** un lector del grupo no puede saber quién dispara un cierre forzado en O3, quién es el "owner" de esa suposición ni si el agente elige valor.

### F-013 — `R0`, `R1` y `R2` significan niveles de escalación en `AGENTS.md` y clases de ajuste internas en Ctx 01
**Scope:** group
**Type:** execution error
**Category:** G10 Vocabulary drift
**Members:** sr-improvement-plan
**Observation:** `AGENTS.md` define `R0` alcance, `R1` requisitos y `R2` diseño como escalaciones; `sr-improvement-plan` usa `R1` y `R2` para cambios que "stays within Ctx 01".
**Evidence**
- "(`R0` scope, `R1` requirements, `R2` design), not an edit. (Inside ctx02/ctx03," — `AGENTS.md:50`
- "`R1` or `R2` and stays within Ctx 01." — `skills_ctx01/sr-improvement-plan/SKILL.md:33`
**Impact:** dentro de Ctx 01 un `R1` es un cambio interno y, en el vocabulario de `AGENTS.md`, `R1` sería una escalación hacia requisitos; `AGENTS.md` avisa del solapamiento en ctx02/ctx03 pero no en Ctx 01.

### F-014 — Dos vocabularios de procedencia sin correspondencia declarada
**Scope:** group
**Type:** execution error
**Category:** G10 Vocabulary drift
**Members:** dp-problem-objectives, dp-gap-search, sr-draft-items
**Observation:** `AGENTS.md` y Ctx 01 definen la procedencia como `declarado`, `derivado`, `propuesto`; los miembros de Ctx 00 usan `[D]`, `[R]`, `[P]` con otras definiciones.
**Evidence**
- "a datasheet snapshot or a human answer. Otherwise it is `derivado` (operation" — `AGENTS.md:46`
- "Anything you chose that is not in the material is `[P]` and is set apart visually; anything derived from cited material is `[R]`; anything quoted is `[D]` with its citation." — `skills_ctx00/dp-problem-objectives/SKILL.md:24`
- "Mark `declarado` only when the value, unit and operator all appear in the literal" — `skills_ctx01/sr-draft-items/SKILL.md:53`
- (absent) searched `SKILL_ctx00.md` and every `skills_ctx00/*/SKILL.md` for "declarado", "derivado" and "propuesto"
**Impact:** ningún miembro dice cómo `[R]` ("derived from a verified source") se corresponde con `derivado` ("operation shown"); la regla común de `AGENTS.md` y las marcas de Ctx 00 hablan en términos distintos.

## 6. Concepts vs execution

| Concept | Sound? | Implemented by current instructions? | Evidence |
|---|---|---|---|
| Etapas estrictas con hand-off solo por archivos y hashes que atan la cadena | yes | partly | F-008, F-009; "Hand-off between stages is only through files" `AGENTS.md:126` |
| Un orquestador por etapa que carga sub-skills una a una | yes | partly | Ctx 00 completo; Ctx 01 solo para O1 (F-005) |
| La persona decide cada compuerta con un token literal | yes | partly | F-011, F-012 |
| Intake numerado e inmutable con citas literales verificadas contra él | yes | yes | "Immutability: once numbering is finished, never edit" `skills_ctx00/dp-order-material/SKILL.md:42`; excepto F-004 |
| Una pregunta solo si hay evidencia, impacto y no es derivable (sin cuota) | yes | partly | F-004, F-006 |
| Cobertura hacia atrás más revisión ciega independiente para hallar omisiones | yes | partly | F-002 |
| El gate calcula y expone; la persona decide | yes | partly | F-001, F-011 |
| Plan de mejora antes de tocar ítems, con conjunto de impacto y escalación de lo que cruza la frontera de Ctx 00 | yes | partly | F-003, F-007, F-013 |
| Tope de rondas con cierre forzado para terminar los ciclos | yes | yes | tres rondas en Ctx 00 y seis salidas en Ctx 01; el término en F-012 |
| Procedencia marcada y citas literales para cada valor | yes | partly | F-014 |

## 7. Structural verdict

**Verdict:** CONTINUE
**Where the problems sit:** members
**Confidence:** medium — faltan los ocho archivos `references/*.md`, `pipeline-layout/`, los contratos de enrutamiento y las etapas ctx02 y ctx03, que no se pueden leer.
**Rationale:** los hallazgos confirmados son errores de ejecución en hand-offs concretos (F-001 a F-006) y en el vocabulario (F-011 a F-014); ninguno cambia cómo se conectan los miembros, y las filas de la sección 6 sobre etapas con hand-off por archivos y sobre un orquestador por etapa describen ideas sólidas que el texto implementa en parte. La estructura se puede seguir de punta a punta en ambos cúmulos: cada orquestador carga sus skills (aristas de control con ambos lados), el hand-off entre etapas es explícito por ambos lados (H17) y los ciclos de feedback declaran su fin (tres rondas; seis salidas). Los hallazgos no verificables (F-007 a F-010) dependen de archivos fuera de la carpeta, pero ninguno de sus resultados posibles altera la forma del grupo: cada uno daría, como mucho, otro error de ejecución en un hand-off, así que `DEFER` no aplica. `SPLIT_INTO_SUBGROUPS` no aplica porque los dos cúmulos son etapas de una misma cadena declarada en `AGENTS.md`, unidas por un hand-off explícito, y los hallazgos de ejecución aparecen en ambos cúmulos sin que el otro sea un bloque sano (F-004 en Ctx 00; F-001 a F-003, F-005 y F-006 en Ctx 01; F-008 a F-014 cruzan etapas). `REDO_FROM_PHASES` no aplica porque no hay un error de concepto confirmado en la estructura que conecta.

## 8. Limits of this analysis

No se examinó nada que exija ejecutar la metodología: el comportamiento real de los hooks y del guard de escritura, la disponibilidad de subagentes (de la que dependen el modo independiente de las verificaciones y de la revisión ciega) y de búsqueda web, y el contenido de `references/*.md`, `pipeline-layout/`, `PLAN` y `.agents/mapurito/*`. Los hand-offs entre secciones del mismo documento (H2 a H8, H20, H22) se clasificaron `implicit` por coincidencia de nombre y por el orden de la tabla del orquestador; ese orden se leyó, no se dedujo. Los hand-offs H12 y H16 se marcaron `explicit` por lo que dicen ambos lados, aunque sus formatos dependen de archivos ausentes. Candidatos descartados tras comprobarlos: solape entre `dp-gap-search` y `sr-gap-questions` (cada una se carga solo desde su orquestador y trabaja sobre artefactos distintos); conversión de formatos del material de entrada (`dp-order-material` y `AGENTS.md` concuerdan en texto o Markdown, el texto no dice quién convierte, sin contradicción); alcance del tope de 8 preguntas por "run" (término sin definir, sin choque comprobable). La carpeta `input/References` es un recorte de un repositorio mayor.

**Verification:** yo mismo, en una pasada aparte leyendo desde los archivos y no desde memoria (sin subagente, porque el entorno no autoriza lanzar uno sin que el usuario lo pida); 92 citas del reporte y 299 de las cards comprobadas contra los archivos citados con un comparador de texto normalizado (se ignoran `*` y comillas inversas), más 36 frases entre comillas sin ubicación comprobadas contra el corpus; correcciones: 1 cita de card con inicio de frase equivocado, 4 números de línea en `boundary.md`, 3 frases entre comillas que no eran literales (dos títulos de hallazgo y `stay`/`stays`) y un verbo que sonaba a remedio; estructura de los 14 hallazgos, veredicto único y filas de la sección 6 comprobados.
