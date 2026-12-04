# Navaja_ dissection — `group2_methodology_agents.zip` (25 files)

Run per `pSkills\Navaja_.md`. Per file: **Concept**, **the trip**, **Issues**, and **Relationship to the other files** in the archive — the relationship stated per file, with the map collected in §25.

---

## 0. What was handed over

One zip, 84 KB, 25 Markdown files, no manifest, no README, no `references/`, no `pipeline-layout/`, no `.codex/`. The archive is **not one system**: it is four enclaves that share a vocabulary but not a chain. That classification is the first finding, and everything after it is read accordingly.

| # | File | Kind | Bytes | Enclave | Missing dependencies |
|---|---|---|---|---|---|
| 1 | `AGENTS.md` | Agent definition (entry point) | 17 569 | **A** build-package | ctx02/ctx03 skills, `pipeline-layout/`, `.agents/mapurito/*` |
| 2 | `SKILL_ctx00.md` | Skill (orchestrator) | 11 819 | A | `references/record-schema.md`, `baseline-schema.md`, `source-registry-schema.md`, `elicitation-guide.md`, `sufficiency-checklist-s00.md` |
| 3 | `dp-order-material` | Skill (leaf) | 5 478 | A | `../../references/record-schema.md` |
| 4 | `dp-problem-objectives` | Skill (leaf) | 3 696 | A | same |
| 5 | `dp-stakeholders-environment` | Skill (leaf) | 2 378 | A | same |
| 6 | `dp-boundary-scope` | Skill (leaf) | 3 321 | A | same |
| 7 | `dp-normative-sources` | Skill (leaf) | 5 084 | A | same + `source-registry-schema.md` |
| 8 | `dp-gap-search` | Skill (leaf) | 6 538 | A | same |
| 9 | `dp-verify-citations` | Skill (leaf) | 3 408 | A | same |
| 10 | `dp-verify-consistency` | Skill (leaf) | 3 770 | A | same |
| 11 | `dp-close-feedback` | Skill (leaf) | 8 306 | A | same + `sufficiency-checklist-s00.md` |
| 12 | `dp-freeze-handoff` | Skill (leaf) | 8 483 | A | `baseline-schema.md` |
| 13 | `SKILL_ctx01.md` | Skill (orchestrator) | 10 810 | A | `references/records.md`, `item-schema.md`, `templates.md`, `pipeline-layout/guardrails.md` |
| 14 | `sr-gap-questions` | Skill (leaf) | 3 206 | A | `item-schema.md` |
| 15 | `sr-draft-items` | Skill (leaf) | 4 036 | A | `item-schema.md`, `guardrails.md` |
| 16 | `sr-coverage-contrast` | Skill (leaf) | 2 983 | A | `item-schema.md` |
| 17 | `sr-gate-check` | Skill (leaf) | 4 921 | A | `item-schema.md`, `templates.md` |
| 18 | `sr-dee-report` | Skill (leaf) | 2 704 | A | `templates.md` |
| 19 | `sr-feedback-cycle` | Skill (leaf) | 3 490 | A | `item-schema.md`, `templates.md` |
| 20 | `sr-improvement-plan` | Skill (leaf) | 2 729 | A | `item-schema.md` |
| 21 | `16.md` | Project instructions | 15 292 | **B** V-SIL v3 | all `.agents/skills/{S0,G0,S1,G1,S2,G2,RFD}_*`, `marconi-*`, `vsil-hil-usage`, `.codeanvil/`, `codeanvil` CLI |
| 22 | `17.md` | — | 15 292 | B | **byte-identical to 16** (SHA-256 prefix `64540DEB2354`) |
| 23 | `15.md` | Project instructions (superseded) | 12 743 | B | as 16, plus it lacks the sections 16 added |
| 24 | `12.md` | Format specification | 5 527 | **C** audit profile | `../templates/default.json`, `profiles/`, `archive/profiles/`, the app that validates |
| 25 | `18.md` | Prompt (audit) | 16 763 | **D** scaffold SOTA | `scaffold/`, `scaffold/_meta/manifest.json` |

**Duplicates and versions.** `17.md` is `16.md` byte-for-byte — a packaging error, not a document. `15.md` is an earlier, thinner `16.md`: it lacks the legacy-terminology block, the `S1_design_system` and `S2_implement_subsystems` skill rows, the execution-targets and hardware/MCP sections, and `VL-0`; both carry the `G0-X` sentence. Nothing in any of the three states a version, a date, or which supersedes which.

**Packaging renames that break the text.** The archive flattens each stage root into a single file and a folder: `define-problem/SKILL.md` → `SKILL_ctx00.md`, `define-problem/skills/` → `skills_ctx00.md/`. Three consequences are textual, not stylistic: (i) every `../../references/*.md` path in the ten `dp-*` skills now resolves to `<archive>/references/`, which does not exist; (ii) two skills point at `../../SKILL.md` (the orchestrator) — `dp-order-material` and `dp-close-feedback`, four references between them — which resolves to a missing file because the orchestrator is named `SKILL_ctx00.md`; (iii) `SKILL_ctx00.md` states "each folder name equals its skill `name`", which is false in the bundle (`skills_ctx00.md/dp-order-material/` is not `dp-order-material`'s parent in the tree the text assumes, and the orchestrator folder `define-problem` is gone).

---

## 1. `AGENTS.md` — Build-Package Methodology

**Concept.** The entry point for a four-stage, agent-run pipeline that turns a raw project document into a **Build Package**: "a complete, traceable, human-approved specification a developer can implement without re-deciding anything." Its organising claim is a division of authority: the agent drafts, checks and presents; "A person decides every gate." Eight principles carry the method — never invent (`declarado` / `derivado` / `propuesto` provenance), upstream read-only with `R0`/`R1`/`R2` escalations instead of edits, hashes binding stage to stage, and an explicit "no evaluation material" rule. The trick is that the chain's integrity is carried by *files and hashes*, not by conversation: "No stage relies on conversation memory of a previous one."

**Trip.** 1) Read AGENTS.md, invoke the native Mapurito skill so the write guard activates, then `pipeline-layout/SKILL.md`, then exactly one stage. 2) Select input per the explicit/zero/one/multiple rule. 3) Run the stage until a human stop; the person answers `APROBAR`, `AJUSTAR` or `DETENER`. 4) On freeze: verify hashes, report paths, stop. 5) For a full run: ctx00 → ctx01 → ctx02 → ctx03, each in an isolated context, with the person re-entering `Run ctx0N` between stages. 6) On resume, reconcile state, events, decision, artifacts and hashes before routing.

**Issues.**

1. **"Only entry point" is contradicted twice in its own opening.** *Where:* §2, "Each stage's `SKILL.md` is its **only entry point**", against the harness paragraph, "For running, resuming or inspecting Mapurito, read `.agents/skills/mapurito/SKILL.md` and follow its common contracts **before selecting a stage**". *What goes wrong:* two different files claim to be read first, and only one of them is in the archive. An agent that follows §2 skips the harness contracts (write guard, routing, handoff); one that follows the harness paragraph never reaches §2's strict order. *Type:* execution error, member-level.

2. **Four stages declared, two delivered.** *Where:* §2's table (`ctx02` → `resolve-architecture-v2/SKILL.md`, `ctx03` → `compile-build-package-v2/SKILL.md`) against an archive containing neither folder, nor any `ra-*` or `cb-*` skill. *What goes wrong:* `Run Full methodology` (§6) cannot complete past ctx01; §5's start-condition rows for ctx02/ctx03 name hashes (`architecture-baseline.sha256`, `inputs.baseline_sha256`) that nothing in the archive can produce; and §2's final product (`results/ctx03/final-spec.md`) is unreachable. *Type:* execution error, member-level. (It is also the set's largest single gap — see §25.)

3. **`SEGUIR` is both forbidden as approval and produced as a verdict.** *Where:* §1.1, "Never infer approval from silence, `SEGUIR`, `pass` or a vague reply", against `sr-gate-check`, "Compute the verdict: `AJUSTAR` if any gate FAILs; otherwise `SEGUIR`." *What goes wrong:* the stage's own machinery emits a token that the governing document names as never-approval. A person replying `SEGUIR` to a DEE is behaving exactly as the gate's output invites, and the agent must now decide whether that is the gate echoing or the person deciding. *Type:* concept error at the set level — the token vocabulary was designed in two places.

**Relationship.** → `SKILL_ctx00.md`, `SKILL_ctx01.md` (the only two stage entry points it routes to; it describes four). → all 17 leaf skills, indirectly, via "it loads its own `skills/<prefix>-*/SKILL.md`". ⇢ `16.md`: both files are the "read this first" document of a methodology and both print the filename `AGENTS.md`; in this archive only one of them has it. ⊘ `12.md`, `18.md`, all of enclave B's skills: never mentioned.

