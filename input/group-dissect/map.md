# Group interface map

Regla de estado aplicada: un hand-off es `explicit` solo si el productor lo declara y el consumidor nombra su origen. Cuando dos secciones del mismo documento de trabajo se pasan solo por coincidencia de nombre (`problem-definition.md` sección N), el estado es `implicit`, aunque el orden lo fije la tabla del orquestador; eso se anota en la columna `mismatches`.

## Hand-offs

| id | from → to | output → input | basis | status | mismatches |
|---|---|---|---|---|---|
| H1 | dp-order-material → dp-problem-objectives | `intake.md`, sección 1, líneas `SOL-nn` (sección 7) → sección 1 + `intake.md` + `SOL-nn` | name; el consumidor nombra al productor para `SOL-nn` | explicit | ninguno visible |
| H2 | dp-order-material → dp-stakeholders-environment | `intake.md`, sección 1 → secciones 1–3 + `intake.md` | name | implicit | orden fijado solo por la tabla de `define-problem` |
| H3 | dp-order-material → dp-boundary-scope | ídem → secciones 1–4 + `intake.md` | name | implicit | ídem |
| H4 | dp-order-material → dp-normative-sources | ídem → secciones 1–5 + `intake.md` | name | implicit | ídem |
| H5 | dp-problem-objectives → dp-stakeholders-environment | secciones 2–3 → secciones 1–3 | name | implicit | ídem |
| H6 | dp-problem-objectives → dp-boundary-scope | `OBJ-nn` (sección 3) → `traces to` | name | implicit | ídem |
| H7 | dp-stakeholders-environment → dp-boundary-scope | sección 4 → secciones 1–4 | name | implicit | ídem |
| H8 | dp-boundary-scope → dp-normative-sources | sección 5 → `active` "applies to the scope of section 5" | name | implicit | ídem |
| H9 | dp-normative-sources → dp-verify-citations | `sources/SRC-nn.md` → `sources/SRC-nn.md` | name + declared (el productor explica por qué el nombre es obligatorio) | explicit | ninguno visible |
| H10 | dp-problem-objectives, dp-stakeholders-environment, dp-boundary-scope, dp-normative-sources → dp-gap-search | sección escrita → líneas `CAND-nn` en `candidates.md` | declared | explicit | ninguno visible |
| H11 | dp-gap-search → dp-close-feedback | `candidates.md` → bloques `OQ-nn` en la sección 8 | declared | explicit | ninguno visible |
| H12 | dp-verify-consistency ↔ dp-gap-search | pregunta `contradiction` en sección 8 ↔ "raised by the consistency skill" | declared | explicit | numeración `OQ-nn` de esas preguntas no se dice (unverifiable) |
| H13 | dp-close-feedback → dp-freeze-handoff | `problem-definition.md` aprobado + `APROBAR` → mismo | declared | explicit | ninguno visible |
| H14 | dp-close-feedback → define-problem | `CONTEXT-ctx00.md` con `not_approved`, `STAGE_STOPPED` | declared | explicit | ninguno visible |
| H15 | dp-freeze-handoff → define-problem | firmante, ruta y hash → `STAGE_APPROVED` | declared | explicit | ninguno visible |
| H16 | define-problem → dp-freeze-handoff | `events.jsonl` (`VERIFICATION_RESULT`, `checked`) → comprobación de citas | declared | explicit | el significado de `checked` y de `[cite: ` depende de `record-schema.md` (ausente) |
| H17 | dp-freeze-handoff → specify-requirements | `problem-baseline.json`, `.sha256`, `CONTEXT-ctx00.md` → admisión de Ctx 01 | declared (ambos lados) | explicit | **Fields:** Ctx 01 usa `.approved.decision`, `.approved.by`, `.statements[].category`; Ctx 00 no lista esas claves (unverifiable, F-008) |
| H18 | specify-requirements → sr-gap-questions | admisión → candidatos de pregunta | declared | explicit | ninguno visible |
| H19 | sr-gap-questions → sr-draft-items | datos `derivable` "drafted by `sr-draft-items`" | declared por el productor | one_sided_producer | el consumidor no lista esa entrada |
| H20 | sr-draft-items → sr-coverage-contrast | `record.json` `items` con `deriva_de` → `record.json` | name | implicit | orden fijado por el orquestador (paso 3) |
| H21 | sr-coverage-contrast → sr-draft-items | candidatos de omisión → "re-enter `sr-draft-items`" | declared por el productor | one_sided_producer | el consumidor no los lista (F-002) |
| H22 | sr-draft-items, sr-coverage-contrast, sr-gap-questions → sr-gate-check | `record.json` → `record.json` | name | implicit | orden fijado por el orquestador |
| H23 | sr-gate-check → sr-dee-report | "gate result" → "the gate result from `sr-gate-check`" | declared por el consumidor | one_sided_consumer | **Location/timing:** el productor escribe filas en la sección 5 de un DEE que aún no existe; el consumidor espera un "gate result" sin archivo (F-001) |
| H24 | sr-dee-report → sr-feedback-cycle (vía la persona) | `response-form.md` → `response-form.md` | name + declared | explicit | `Q-id` vs `OQ`: mapeo no explicado |
| H25 | sr-feedback-cycle → sr-improvement-plan | respuestas `Q-id` y temas `T-id` clasificados → mismos | declared | explicit | ninguno visible |
| H26 | sr-improvement-plan → sr-draft-items | `improvement-plan.md` → `improvement-plan.md` | name + declared | explicit | ninguno visible |
| H27 | sr-improvement-plan → sr-dee-report | marca `relaxation` → "the DEE then requests explicit confirmation" | declared por el productor | one_sided_producer | el consumidor no la menciona (F-003) |
| H28 | sr-improvement-plan → define-problem (Ctx 00) | cambios `R0` → "escalate it to Ctx 00" | declared por el productor | one_sided_producer | ningún miembro de Ctx 00 recibe la escalación (F-007) |
| H29 | sr-feedback-cycle → specify-requirements | `APROBAR` → "the orchestrator's freeze" | declared (ambos lados) | explicit | ninguno visible |
| H30 | sr-feedback-cycle → sr-gap-questions | reglas de ronda, tope de preguntas | declared (ambos lados) | explicit | "run" sin definir (ver check 8) |
| H31 | sr-coverage-contrast → sr-gate-check | comandos de cobertura → "Run the coverage and admission commands" | declared por el consumidor | one_sided_consumer | ninguno visible |