---

## 2. `SKILL_ctx00.md` — `define-problem`

**Concept.** The ctx00 orchestrator: a heterogeneous intake becomes an approved problem definition plus a frozen JSON baseline, before any requirement or architecture exists. It owns the seven-step order, the working-file list, the three feedback rounds and the two gap-search re-runs, and it deliberately holds no sub-stage detail. Four rules: the person decides; human validation only at the end; the agent never approves; never invent. Its most careful design decision is that open questions **accumulate** across steps 1–5 without stopping the flow, and are presented together at the single human review.

**Trip.** 1) Initialise or resume `state.json` / `events.jsonl`. 2) Step 1 `dp-order-material` → `dp-verify-consistency` part A on section 1. 3) Steps 2–5: objectives, stakeholders, boundary, normative sources, each verified and followed by `dp-gap-search` in section mode. 4) Step 6 `dp-close-feedback`: consolidate, structure checklist, gap-search full mode, whole-document citations and consistency, present, take `APROBAR`. 5) Step 7 `dp-freeze-handoff`: freeze JSON, equivalence checks, three hand-off files, stop — "Ctx 01 is not started".

**Issues.**

1. **"The two verification skills" is three skills.** *Where:* Stop rule 5, "Run the two verification skills in an independent context when the environment offers subagents", against the step table, where `dp-verify-citations`, `dp-verify-consistency` **and** `dp-gap-search` all appear in the Verification column. *What goes wrong:* whichever two the agent picks, the third runs inline and is therefore reported as "less reliable" — and for step 2 the third is `dp-verify-citations`, the control that guards the entire citation chain. *Type:* execution error.

2. **The forced-closure token has three spellings across two stages.** *Where:* here, "`CERRAR_FORZADO: <OQ-nn>`"; in `AGENTS.md` §1.1, "`CERRAR_FORZADO: <Q-id>`"; in ctx01's response form and `sr-improvement-plan`, `Q-id`. *What goes wrong:* the person is told to type an identifier form that exists only inside one stage's record; in ctx01 the form uses `Q-` and the record uses `OQ-`, so a literal `CERRAR_FORZADO: Q-03` cannot be matched against `.items[]` ids. The token that authorises closure without content is the one token whose grammar is not fixed. *Type:* execution error at the set level.

**Relationship.** ← `AGENTS.md` (routed as the ctx00 entry). → ten `dp-*` skills, seven of them in a fixed order and three cross-cutting. → ctx01: three files (`problem-baseline.json`, `.sha256`, `CONTEXT-ctx00.md`) plus the approved `.md`; `SKILL_ctx01.md` consumes exactly those. ⊘ ctx02/ctx03: present in AGENTS.md's chain, absent from the archive.

---

## 3. `dp-order-material`

**Concept.** Turns the input into one numbered, immutable statement per line (`- STM-nn · <literal text>`) and classifies every statement in section 1. Everything downstream cites these numbers, so the file is written once and never edited. The design bet is that a fixed, citable text layer is what makes later "literal citation" verification possible at all.

**Trip.** 1) Flatten without interpreting; record unreadable fragments as `Reading limitation:` lines, not statements. 2) Chunk long inputs by natural sections, writing `intake.md` as each chunk completes. 3) Number sequentially; write `Total statements: N` as line 1. 4) Freeze: never edit, renumber or insert. 5) Recount — consecutive, no duplicates, last equals N. 6) Classify each `STM-nn` once in section 1; copy any solution fragment to section 7 as `SOL-nn`.

**Issues.**

1. **Immutability is declared before the check that may require a rebuild.** *Where:* step 5, "once numbering is finished, never edit `results/ctx00/intake.md`. Do not renumber, insert or correct anything", against step 6, "If the recount finds a gap, duplicate or a missing readable last sentence, the numbering is wrong: **rebuild** `results/ctx00/intake.md` from the material". *What goes wrong:* the two steps are adjacent and in this order, so an agent that has internalised step 5 must violate it to satisfy step 6. The immutability rule is only true after step 6, and nothing says so. *Type:* execution error.

2. **The one operation everything depends on is the one left to judgement.** *Where:* "Flatten the material **without interpreting it**: one statement per line. Split only at sentence boundaries or at independent assertions." *What goes wrong:* a bulleted table row, a run-on sentence carrying two assertions, or a heading-plus-clause is not a sentence, so the split is interpretive — and the split fixes `N`, which fixes A1's equality check, which fixes the freeze. Two runs on the same input produce different `N` and neither is wrong. *Type:* concept error, in the narrow sense that "mechanical flattening" cannot be mechanical at the boundary the text needs it to be.

**Relationship.** ← loaded first by `SKILL_ctx00.md` (step 1). → `intake.md`, the file that `dp-verify-citations`, `dp-verify-consistency` and `dp-freeze-handoff` all re-read. → section 1 of `problem-definition.md` (consumed by `dp-problem-objectives`). → section 7 (`SOL-nn`), reused by `dp-problem-objectives` step 5. ⇢ `../../references/record-schema.md` and `../../SKILL.md`: both paths escape the bundle.

---

## 4. `dp-problem-objectives`

**Concept.** Writes the problem in one sentence and each objective with a success measure naming what is measured, its operational definition, unit, reference point and sense — and explicitly **no threshold**, which belongs to the next stage. Provenance is marked per element (`[D]` quoted, `[R]` derived, `[P]` proposed), with one deliberate exception: a measure field the material does not supply is never `[P]`; it becomes `unspecified (CAND-nn)` and travels out as a question.

**Trip.** 1) Write section 2, cited. 2) Extract objectives as `OBJ-nn`, each with the decision it enables. 3) Add one measure line per objective, five fields, no threshold. 4) Mark provenance; use `unspecified (CAND-nn)` where the material is silent. 5) Strip solution terms, reusing the `SOL-nn` that `dp-order-material` already copied. 6) Verify citations, then gap-search in section mode.

**Issues.**

1. **"Reference point" is required and "no threshold" is required, and their boundary is undefined.** *Where:* step 3's five fields include "reference point"; "Do not" says "Do not write a threshold, target or limit in any measure." *What goes wrong:* a reference point is usually a baseline or a comparison quantity ("relative to the receiver noise floor at the calibration gain"), and a baseline is exactly how a threshold enters without being called one. Nothing distinguishes "reference point = the zero of the scale" from "reference point = the value to beat", so the rule is unenforceable by the agent that must obey it. *Type:* execution error (the concept — measures without targets — is right).

**Relationship.** ← `dp-order-material` (section 1 and `intake.md`). → section 3 (`OBJ-nn`), which `dp-boundary-scope` traces `SCP-nn` to and `sr-coverage-contrast` checks backward coverage against. → `CAND-nn` candidates that `dp-gap-search` full mode promotes to `OQ-nn`. ⇢ `dp-order-material`'s section 7 (`SOL-nn`) — a genuine two-way link inside the stage.

---

## 5. `dp-stakeholders-environment`

**Concept.** Identifies who uses, operates, maintains, regulates, is affected by or pays for the system (`STK-nn`), and the physical, electromagnetic, network, temporal and access conditions it runs in (`ENV-nn`). Its one sharp rule is a boundary: "A hardware fact is an environment condition, never a design limit" — which keeps the datasheet out of the requirements stage. It also forbids asking about an absent stakeholder category unless the absence causes a named concrete problem.

**Trip.** 1) List and type stakeholders from the material, cited. 2) List and type environment conditions, cited. 3) Review absent categories against a *named consequence*, not against the type list. 4) Write section 4 with provenance. 5) Gap-search section mode.

**Issues.**

1. **`STK-nn` collides with the `STK-` prefix used for stakeholder *requirements* elsewhere in the same methodology family.** *Where:* here, "write each as the next `STK-nn` line … typed from **Stakeholder and environment types (section 4)**"; in `16.md`'s chain and the V-SIL fixture, `STK-OPS-001` / `STK-SPEC-001` are numbered requirement items governing overflow and coverage. *What goes wrong:* a reader who has seen `STK-*` as a requirement class reads `STK-01` in ctx00 as a requirement, and a coverage check keyed on `deriva_de` may match a stakeholder entity to a requirement id by prefix alone. Two different objects, one prefix, no disambiguator. *Type:* execution error (vocabulary drift; see §25).

**Relationship.** ← sections 1–3 of `problem-definition.md`. → section 4, consumed by `dp-boundary-scope` (who is outside the boundary) and by ctx01's `sr-gap-questions` (an objective without a stakeholder may be a gap). → the `STK` anchors that `sr-coverage-contrast` does *not* cover (it checks objectives, in-scope elements and obligations only) — a stakeholder named in ctx00 has no backward-coverage obligation in ctx01.

---

## 6. `dp-boundary-scope`