Fuera de la tabla: `specify-requirements` → etapa ctx02 (`requirements-baseline.json`): el consumidor está en `AGENTS.md` pero no en el grupo.

Aristas de control (R), todas con ambos lados: `define-problem` → 10 skills `dp-*` (tabla de skills y de pasos; cada `description` dice "loaded by define-problem"); `specify-requirements` → 7 skills `sr-*` (tabla de skills; cada `description` dice "loaded by specify-requirements").

## Matrix (rows = producer, columns = consumer)

Etapa Ctx 00 (cabeceras abreviadas: ord = dp-order-material, obj = dp-problem-objectives, stk = dp-stakeholders-environment, bnd = dp-boundary-scope, nrm = dp-normative-sources, vci = dp-verify-citations, vco = dp-verify-consistency, gap = dp-gap-search, clo = dp-close-feedback, frz = dp-freeze-handoff, dpr = define-problem, sre = specify-requirements):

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

Etapa Ctx 01 (gap = sr-gap-questions, drf = sr-draft-items, cov = sr-coverage-contrast, gat = sr-gate-check, dee = sr-dee-report, fbk = sr-feedback-cycle, imp = sr-improvement-plan, sre = specify-requirements, dpr = Ctx 00):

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

## Checks

1. **Unmet inputs.** Una entrada con origen `member:<id>` sin salida que la cubra: `sr-dee-report` ← "the gate result from `sr-gate-check`" (H23): `sr-gate-check` existe y produce filas de la sección 5 y el evento `gate_evaluated`, pero ningún archivo llamado así. Entradas obligatorias sin origen declarado: las secciones de `problem-definition.md` y `intake.md` que leen `dp-problem-objectives`, `dp-stakeholders-environment`, `dp-boundary-scope`, `dp-normative-sources` (la fuente real es `dp-order-material`; ver H1–H8); `record.json`, `problem-baseline.json` en `sr-*` (origen: Ctx 00 y `sr-draft-items`, sin nombrar al miembro). Entradas externas ausentes: `pipeline-layout/guardrails.md`, `references/*.md`.
2. **Orphan outputs.** (a) Candidatos de omisión de `sr-coverage-contrast` (H21); (b) marca `relaxation` de `sr-improvement-plan` (H27); (c) cambios `R0` (H28); (d) `not_asked` de `sr-gap-questions` (ningún miembro ni el DEE lo consume; informativo, sin hand-off declarado); (e) eventos `questions_raised`, `items_drafted`, `coverage_contrasted`, `gate_evaluated`, `dee_emitted`, `improvement_planned` sin lector declarado en el grupo (informativo); (f) `requirements-baseline.*` con consumidor fuera del grupo (ctx02, nombrado en `AGENTS.md`).
3. **Dangling references.** Ver `boundary.md`, tabla "Rutas sin resolver": 8 archivos de `references/`, `pipeline-layout/`, `PLAN`, 6 rutas `.agents/` y 2 `.claude/`, las etapas ctx02/ctx03, `skills/`, `../../SKILL.md`. No hay referencias a miembros inexistentes por id.
4. **Mismatches.** H17 (claves del baseline, unverifiable), H23 (ubicación/momento del "gate result"). Convenciones de ruta distintas para `references/`: `../../references/...` en `dp-*` y `references/...` en `sr-*` (depende del layout real; unverifiable).
5. **Trigger overlap.** Ninguno entre puntos de entrada: `define-problem` ("starting the build-package process on a new problem") y `specify-requirements` ("turn a frozen Ctx 00 problem baseline") cubren peticiones distintas, y las 17 skills restantes declaran "not invoked directly". Se examinó `dp-gap-search` frente a `sr-gap-questions` (mismo oficio, distinta etapa): candidato descartado porque cada una se carga solo desde su orquestador y operan sobre artefactos distintos.
6. **Entry points, reachability and cycles.** Entry points `yes`: `define-problem`, `specify-requirements`. `unclear`: ninguno. Aristas: R (17) + H1–H31. Alcanzabilidad: las 17 skills subordinadas se alcanzan desde su orquestador por una arista R; ninguna inalcanzable. Ciclos: C1 (Ctx 00) `dp-close-feedback` ↔ persona, sin entrada de usuario propia fuera de `define-problem`; fin declarado: tres rondas, `APROBAR` o `not_approved`. C2 (Ctx 01) `sr-dee-report` → persona → `sr-feedback-cycle` → `sr-improvement-plan` → `sr-draft-items` → … → `sr-gate-check` → `sr-dee-report`; entra por `specify-requirements`; fin declarado: seis salidas, `APROBAR` o `DETENER`; el tramo `sr-draft-items` → … → `sr-gate-check` en rondas ≥ 2 es **[INFERRED ORDER]**. Componentes: 1 (Ctx 00 y Ctx 01 unidos por H17) más el documento `AGENTS.md`. Cúmulos densos: Ctx 00 (11 miembros) y Ctx 01 (8 miembros), unidos por un solo hand-off explícito (H17) y por el borde sin receptor H28.
7. **Orchestrators.** `define-problem` y `specify-requirements`, uno por etapa; no hay orquestadores en competencia. `AGENTS.md` describe además el modo de corrida completa (§6) y un adaptador de enrutamiento (Mapurito) que no está en el grupo. Ningún miembro del grupo secuencia la cadena ctx00 → ctx01.
8. **Vocabulary conflicts.** (a) `SEGUIR`/`AJUSTAR`: veredicto calculado en `sr-gate-check` y, a la vez, respuesta humana que `AGENTS.md` prohíbe leer como aprobación (F-011). (b) "forced closure": directiva `CERRAR_FORZADO` (AGENTS, ctx00) frente a cierre automático en O3 (`sr-feedback-cycle`) (F-012). (c) `R0`/`R1`/`R2`: niveles de escalación (AGENTS) frente a clases de ajuste dentro de Ctx 01 (F-013). (d) Procedencia: `[D]/[R]/[P]` (ctx00) frente a `declarado/derivado/propuesto` (AGENTS, ctx01) (F-014). (e) "run" en "8 questions per run": sin definición. (f) `Q-id` (formulario, AGENTS) frente a `OQ` (ítem) en ctx01. (g) `OQ-nn`/`FB-n/OQ-nn` (ctx00) y `OQ` (ctx01) comparten sigla con estructuras distintas.
9. **Shared assumptions.** *environment:* comandos desde la raíz con `jq`, `sha256sum`, `grep` en ambas etapas (concuerdan); subagentes opcionales en ambas (`SKILL_ctx00.md` Stop rule 5; `SKILL_ctx01.md` Stop rule 3), `AGENTS.md` anota que el perfil de Claude Code los niega (el respaldo en línea está previsto en las tres). *order:* orden estricto de etapas y de pasos (concuerdan). *state:* aguas arriba de solo lectura y hashes que atan la cadena (concuerdan, el mecanismo vive en contratos ausentes). *language:* `AGENTS.md` pide artefactos en inglés; los códigos cerrados de ctx01 están en español (`declarado`, `procedencia`, `estado: abierta`) y los tokens de decisión también; no contradice a ningún miembro, pero no se dice si es intencional (unverifiable). *tooling:* búsqueda web solo en `dp-normative-sources`; su disponibilidad no se puede comprobar.
10. **Hand-off completeness** (para los hand-offs de la traza):
    - H17 (Ctx 00 → Ctx 01): qué cruza, sí (archivos y orden de lectura); formato y lugar, sí (`results/ctx00/`); quién arranca el consumidor, sí (la persona, `AGENTS.md` §4, y "Do not start Ctx 01 from this stage"); límites, sí (solo lectura); caso vacío o inválido, sí (admisión: "If any fails, do not start"); las claves exactas dependen de `baseline-schema.md` (ausente).
    - H23 (gate → DEE): qué cruza, no (sin archivo); lugar, no; quién arranca el consumidor, sí (orquestador, paso 4); límites, parcial; caso vacío o inválido, no.
    - H21 (candidatos de omisión → re-entrada): quién arranca el consumidor y con qué instrucción, parcial ("re-enter `sr-draft-items`"); lo demás, no.
    - H27 (`relaxation` → DEE): quién consume, no; caso en que el DEE no lo pida, no.
    - H28 (`R0` → Ctx 00): qué cruza, no; lugar, no; quién arranca el consumidor, no; límites, no; caso inválido, no.
    - H24–H26 (formulario → plan → ítems): completos en lo que cruza, formato y lugar; quién arranca, sí ("loaded by specify-requirements between outputs / after feedback").