**Concept.** Draws the line between what the system does and what is left out, with external entities and flow direction (`EXT-nn`), in-scope items traced to objectives (`SCP-nn`, `side: in`) and exclusions with a reason (`side: out`). Its premise is stated as a rule: "A scope with no explicit exclusions has not been examined" — so the exclusion list may be empty only if an open question about exclusions was raised.

**Trip.** 1) Define boundary elements. 2) External entities with flow direction. 3) In-scope `SCP-nn`, each tracing to an `OBJ-nn`. 4) Out-of-scope `SCP-nn` with a cited reason, one numbering sequence across both sides. 5) Raise a question rather than forcing a doubtful element onto a side. 6) Verify consistency parts A and B, then gap-search.

**Issues.**

1. **The exclusion list can end up empty anyway — through the one path the skill allows.** *Where:* "If no exclusion can be grounded, write none and raise one candidate question"; `dp-close-feedback`'s structural checklist then accepts "The exclusion list is not empty … **or** section 8 holds the open question about exclusions"; and ctx00 overrides the minimum-viable rule so a forced closure "chooses no value". *What goes wrong:* an empty exclusion list plus one `closed (forced)` question satisfies every check, and the document freezes with the scope never bounded — the exact outcome the skill's own premise says is unexamined. Nothing requires the exclusion question to be *answered* rather than force-closed. *Type:* concept error (the "either/or" is in the check, not just the wording).

**Relationship.** ← sections 1–4. → section 5, which `sr-draft-items` reads as the scope that "demands" requirements, and `sr-coverage-contrast` reads as `K2` (each in-scope element covered). → `OBL` activation: `dp-normative-sources` sets `active: true` "only if it applies to the scope of section 5" — so this section decides which obligations survive.

---

## 7. `dp-normative-sources`

**Concept.** Catalogues the norms and technical sources governing the project (`SRC-nn`) with a saved snapshot and hash each, plus the concrete obligations they impose (`OBL-nn`). Nothing enters from memory: a source is verified, snapshotted to `sources/SRC-nn.md`, hashed, and given `origin` + `retrieved`. Obligations the material did not name may be *suggested* but stay `active: false` until a person confirms applicability.

**Trip.** 1) Identify sources named in the material. 2) Verify existence — in the material, else on the web. 3) Per verified source: save the passage verbatim, hash it, write the `SRC` line, then its `OBL` lines. 4) An unverifiable source becomes `status: unverified` plus a `normative` question; its obligations are inactive. 5) Search for obligations the scope implies but the client did not mention; mark `suggested`, inactive. 6) Record explicitly where no source applies. 7) Verify citations against the copies, then gap-search.

**Issues.**

1. **The skill instructs the agent to decide applicability in one place and forbids it in another.** *Where:* step 3, "`active: true` **only if it applies to the scope of section 5**, otherwise `active: false`", against the closing paragraph, "It never settles whether the norm applies to this project; **that is the person's decision**", and step 5's rule that an unnamed obligation becomes active "only when an answer `FB-n/OQ-nn` of the person confirms it". *What goes wrong:* for a source the material *does* name, the agent assigns `active` by its own reading of scope; for an unnamed one, it may not. Two applicability decisions, two authorities, one field. A wrongly-activated obligation then propagates into ctx01 as a restriction requirement (`sr-draft-items` step 2) and into coverage gate G01-5 as a `K3` anchor. *Type:* concept error at member level — the same judgement is both delegated and reserved.

2. **"Verified" means "snapshotted", and the snapshot is authored by the same agent that later cites it.** *Where:* "Copy the passage verbatim from the page or file you actually opened", then `dp-verify-citations` checks a quote "must be in that source's own file". *What goes wrong:* the verification is circular — a fabricated or paraphrased passage, copied into `SRC-nn.md`, is thereafter "literal" against the copy. The only control that could catch it (re-fetching the page) is never performed, and `status: verified` is written by the agent on its own copy. *Type:* execution error — the provenance chain (origin, date, hash) is sound; the word "verified" claims more than the procedure does.

**Relationship.** ← sections 1–5 (scope decides activation). → section 6, and `sources/SRC-nn.md`, which ctx01's admission checks by hash and `sr-draft-items` cites when writing restriction requirements. → `OBL-nn` with `active: true`, which become `K3` anchors in `sr-coverage-contrast` and restriction REQs in `sr-draft-items`. ⇢ the web: the only member of the set whose procedure performs network access.

---

## 8. `dp-gap-search`

**Concept.** The gap policy for ctx00: which absences become open questions, and which do not. Five criteria (four fields, evidence not suspicion, materiality, no self-answers, type), a stated "no quota", an explicit "no gaps is a valid result", and a split between *client gaps* (only the person can answer) and *source-resolvable gaps* (find it, verify it, write it in). It runs in section mode per sub-stage and in full mode at closure, then re-runs at most twice.

**Trip.** 1) Section mode: review the finished section, append candidates to `candidates.md` as `CAND-nn`. 2) Full mode at closure: re-read sections 1–7, add missing candidates, deduplicate, drop any failing the four fields, number survivors `OQ-nn` in section 8, replace every `unspecified (CAND-nn)` with `unspecified (OQ-nn)`. 3) Re-run after feedback rounds 1 and 2 only, never after 3, with three prohibitions (no re-asking, no re-asking equivalent, new question only if the feedback introduced it). 4) Increment the re-run counter in section 10.

**Issues.**

1. **A candidate can be written before the evidence that justifies it exists.** *Where:* section mode, "append each candidate question to `results/ctx00/candidates.md` as the next `CAND-nn` Candidate line"; full mode, "drop any candidate that fails the four fields". *What goes wrong:* the four fields include `Impact` ("what the next stage cannot produce"), which at section-2 time is a guess about a stage that has not run; the candidate is later judged against fields it was written to satisfy provisionally. The pass is repeatable; the judgement is not stable across runs. *Type:* execution error (the re-runnable design is sound; the field set is applied at the wrong moment).

2. **Full mode's scope stops at section 7 while the document has eleven.** *Where:* "first re-read sections 1 to 7 against the gap criteria". *What goes wrong:* section 9 (`ASM-nn` assumptions, with owner and closure criterion) is written immediately before full mode by `dp-close-feedback` step 1, and is never examined for gaps — although "an assumption with no owner was not an assumption" is the same materiality test this skill owns. *Type:* execution error.

**Relationship.** ← called by `SKILL_ctx00.md` in the verification column of steps 2–6. ← read by `dp-problem-objectives` (the `CAND-nn` handoff) and `dp-verify-consistency` part C (which sends `contradiction` questions here). → section 8 (`OQ-nn`), which `dp-close-feedback` closes and `dp-freeze-handoff` requires to be `closed (answered)` or `closed (forced)`.

---

## 9. `dp-verify-citations`

**Concept.** Confirms every citation quotes exactly what it points to, in the place it points to. Three citation forms are checked (statement quote, anchor, source quote) plus answers `[cite: FB-n/OQ-nn]`, by copying text into an evidence table rather than recalling it. One failure is `FAIL`; there is no partial green.

**Trip.** 1) Prefer an independent context; otherwise use the evidence table to force re-reading. 2) Enumerate every citation in scope across the four forms. 3) For a statement quote: copy the whole `STM-nn` text, mark the fragment, apply the matching rule. 4) For an anchor: check the identifier exists. 5) For a source quote: copy from `sources/SRC-nn.md`. 6) For an answer: check the id and the text in section 10. 7) Warn on `[D]` lines with no citation. 8) Report `GREEN`/`FAIL`.

**Issues.**

1. **The strongest provenance class has the weakest enforcement.** *Where:* step 7, "**Warning, does not block**: list any line marked `[D]` that carries no citation at all." *What goes wrong:* `[D]` means "quoted/declared" — the class from which every later requirement inherits its `declarado` status. A `[D]` line with no citation is reported and then ignored, and the verdict is still `GREEN`; the freeze's citation-coverage check counts `[cite:` occurrences and so cannot see it either. *Type:* execution error.

2. **A bare anchor passes on existence alone.** *Where:* step 4, "For an anchor (`[cite: STM-nn]` with no text): check the identifier exists." *What goes wrong:* the whole guarantee of this skill is that a claim is *inside* the statement it cites; an anchor makes no claim, so it is checked only for a live id. Any assertion can be attached to any existing statement by citing it bare, and the control that exists to stop misplaced quotes passes it. *Type:* concept error, narrow: "quote verification" cannot cover a form that quotes nothing, and the text treats the anchor as covered.

**Relationship.** ← invoked by `SKILL_ctx00.md` (steps 2, 5, 6), `dp-problem-objectives`, `dp-normative-sources`, `dp-close-feedback`. → the `GREEN` verdict in section 10 that `dp-freeze-handoff` re-checks by comparing its `checked` count to the `[cite:` count. ↔ `dp-verify-consistency`: the other blocking check; the two are the "two verification skills" of ctx00's Stop rule 5. ⊘ `sr-*`: ctx01 has no equivalent skill — it relies on gate G01-1's judgement cell for literal citation.

---

## 10. `dp-verify-consistency`

**Concept.** Three parts with three different authorities. Part A is a blocking objective audit: every statement classified exactly once, no double classification, nothing on both sides of the scope. Part B is a magnitude sweep that only warns. Part C hunts semantic contradictions, with a high bar — quote both statements, try a reading under which they coexist, and only if that fails is it a contradiction.

**Trip.** 1) A1: classified-or-discarded count equals `Total statements: N`, ranges expanded. 2) A2: no statement in two categories, none both classified and discarded. 3) A3: nothing cited on both sides in section 5. 4) B: group numbers by magnitude and unit; flag differing values as possible contradictions. 5) C: group by topic, quote both sides, attempt reconciliation, then write a `contradiction` open question. 6) Report `GREEN`/`FAIL` on part A only.

**Issues.**

1. **Part C writes questions after the numbering pass has closed.** *Where:* `dp-close-feedback` runs, in order, step 2 (`dp-gap-search` full mode, which numbers `OQ-nn` "in order from 01" and replaces every `CAND-` reference), then step 3 (`dp-verify-consistency` parts A, B, **and C**). *What goes wrong:* a contradiction found in step 3 must become an `OQ-nn` block in section 8, but `dp-gap-search` — the only skill that allocates `OQ` numbers and guarantees no gaps and no duplicates — has already run and will not run again (rounds 1–2 only, and this is closure). The new question either reuses a number, breaks the sequence, or appears with no `CAND` provenance. *Type:* execution error at the hand-off between two skills.

2. **Part B's sweep is unbounded and unmeasured.** *Where:* "List every number with its unit in the document and in `results/ctx00/intake.md`. Group by magnitude …". *What goes wrong:* for an input with hundreds of numbers this is an unbounded comparison presented as a single step, and no record of *how many* were compared is kept — unlike the citation check, whose `checked` count the freeze verifies. A part-B sweep that examined three numbers and one that examined three hundred are indistinguishable. *Type:* execution error.

**Relationship.** ← `SKILL_ctx00.md` step 1 (part A over section 1), step 4 (parts A and B over section 5), step 6 (A, B, C whole document). → part A's `GREEN` as a blocking verdict; part C's `contradiction` questions into section 8 (see issue 1). ↔ `dp-gap-search`: part C delegates the question *form* to it while bypassing its numbering.

---

## 11. `dp-close-feedback`

**Concept.** The stage's only human review, and its most procedural skill: consolidate eleven sections, walk the sufficiency checklist, run gap search in full mode, verify the whole document, pass a structural checklist, then lead up to three feedback rounds to zero open questions. It also owns the feedback log, the two counters, and the "not approved" exit that writes a `CONTEXT-ctx00.md` with no baseline.

**Trip.** 1) Write section 9 (`ASM-nn` with owner and closure criterion), consolidate in the final layout. 2) Walk `sufficiency-checklist-s00.md`, add candidates, run gap search full mode. 3) Verify citations and consistency A/B/C. 4) Run the structural checklist; fix before presenting. 5) Write section 11 pending; present; ask for `APROBAR`. 6) Per round: incorporate answers (content → `[D]` + `[cite: FB-n/OQ-nn]`; forced → no content), gap search only in rounds 1–2, re-verify, update the log, re-run the checklist.

**Issues.**

1. **The remedy for a failed round-3 review is a new input, whatever failed.** *Where:* "If after round 3 the document is not clean — **the person still requests modifications** or a new contradiction remains — the stage is declared not approved and is restarted with a corrected input." *What goes wrong:* a person who simply wants one more change at round 3 — no input defect at all — loses the stage, the run, and must produce a "corrected input" that does not exist. The skill has one exit for two different causes (bad input, unresolved disagreement), and only one of them is curable by re-supplying material. *Type:* concept error at member level: the round cap is sound, the recovery path is not.

2. **The structural checklist verifies "eleven sections are present" against a layout that is not in the bundle.** *Where:* "The eleven sections are present and in the order of the **Final document layout**", where that layout lives in `references/record-schema.md`. *What goes wrong:* unverifiable here — but note the consequence for the bundle: no reader of this archive can confirm what the eleven sections are, while `dp-freeze-handoff` and `dp-close-feedback` both gate on them. *Type:* unverifiable (missing file).

**Relationship.** ← called at ctx00 step 6; consumes sections 1–8 written by the five other skills. → the presentation the person approves, the feedback log (section 10), the counters that `dp-freeze-handoff` compares against `.feedback_summary`. ↔ `dp-gap-search` (full mode and its two re-runs), `dp-verify-citations`, `dp-verify-consistency` — all three re-run per round.

---

## 12. `dp-freeze-handoff`

**Concept.** The stage's closure: after the person's literal `APROBAR` with a name, write section 11, draft the baseline JSON item by item from the approved `.md`, prove with shell checks that the two carry the same information, hash both, verify the hashes, and leave `CONTEXT-ctx00.md` for ctx01. Its defining rule is anti-fabrication at the level of the record: "A check you did not run in this session is recorded as `not run`, never as passing."

**Trip.** 1) Gate: zero open questions, section 11 still `<pending>`, the message is `APROBAR` with a name, all verifications green. 2) Write section 11. 3) Draft JSON (hashes left blank). 4) Content checks: id sets identical, answer ids, statement ids, totals, no-threshold, counters, every question closed, citation coverage count, no dangling `CAND-`/`OQ-`. 5) Record each command and output under "Freeze checks". 6) Hash `.md` and `intake.md` into the JSON, then hash the JSON. 7) Verify; correct the JSON only. 8) Write `CONTEXT-ctx00.md`. 9) Return signer, path and hash; stop.

**Issues.**

1. **The "No threshold" check tests key names, not values.** *Where:* step 4, `jq -e '[.objectives[].measure|keys[]]|unique-["what","definition","unit","reference_point","sense"]|length==0'`. *What goes wrong:* the command proves only that no *extra key* exists. A threshold written inside `reference_point` — "must stay below 0.5 dB", "compared against the 3 µV/m limit" — passes exactly, and the check labelled "No threshold" certifies its absence. `dp-problem-objectives` forbids the content; this check does not detect it. *Type:* execution error, and the sharpest kind: the label of the check is stronger than its test.

2. **`checked` is given two incompatible meanings.** *Where:* here, "`… .checked` … **equals** `grep -o '\[cite[:] ' … | wc -l`" (a citation count); in `SKILL_ctx00.md` Stop rule 5, `VERIFICATION_RESULT` records "how many **items** were examined (`checked`)". *What goes wrong:* if the verification reports items and the freeze compares citations, the check fails on a correct run; if it reports citations, ctx00's own record is mislabelled. Either way one of the two contracts is violated by any implementation that satisfies the other. *Type:* execution error at the hand-off.

**Relationship.** ← ctx00 step 7; requires `dp-close-feedback`'s result. → the three hand-off files, of which `problem-baseline.json` + `.sha256` are ctx01's sole admitted input (`SKILL_ctx01.md` "Admit (01.1)"). → section 11 (the decision) and section 10 ("Freeze checks"), both written into the approved `.md` — which is then hashed, so writing them after step 6 would break the chain.

---

## 13. `SKILL_ctx01.md` — `specify-requirements`

**Concept.** The ctx01 orchestrator: a frozen problem baseline becomes a Versioned Requirements Baseline — `REQ`, `LIM`, `AC`, `DFR` — with marked provenance, backward coverage and controlled deferrals, ending at gate 1, which a person signs. Eight invariants govern it, of which the hardest is negative: "Requirements and acceptance criteria only. No algorithm, architecture or component contract … Say *what*, never *how*." It carries a six-output round table, an 8-questions-per-run cap, and a gate that computes but does not decide.

**Trip.** 1) Admit (01.1): read the handoff first, then the baseline; run the shell checks; initialise records only after upstream-only checks pass; load `sr-gap-questions`. 2) Draft (01.2–01.5) via `sr-draft-items`: transferred material, then limits, then requirements, then ACs and DFRs. 3) Contrast (01.6): `sr-coverage-contrast`, then `sr-gap-questions` again. 4) Gate (01.7): `sr-gate-check`, then `sr-dee-report`. 5) Present the DEE; a person decides; on `APROBAR`, freeze and write the three hand-off files.

**Issues.**

1. **A human-editable file is hash-pinned with no re-baseline path.** *Where:* "the guardrail catalog is the one the record was built against — `sha256sum pipeline-layout/guardrails.md` equals `jq -r '.guardrails_sha256' results/ctx01/record.json`", together with "only the person changes `pipeline-layout/guardrails.md`". *What goes wrong:* the person is entitled to update the catalog, and the moment they do, every existing ctx01 record fails admission — with no stated remedy short of restarting the stage. The check protects the record from the one actor the text says may change the file. *Type:* concept error at member level: pinning a mutable human artifact to an immutable record needs a re-baseline rule, and none exists.

2. **The stage's binding assumptions live in a document that is not in the archive.** *Where:* "Assumptions carried from PLAN §9 — V2-01 … V2-08", including a normative decision ("V2-04 **resolved**: the input contract is `results/ctx00/problem-baseline.json` … and seeded requirements come from `pipeline-layout/guardrails.md`, not from Ctx 00"). *What goes wrong:* the stage's input contract, its question cap and its DEE size limit are inherited from `PLAN §9`, which no reader of this bundle can consult; the skill states them as resolved while giving no way to check the resolution. *Type:* unverifiable.

**Relationship.** ← ctx00's three hand-off files (its only admitted input). ← `pipeline-layout/guardrails.md` (seeded requirements; not from ctx00 — a second input the hand-off does not mention). → the seven `sr-*` skills, in the order 01.1 → 01.2–01.5 → 01.6 → 01.7 → DEE → rounds → plan. → ctx02, which is absent from the archive, so its `requirements-baseline.json` is a terminal artifact here.

---

## 14. `sr-gap-questions`

**Concept.** The ctx01 gap policy, and the strictest in the set: three anti-bias tests, applied in order — negative evidence (search the input under at least two wordings and record the search), impact (the absence must block a specific item), and "not decidable by the agent" (if a reasonable reading answers it, discard as `derivable`). Only what needs a human value survives. At most 8 per run; the rest go to `not_asked`.

**Trip.** 1) Enumerate candidates by six named categories. 2) Apply the three tests in order; record a verdict per candidate. 3) Rank survivors by impact; raise ≤ 8 as `OQ`, record the rest in `not_asked`. 4) Give each `OQ` its four fields and `estado: abierta`. 5) On the 01.6 re-run, respect the round rules. 6) Emit `questions_raised`.

**Issues.**

1. **`not_asked` has no exit.** *Where:* "Raise at most 8 as `OQ` this run; record the rest in `not_asked` with their rank and evidence (**not discarded, just deferred**)"; and, from O3 onward, "do not raise any new question in O3–O6". *What goes wrong:* a deferred candidate can only be promoted in a later *raising* run, and the round table permits raising only in the runs that produce O1 and O2. Candidates deferred at O2 are therefore never raised, never discarded, and never reviewed — while the DEE's "open set" is computed from `OQ` objects only, so nothing surfaces them to the person. *Type:* concept error: a bounded queue with no drain.

2. **Test 1's evidence is produced and never audited.** *Where:* "search the whole input for the claim with at least two wordings **and record the search**". *What goes wrong:* no gate, no DEE section and no gate cell reads that record; G01-1..5 and NZC-1/2 never mention it. The anti-bias control is therefore self-certified by the skill that benefits from it. *Type:* execution error.

**Relationship.** ← `SKILL_ctx01.md` at 01.1 and 01.6. → `OQ` objects in `record.json`, which `sr-dee-report` lists as `Q-id` on the response form, `sr-feedback-cycle` closes, and `sr-improvement-plan` turns into rows. ↔ `dp-gap-search`: same role in the previous stage, different criteria set (five fields vs three tests) and different cap (none vs 8) — the two stages answer the same question with incompatible policies.

---

## 15. `sr-draft-items`

**Concept.** Writes the typed items of ctx01 in dependency order: disposition of all transferred material (each statement adopted by a `REQ` naming it in `deriva_de`, or discarded with a code), limits (never `propuesto`), requirements (EARS form, bounded where quantitative), acceptance criteria (five elements), and deferrals. Seeded requirements from `pipeline-layout/guardrails.md` are adopted first and are never deleted.

**Trip.** 1) 01.2: adopt guardrails as seeded `REQ`s (verbatim text, `GRD-nn` citation), then dispose of every transferred `STM` — adopt or discard. 2) 01.3: one restriction `REQ` per active obligation; one `LIM` per capability with a value in the corpus. 3) 01.4: product/system requirements; bound quantitative ones with value + unit + operator. 4) 01.5: an `AC` per mandatory `REQ`; unanchorable thresholds become `propuesto` or a `DFR`. 5) Execute improvement-plan rows only.

**Issues.**

1. **One field carries two different link relations.** *Where:* `deriva_de` names the upstream anchor for coverage ("a REQ names it in `deriva_de`" for a transferred statement) and, in `sr-coverage-contrast`, "a requirement whose `deriva_de` names it" for objectives and in-scope elements. *What goes wrong:* a requirement that adopts `STM-07` and serves `OBJ-01` must put both in one list, and the coverage table then counts `STM-07` as an anchor while the gate's `K1` reads the same field for `OBJ-01`. The two relations — *derived from a statement* and *covers an anchor* — cannot be distinguished by any downstream check. *Type:* concept error: the traceability model needs two edges, one field.

2. **Two text regimes in one items array.** *Where:* seeded guardrail `REQ`s take "`text` = catalog text **verbatim**", while transferred material must be "one well-formed requirement (an **EARS form**)". *What goes wrong:* the sweep that reads requirement text — `modality_marker` in G01-1, EARS shape as a drafting rule — is calibrated for one regime and silently skipped for the other, so a seeded requirement that is not a requirement by form still passes because its marker is intact. *Type:* execution error.

**Relationship.** ← 01.2–01.5 of `SKILL_ctx01.md`; reads `problem-baseline.json`, `intake.md`, `guardrails.md`. → `record.json.items`, the single object every other sr-* skill reads. ↔ `sr-improvement-plan` (which writes the rows this skill executes) and `sr-gate-check` (which grades its output). ← re-entered from `sr-coverage-contrast` step C when an omission is added.

---

## 16. `sr-coverage-contrast`

**Concept.** Two mechanisms in one skill: a mechanical backward-coverage table (every objective, in-scope element and active obligation disposed by a requirement link or an approved exclusion) and an independent blind review that sees only the ctx00 baseline and the sources, never the draft, to surface what the generator omitted. Its stated stance is that coverage is "zero-tolerance on empty cells, not a quality score".

**Trip.** 1) List anchors (`objectives`, `scope side: in`, `obligations active: true`) and `REQ.deriva_de`. 2) Dispose each anchor; an undisposed one is a G01-5 failure. 3) Run the blind review in a fresh context; collect `(anchor_id, category)` tuples. 4) Match tuples against the draft's `deriva_de` and category; every unmatched tuple must be added or rejected with a code. 5) Emit `coverage_contrasted` with the pass mode.

**Issues.**

1. **The blind reviewer is asked to return categories it was never given.** *Where:* the reviewer "sees **only** the Ctx 00 baseline, the `SRC` snapshots and the obligation categories", and returns `(anchor_id, category)` tuples; step C then matches them "against the `deriva_de` and **category** of the draft". *What goes wrong:* categories are a closed vocabulary defined in `references/item-schema.md`, which the reviewer does not see and the draft is written against. The reviewer invents its own category names, so every tuple mismatches on category and step C either rejects all of them (`not-a-gap`) or matching degrades to anchor-id only — which is what the draft already has. *Type:* concept error: an independent reader cannot be independent of the vocabulary it must speak.

2. **The blind pass cannot be blind when no subagent exists.** *Where:* "Prefer a subagent for this reading; if none is available, run it in line and record `independent_pass: inline`, which is weaker because the context is shared." *What goes wrong:* nothing blocks on `inline`, and G01-5 counts the coverage table, not the mode. So the omission-detection half of the gate can be satisfied by a pass that already read the draft. *Type:* execution error (honest, but not enforced).

**Relationship.** ← 01.6 of `SKILL_ctx01.md`; reads `problem-baseline.json` + `record.json`. → the coverage table and omission candidates in `record.json`, consumed by `sr-gate-check`'s G01-5 cell. ↔ `sr-gap-questions` (the other 01.6 skill: coverage finds omissions, gap-questions decides which become questions). ← triggers re-entry into `sr-draft-items`.

---

## 17. `sr-gate-check`

**Concept.** The seven gates of ctx01 as an evidence table: five `G01-*` gates and two `NZC-*` gates, each with mechanical shell evidence where possible and a cited judgement where not. Its contract is the sharpest in the set: "The gate **computes and exposes; it does not decide.** A clean gate means no detectable defect was found, nothing more."

**Trip.** 1) Read `problem-baseline.json` and `record.json`. 2) Run the mechanical commands (missing units/operators, `propuesto` LIMs, AC method outside the closed set, malformed DFRs, literal-citation spot checks, undocumented transfers). 3) Reuse coverage and admission commands for G01-5 and G01-1. 4) Add the judgement cells with cited evidence. 5) Fill the DEE gate rows; compute `AJUSTAR`/`SEGUIR`; expose open DFRs separately. 6) Emit `gate_evaluated`.

**Issues.**

1. **G01-1 passes vacuously when the guardrail catalog is empty.** *Where:* G01-1 requires "every catalog guardrail present with `sembrado` and its `modality_marker` intact", while `SKILL_ctx01.md` admits: "An empty guardrail catalog (count `0`) makes the seeded-requirement check **vacuous**: record `guardrail_rows: 0` … and state it in the DEE". *What goes wrong:* a project with no guardrails passes the gate that exists to prove guardrails were seeded, and the only trace is a counter in a DEE the person may not read. The gate's name asserts a check that did not run. *Type:* execution error (the same "vacuous pass" shape as `18.md`'s N/A).

2. **`SEGUIR` and `AJUSTAR` are gate outputs and human decisions at once.** *Where:* "Compute the verdict: `AJUSTAR` if any gate FAILs; otherwise `SEGUIR`"; against `AGENTS.md` §1.1, where the human tokens are `APROBAR`, `AJUSTAR`, `DETENER` and `SEGUIR` is explicitly not an approval. *What goes wrong:* the DEE shows a computed `AJUSTAR` when a gate failed, which is also the exact token the person types to request changes; and it shows `SEGUIR` when clean, which the governing document says must never be read as a decision. Reading a DEE, neither the agent nor the person can tell a computed verdict from a recorded one. *Type:* concept error at the set level (token vocabulary split across two documents).

**Relationship.** ← 01.7; reads everything written by the other six sr-* skills. → the gate rows in `dee.md` §5, which `sr-dee-report` writes and `sr-feedback-cycle` reads. ↔ `sr-coverage-contrast` (reuses its commands for G01-5) and `SKILL_ctx01.md`'s admission (for G01-1). → `record.json`/`state.json` untouched: it grades, it does not write items.

---

## 18. `sr-dee-report`

**Concept.** The one narrative the person reads per output: the Stage Delivery Document, six sections in a fixed order (summary, content, what the agent decided, what remains open, gate result, pending decision), plus an empty response form. Its discipline is that section 3 lists decisions with ids and marks and "**no prose justification**" — the reviewer judges results, not the agent's reasoning.

**Trip.** 1) Fill the six DEE sections from `record.json`, `state.json` and the gate result. 2) Compute and show the candidate baseline hash over items and exclusions. 3) Write the empty response form listing each open `OQ` as a `Q-id`. 4) Emit `dee_emitted`.

**Issues.**

1. **The hash the person reviews is not the hash that gets frozen.** *Where:* "Compute the candidate baseline hash **over the items and exclusions** and show it in the DEE; the baseline is frozen only on approval", against `SKILL_ctx01.md`'s close: "Write `requirements-baseline.json` with `status: frozen`, the decision and the signer … store its hash". *What goes wrong:* the frozen file contains metadata, the decision, the signer, the candidate's own hash field and the gates — so its SHA-256 can never equal the candidate hash printed on the DEE. Nothing recomputes the candidate hash at freeze, and nothing checks the reviewed items are the frozen ones. In a method whose integrity rests on "the person approved this exact content", the reviewed digest is decorative. *Type:* concept error at member level: the review anchor is defined over a subset that the signed artifact does not share.

2. **"The four human questions" are referenced but never stated.** *Where:* "**6 Pending decision** — the four human questions and the computed verdict", and `sr-gate-check`'s "present the verdict and the four human questions". *What goes wrong:* the four questions live in `references/templates.md`, absent here; the DEE's most load-bearing section is specified by count only. *Type:* unverifiable.

**Relationship.** ← after `sr-gate-check` in 01.7; reads `record.json`, `state.json`, the gate result. → `rounds/O<n>/dee.md` and `response-form.md`, which `sr-feedback-cycle` reads and `sr-improvement-plan` cites by line. ↔ `sr-gate-check` (its §5 is the gate's output) and `SKILL_ctx01.md` (its §6 triggers the human stop).

---

## 19. `sr-feedback-cycle`

**Concept.** Owns the round table and the counters: classify the person's answers (`Q-id`) and themes (`T-id`), close questions, force-close everything open at O3, cap the stage at six outputs, and hand every answer to the improvement plan before anything is edited. Its rule that shapes everything downstream: "Nothing is read as prose to act on."

**Trip.** 1) Read the response form; classify each entry as an answer or a theme; emit `feedback_received`. 2) Close questions (content → answered; forced → closed, never re-asked). 3) At O3, convert every still-open `OQ` into a forced assumption with owner and closure criterion. 4) Hand all answers and themes to `sr-improvement-plan`. 5) Update `state.json`; increment the round only when preparing the next output after `AJUSTAR`.

**Issues.**

1. **"Nothing is read as prose" is contradicted by the classification step.** *Where:* "Classify each entry: an answer to a `Q-id` (content or forced closure) or an improvement `T-id`. **Nothing is read as prose to act on**". *What goes wrong:* turning a paragraph a person typed into `T-id`s *is* reading prose to act on it — and the resulting themes drive `sr-improvement-plan` rows that change requirements. The rule exists to stop the agent inventing intent; as written it is unachievable, and the actual safeguard (a theme must have a row and a cited reason) lives one skill away. *Type:* execution error.

2. **The O3 forced-closure rule and the round counter can disagree.** *Where:* "When the output being prepared is O3, every still-open `OQ` is closed as a forced assumption", and "Increment `round` only when preparing the next output after `AJUSTAR`". *What goes wrong:* if the person answers `DETENER` at O2's feedback, the counter does not advance and O3 is never prepared, so nothing forces closure — correct. But if the person answers at O2 with `AJUSTAR` and no content for several `OQ`s, those remain open into O3 and are force-closed *without* an owner being supplied: the owner is the agent's assignment, in the same step that claims the person decided. *Type:* execution error (the mechanism is sound; the owner-provenance is not).

**Relationship.** ← between outputs; reads `rounds/O<n>/response-form.md` and `state.json`. → classified answers/themes to `sr-improvement-plan`; closed `OQ` objects in `record.json`; the decision to `SKILL_ctx01.md`'s freeze. ↔ `sr-dee-report` (it writes the form this reads) and `sr-improvement-plan` (its only executor).

---

## 20. `sr-improvement-plan`

**Concept.** Turns a round's feedback into an explicit plan *before* anything is edited: one row per answer and per theme, with destination, change, provenance, re-entry sub-stage, impact set, class and disposition. It escalates what crosses the frozen ctx00 boundary and marks `relaxation` when a threshold is loosened. Only `sr-draft-items` executes the rows.

**Trip.** 1) One row per `Q-id` and `T-id`, none dropped. 2) Fill destination, change, provenance, re-entry sub-stage, impact set, disposition. 3) Compute the impact set by following `deriva_de` downward. 4) Classify `R0` (escalate, do not apply) or `R1`/`R2` (stays in ctx01). 5) Mark `relaxation`. 6) Cite the person's own text as the reason. 7) Re-run the whole gate.

**Issues.**

1. **`R0`/`R1`/`R2` mean three different things inside one methodology.** *Where:* `AGENTS.md` §1.3, "a needed change is an escalation (`R0` scope, `R1` requirements, `R2` design)"; here, "Otherwise it is `R1` or `R2` and **stays within Ctx 01**"; and `AGENTS.md` again, "(Inside ctx02/ctx03, 'R1…R4' also numbers the presentation rounds of a validation; context tells which one is meant.)" *What goes wrong:* `R2` is "design" in the escalation vocabulary and simultaneously a change class that may be applied *inside the requirements stage*, where no design exists. A row marked `R2` is either a design escalation (must go to ctx02) or a requirement-stage change (must not) depending on which document the reader learned the code from. The text's own advice — "context tells which one is meant" — is exactly what a code is supposed to make unnecessary. *Type:* concept error (one namespace, three meanings).

**Relationship.** ← called by `sr-feedback-cycle` after every round; reads `record.json` and `problem-baseline.json` to detect boundary crossings. → `rounds/O<n>/improvement-plan.md`, the only input `sr-draft-items` may execute in a round. ↔ `sr-gate-check` (the whole gate is re-run after the plan) and `sr-feedback-cycle` (which owns the round table this plan serves).

---

## 21. `16.md` — V-SIL v3 project instructions (and `17.md`, identical)

**Concept.** The canonical instruction file for a *different* methodology in the same archive: V-SIL v3, "a V-model at the SIL tier", chain `S0 → G0 → S1 → G1 → S2 → G2` with `RFD` outside it. It defines the tool (`codeanvil`), the report format (one file per gate, iterations appended, `HITL: PASS`/`FEEDBACK`), the cycle concept, the skill table with prerequisites, the Ground Truth files (`build_package.md` → `StRS.md` + `SyRS.md` per IEEE 29148 §9.4/§9.5), and the MCP/hardware flow. Its stated stance is deliberately non-orchestrating: "This is a **chain, not orchestration**: nothing in this file sequences stages or gates, and you must not sequence them from it either."

**Trip.** 1) On every project open, `codeanvil status` first — before any skill or question. 2) Ask for / resume a cycle; normalise the name; record `cycle:` in `.codeanvil/project.yaml`. 3) Load the skill for the requested stage; it checks its own prerequisite report (`HITL: PASS` on the predecessor). 4) Write one report per gate, iterations appended, each starting `Based on: <predecessor id> iteration <N>`. 5) A gate completes only on `HITL: PASS`; rework is routed by verdict line (`design defect` → S1, `module defect` → S2). 6) RFD suspends the cycle; an accepted deviation closes it and restarts at S0 in a new cycle.

**Issues.**

1. **The file denies the orchestration it performs.** *Where:* the opening, "It does not orchestrate stages or gates", and the later "This is a **chain, not orchestration**: nothing in this file sequences stages or gates"; against the Rules block, "You **MUST** run stages and gates in sequential order (S0, G0, S1, G1, S2, G2). A step **SHALL NOT** execute until its predecessor passes", and the skill table's `Prerequisite` column. *What goes wrong:* an agent told "nothing here sequences stages" and then given a mandatory order has to choose which sentence is binding; the practical effect is that a reader looking for the order finds it, and a reader looking for the authority to refuse finds the disclaimer. Both readings are supported by the same page. *Type:* concept error: the document wants to be both a chain description and a non-orchestrator, and those are different objects.

2. **The agent issues the token that admits the next gate.** *Where:* "`HITL: PASS` means the step is done … On a stage (S0, S1, S2), PASS means the output was delivered; the human verdict belongs to the next gate", together with the prerequisite rule, "`G0` … `S0.md` latest iteration `HITL: PASS`". *What goes wrong:* the stage-level `HITL: PASS` is written by the agent (nothing says a person signs a stage), and it is the sole entry condition for the gate. The one sentence that reserves judgement to the human — "Only the human sets the gate verdict" — applies to gates, not to the stage markers that open them. An agent can therefore satisfy every prerequisite in the chain by marking its own stage reports PASS. *Type:* concept error: the human-authority claim is placed on the wrong token.

3. **`VL-0`, `VL-1`, `VL-2` are used three times and never defined.** *Where:* "VL-0/VL-1 with Mock HAL inputs remain VERIFIED (PIL)", "`vsil_hil_mcp` for VL-2", "only if the design requires VL-2". *What goes wrong:* the levels decide whether hardware is involved, whether credentials are enrolled at G2, and what the verifier runs; none is expandable from this file, and the definitions live in the absent `G2` skill. A reader cannot tell which verification level a design needs. *Type:* unverifiable.

**Relationship.** ↔ **`AGENTS.md`**: both are "read this first" documents, both claim the filename `AGENTS.md` (this one's layout diagram says "AGENTS.md <- you are here (canonical instructions)", and it is the only file in the archive renamed to a number). ⇢ **`05.md` of the earlier dossier**: this file supplies the definition — "G0 is a **pair gate**: both files must pass, plus the **G0-X** cross-document rules" — of the `G0-X` token that the earlier fixture used and never defined. ⇒ **`AGENTS.md`'s absent ctx03**: `build_package.md` is V-SIL's *input* and the build-package pipeline's *output*, which makes the two methodologies composable end to end (§25). ⇢ `15.md`/`17.md`: one superseded, one identical.

---

## 22. `15.md` — V-SIL v3 project instructions (earlier version)

**Concept.** The same document as `16.md`, 37 lines shorter and without the four blocks that make `16.md` current: the legacy-terminology rule (`service`/`SVC-nnn` ≡ `subsystem`/`SUB-nnn`), the `S1`/`S2` operating rows, the execution-targets and hardware/MCP flow, and `VL-0`. It carries the same chain, cycle rules, report format and `G0-X` sentence.

**Trip.** Identical to `16.md`, minus the hardware and legacy-terminology steps — i.e. a reader following `15.md` reaches `S2` with no statement of when hardware is touched, and no permission to read `SVC-*` as `SUB-*`.

**Issues.**

1. **No version, no date, no supersession marker — so the stale copy is indistinguishable from the current one.** *Where:* all three files open with the identical eight lines, `# Project Instructions` … "All instructions below are binding." *What goes wrong:* a reader who opens `15.md` (or a tool that sorts by name and takes the first) gets a binding instruction set that lacks the legacy-terminology rule, and will therefore rewrite archived `SVC-nnn` snapshots to the new term — precisely what `16.md` forbids ("do not rewrite old snapshots to the new term"). The defect is not in either text; it is the absence of a version line in both. *Type:* execution error.

**Relationship.** ⇢ `16.md`/`17.md`: same document, earlier state; 16 is a strict superset (verified line-set difference), 17 is a byte-identical copy of 16. ⊘ every other file: neither version mentions `define-problem`, `ctx0*`, or any `dp-*`/`sr-*` skill.

---

## 23. `12.md` — Audit profile JSON format

**Concept.** The configuration schema for an audit application: `mode` (Focused/Detailed), a seven-field `context`, six switchable `stages`, a `scale` (3/4/5/10), weighted `dimensions` with three anchors each, `audit` checks and documents, three `rules`, and `output` limits. It also fixes the **result contract**: with scoring, only the final percentage, a compact matrix and findings with evidence and a correction; missing evidence yields N/A excluded from the denominator; "Coverage limitations belong on the final score line, not in an extra section." Its purpose is to make an audit reproducible from a file rather than from a prompt.

**Trip.** 1) Copy `templates/default.json`. 2) Fill context, stages, scale, dimensions, audit documents. 3) Validate syntax with `python -m json.tool`. 4) Load in the app for field validation and preview. 5) Export; legacy values are retained on export.

**Issues.**

1. **Two fields are configurable and inert.** *Where:* `rules.evidence` — "Legacy value retained on export; **current results always require evidence**"; `rules.disagree` — "Legacy value retained on export: `report both values…` / `use the lower score…` / `use the average…`". *What goes wrong:* both appear in the field table with allowed values, so a profile author will set them; neither has any effect, and the table says so only in the phrase "retained on export", which describes round-tripping, not behaviour. A user who sets `disagree: use the lower score` gets a schema-valid profile that silently does the opposite. *Type:* execution error.

2. **The validation procedure cannot validate what the document specifies.** *Where:* "Unknown fields, wrong types and values outside the allowed lists are rejected with a message naming the field", against "Validate the resulting file with `python -m json.tool profiles/<name>.json`, then load it in the app for field validation". *What goes wrong:* `json.tool` checks syntax only; the field validation lives in an app that is not here. A profile with `scale: 7` or a misspelled `dimensions[].wieght` passes the documented procedure and fails only at load time — which is the moment the audit is supposed to start. *Type:* unverifiable (the app is the missing authority), with an execution defect in the stated procedure.

3. **`max_findings` and "all critical findings still appear" can conflict.** *Where:* "`output.max_findings` … Target findings; default `5`; **all critical findings still appear**". *What goes wrong:* with eight critical findings, the target and the guarantee cannot both hold, and no precedence is given; the result contract says findings are "array of objects" with severity, so the agent must choose between truncating a critical finding and exceeding the stated target. *Type:* execution error.

**Relationship.** ↔ **`15.md`/`16.md`**: "The original V-SIL v3 paper input is preserved under `archive/profiles/`" — this schema is the config of the tool that audited the paper those files implement. ⇢ **`18.md`**: the archive's other audit instrument, with the opposite polarity (`12`: `scale` is the *top* score; `18`: `base_score := 0` is perfect and penalties add). Two audit formats, two conventions, no note that they differ. ⊘ `AGENTS.md` and all 17 skills: never referenced.

---

## 24. `18.md` — Scaffold SOTA audit prompt

**Concept.** A role-and-criteria prompt for auditing a `scaffold/` tree (a repository-context scaffold) section by section against SOTA research lines: eight criteria `C1`–`C8` with penalty points, a 0–10 scale where 0 is perfect, threshold 7, an eight-field HITL gate after every audited section, a fixed per-section output template with an `<audit_metadata>` JSON block, and a final summary. Its distinguishing feature is the HITL contract: "Never fabricate a user response to [HITL_gate] under any circumstance."

**Trip.** 1) Read `scaffold/_meta/manifest.json`; divide into sections per `[section_definition]`. 2) Audit section 1 with `C1`+`C2` *plus* `C3`–`C8`. 3) Audit each later section with `C3`–`C8` only. 4) Score: start at 0, add penalties, cap at 10; `< 7` PASS, `≥ 7` FAIL. 5) Emit gaps and suggestions only when the section FAILs. 6) Emit the HITL gate and stop. 7) On a stop token, emit the final summary.

**Issues.**

1. **The document begins mid-structure and skips two numbers.** *Where:* it opens at "`### 0.1 Target & framework`" with no title and no `0.0`/`0.2`; and the body runs "`### 3. SCORING RULE`" → "`## 5. ROLE`" with no §4. *What goes wrong:* a reader cannot tell whether the missing blocks were an identity header and an output protocol or were never written, and a missing §4 in a prompt that governs output format is exactly where the missing rule would live. The file has no title, no version and no author, so nothing records what was lost. *Type:* execution error (document integrity), unverifiable as to content.

2. **Two of the three heaviest criteria can fail while the section passes.** *Where:* `[base_score] := 0` ("perfect"), penalties `c6 := 3`, `c7 := 3`, `[threshold] := 7`, "A score < [threshold] is PASS; a score >= [threshold] is FAIL". *What goes wrong:* failing `C6` (freshness/grounding) and `C7` (empirical-evidence treatment) scores 6 — PASS. A section that presents itself as current with no drift detection *and* presents unproven design choices as established practice is certified clean, and the gaps/suggestions block ("Only if Section Score >= [threshold]") is suppressed because the score did not reach it. *Type:* concept error: an additive penalty scale with a threshold above the sum of the two worst criteria cannot express "these two are disqualifying".

3. **`N/A` is a free pass.** *Where:* the output template allows `⚪` for `C4`, `C5`, `C8`; §3 says "When a criterion cannot be verified … explicitly state 'could not be verified' instead of assuming pass or fail" — with no scoring consequence. *What goes wrong:* an unverifiable criterion costs 0, and where the evidence is hardest to get (`C6` freshness against HEAD, `C8` identifier correctness) the auditor is rewarded for declaring it unverifiable rather than checking. *Type:* execution error.

4. **A single letter is a control token for "audit everything".** *Where:* `[hitl_all_token] := ["all", "a"]`. *What goes wrong:* in a gate whose invalid-response rule is "re-display and wait", `a` is both a plausible typo and the widest possible instruction; one stray keystroke audits every remaining section back-to-back, each with its own gate. *Type:* execution error.

**Relationship.** ⊘ every other file: different domain (`agentic repository context engineering`), different vocabulary (scaffold sections, SOTA research lines), no shared artifact, and it is the only file with no title. ↔ `12.md` only as the archive's second audit instrument, with inverted score polarity. ⇢ `16.md`: both are prompts addressed to an agent working in a repository, but 16 governs a methodology and 18 governs an audit of repository context — and 16's own "progressive disclosure"/`AGENTS.md` standard is what `18.md`'s `C4` grades. That is the archive's only conceptual bridge between enclaves B and D.

---

## 25. How the 25 relate

### 25.1 Four enclaves

| Enclave | Files | What it is | Internal state |
|---|---|---|---|
| **A — build-package** | 20 (`AGENTS.md`, 2 orchestrators, 17 leaves) | A four-stage pipeline from raw document to Build Package, hash-chained, human-gated | ctx00 and ctx01 complete; ctx02/ctx03 absent; all `references/` absent |
| **B — V-SIL v3** | 3 (`16`, `17`, `15`) | Project instructions for a V-model chain `S0→G0→S1→G1→S2→G2` with `codeanvil`, RFD, MCP | One document (16), one duplicate (17), one superseded (15); every skill it names is absent |
| **C — audit profile** | 1 (`12`) | JSON config schema for an audit application | Self-contained format; the app and `templates/default.json` absent |
| **D — scaffold audit** | 1 (`18`) | A section-by-section SOTA audit prompt for a `scaffold/` tree | Self-contained prompt; the scaffold absent; starts mid-document |

### 25.2 The one real bridge: A produces what B consumes

`AGENTS.md` ends ctx03 with `results/ctx03/final-spec.md` — "the implementation document for the developer". `16.md` begins at S0, whose skill is `S0_normalise_build_package` and whose input is `.codeanvil/GT/build_package.md`, "The author's Build Package. S0 reads it". The artifact names are the same object. So the two methodologies compose: **A builds the Build Package, B normalises it into StRS/SyRS and carries it to hardware verification.** Nothing in any of the 25 files says this; the composition exists only in the artifact name, and it is the single most consequential relationship in the archive — because it means A's missing ctx02/ctx03 is also B's missing upstream, and B's absent S0–G2 skills are also A's missing downstream.

### 25.3 Collisions (same token, two meanings)

| Token | Meaning 1 | Meaning 2 | Where it bites |
|---|---|---|---|
| `AGENTS.md` | A's entry point (present, 17.5 KB) | B's entry point ("AGENTS.md <- you are here", renamed to `16.md`) | which file an agent opens first |
| `STK-` | stakeholder entity, `dp-stakeholders-environment` | stakeholder requirement (`STK-OPS-001`, `STK-SPEC-001`) in B and its fixture | coverage matching, prefix scans |
| `R0`/`R1`/`R2` | change-escalation targets (scope/requirements/design) in A's `AGENTS.md` | change classes that "stay within Ctx 01" in `sr-improvement-plan`; validation rounds `R1…R4` in ctx02/ctx03 | whether a change may be applied or must escalate |
| `SEGUIR` | gate-computed "no defect found" (`sr-gate-check`) | a reply that must never be read as approval (`AGENTS.md` §1.1) | reading a DEE |
| `AJUSTAR` | gate-computed "a gate failed" | the person's decision to request changes | same |
| `Q-id` / `OQ-nn` | ctx01 response form and `CERRAR_FORZADO` | ctx00 record and `CERRAR_FORZADO` | the forced-closure directive cannot be matched to an id |
| `HITL` | `HITL: PASS`/`FEEDBACK` gate reports (B) | V1/V2 human approvals (A's ctx02/ctx03) | gate vocabulary across the composition edge |
| score polarity | `12`: scale is the top score | `18`: 0 is perfect, penalties add | any reader who learned one audit format |

### 25.4 What is absent, and what that costs

- **A's missing half.** ctx02 (`resolve-architecture-v2`, `ra-*`) and ctx03 (`compile-build-package-v2`, `cb-*`) — named in `AGENTS.md` §2, §3, §5, §6 and required by its own final-product sentence. Also absent: `pipeline-layout/SKILL.md` (declared "read it once before running any stage"), `guardrails.md` (seeded requirements), `references/*` (9 files across two stages, cited by all 17 leaves), `.agents/mapurito/contracts/{input-selection,stage-routing,handoff}.md`, and both Mapurito adapters.
- **B's entire machinery.** Fourteen skill folders from `S0_normalise_build_package` to `RFD_request_for_deviation`, plus the `marconi-*` family, `vsil-hil-usage`, the `vsil-verifier` subagent, `.codeanvil/` and the `codeanvil` CLI.
- **C's app** and **D's scaffold.** Neither can be exercised.
- **Consequence for the group.** Enclave A is a *specification of a pipeline whose middle is missing*: the archive contains the two ends of thought (define the problem, specify the requirements) with no architecture, no build package, and no reference schemas — every leaf skill's first instruction points at a file that is not here. The set is legible, unusually well-argued, and not runnable.

---

## 26. What could not be verified

1. **`references/*` in enclave A** — `record-schema.md`, `baseline-schema.md`, `source-registry-schema.md`, `elicitation-guide.md`, `sufficiency-checklist-s00.md` (ctx00); `records.md`, `item-schema.md`, `templates.md` (ctx01). Every closed code, the eleven-section layout, the open-question block, the gate wording and the DEE layout live there. Findings that depend on them are marked unverifiable above.
2. **`pipeline-layout/`** — result paths, hash rules, `guardrails.md`. The `GRD-nn` catalog is the source of every seeded requirement.
3. **`.agents/mapurito/`** — the harness contracts that AGENTS.md makes normative (input selection, stage routing, handoff, layout).
4. **ctx02/ctx03 and all `ra-*`/`cb-*` skills** — so the set's second half, its `V1`/`V2` approvals and its final artifact are unread.
5. **Enclave B's skills and tooling** — `codeanvil`, the 14 stage skills, the `marconi` and `vsil_hil_mcp` servers. The V-SIL chain's behaviour is described here only as `16.md` describes it.
6. **`12.md`'s application** and `templates/default.json` — the only authority that can validate a profile.
7. **`18.md`'s scaffold** and its missing §4 / §0.2 — whether they were deleted or never written.
8. **The duplicate check** was byte-level (SHA-256) for `16`/`17`; `15` was compared as a line set against `16`, and is a strict subset for the eight probes run (`Legacy terminology`, `vsil_hil_mcp`, `Execution targets`, `Hardware and MCP flow`, `S1_design_system`, `VL-0` absent in 15; `G0-X` and `Available Skills` present in both).
