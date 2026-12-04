# gDissect_ — `group2_methodology_agents` (25 files)

Run per `pSkills\gDissect_.md`. Parts 0–6 are the skill's output. **Part 7 is outside its ceiling** — the skill ends at the verdict and forbids prescriptions; the three questions require them, so they are answered separately and labelled.

Member dissections are supplied from this session's `Navaja_` run (`Navaja_group2_DocumentSet.md`), current against the sources. `skill-dissect` is available as text at `pSkills\Navaja_.md`.

---

## 0. Members

| # | Member | Kind | Dissection | Interface block | Missing |
|---|---|---|---|---|---|
| 1 | `AGENTS.md` | Agent definition (entry) | Supplied | §1 of the Navaja_ report | ctx02/ctx03, `pipeline-layout/`, `.agents/mapurito/` |
| 2 | `SKILL_ctx00.md` (`define-problem`) | Skill (orchestrator) | Supplied | idem | 5 `references/*.md` |
| 3–12 | `dp-order-material`, `dp-problem-objectives`, `dp-stakeholders-environment`, `dp-boundary-scope`, `dp-normative-sources`, `dp-gap-search`, `dp-verify-citations`, `dp-verify-consistency`, `dp-close-feedback`, `dp-freeze-handoff` | Skills (leaves) | Supplied, one each | idem | `record-schema.md`, `baseline-schema.md`, `source-registry-schema.md`, `sufficiency-checklist-s00.md` |
| 13 | `SKILL_ctx01.md` (`specify-requirements`) | Skill (orchestrator) | Supplied | idem | `records.md`, `item-schema.md`, `templates.md`, `guardrails.md` |
| 14–20 | `sr-gap-questions`, `sr-draft-items`, `sr-coverage-contrast`, `sr-gate-check`, `sr-dee-report`, `sr-feedback-cycle`, `sr-improvement-plan` | Skills (leaves) | Supplied, one each | idem | `item-schema.md`, `templates.md`, `guardrails.md` |
| 21 | `16.md` | Project instructions (V-SIL v3) | Supplied | §21 | 14 stage skills, `codeanvil`, `.codeanvil/` |
| 22 | `17.md` | **Duplicate** of 16 | byte-identical (SHA-256 `64540DEB2354`) | — | — |
| 23 | `15.md` | Project instructions (superseded) | Supplied | §22 | as 16, minus 4 sections |
| 24 | `12.md` | Format specification | Supplied | §23 | `templates/default.json`, the app |
| 25 | `18.md` | Prompt (scaffold audit) | Supplied | §24 | `scaffold/` |

**Group boundary.** I treat all 25 as the group because the request names the archive. But the archive contains **one group and three enclaves**: `AGENTS.md` + both orchestrators + 17 leaves = a group in gDissect_'s sense (20 members that load each other and hand off files); `15/16/17` = a separate project's instruction set; `12` and `18` = two standalone audit formats with no edge to anything. This distinction is issue 1 and it drives the verdict.

**Group-level statement of purpose.** Four exist, one per enclave, and none covers the archive:

- **A:** "This repository holds a four-stage, agent-run methodology that turns a raw project document into a **Build Package**: a complete, traceable, human-approved specification a developer can implement without re-deciding anything." (`AGENTS.md`)
- **B:** "This project follows the **V-SIL v3 methodology** (V-model at the SIL tier), whose chain is S0 → G0 → S1 → G1 → S2 → G2, with RFD outside it." (`16.md`)
- **C:** "Start from [templates/default.json]. Missing fields use its defaults" — a format for "the idea or project" being audited. (`12.md`)
- **D:** "Act as a **Research Engineer in AI-assisted software engineering + Repository Tooling Architect + Literature Review Auditor**" auditing a `scaffold` against SOTA. (`18.md`)

**Contradiction check.** No member's quoted interface contradicts its dissection. One class of contradiction is real but belongs to the *packaging*, not to any member's text: the archive's renames (`define-problem/SKILL.md` → `SKILL_ctx00.md`, `skills/` → `skills_ctx00.md/`) invalidate paths the members themselves state (see issue 6).

---

## 1. Group concept

**The job, and for whom.** Three different jobs and one empty one. A turns a raw document into a build-ready specification, for a developer who will implement it and a person who will sign it. B turns a Build Package into requirements, a design, code and verified hardware evidence, for an engineer running a V-model. C configures an audit of an idea. D audits a repository-context scaffold against research literature. Nothing states what the four do together, because nothing was designed for them to.

**The core idea of A — the one genuine group here.** A four-stage pipeline, one orchestrator skill per stage, leaf skills loaded one at a time by that orchestrator, and *no shared memory*: "Hand-off between stages is only through files: each stage ends with a `CONTEXT-ctxNN.md` (status, paths, hashes, reading order). The next stage reads that note first. No stage relies on conversation memory of a previous one." The decomposition buys three separations that a single document cannot have: **the decision is separated from its justification** (every claim carries `declarado`/`derivado`/`propuesto` and a citation), **the artifact is separated from its approval** (hash-frozen baselines, `APROBAR` recorded with a signer), and **the stage is separated from the stage** (immutable upstream, escalations `R0`/`R1`/`R2` instead of edits). That is a real architecture, not a folder of prompts — and it is the first artifact in this whole corpus that *enforces* rather than describes.

**Division of labour.**

| Member | Role in the whole |
|---|---|
| `AGENTS.md` | Authority, routing, mode (stage-by-stage vs full run), progress detection |
| `SKILL_ctx00` | Seven-step problem definition; owns the flow, the rounds, the state |
| `dp-order-material` | The immutable statement layer everything cites |
| `dp-problem-objectives` | Problem + objectives + measures (no thresholds) |
| `dp-stakeholders-environment` | Who and in what conditions (`STK`, `ENV`) |
| `dp-boundary-scope` | In/out/external (`SCP`, `EXT`) |
| `dp-normative-sources` | Sources with snapshots and hashes (`SRC`, `OBL`) |
| `dp-gap-search` | The gap policy (four fields, materiality, no quota) |
| `dp-verify-citations` | Literal-citation control |
| `dp-verify-consistency` | Classification/magnitude/contradiction audit |
| `dp-close-feedback` | The only human review of ctx00; rounds; the log |
| `dp-freeze-handoff` | JSON freeze, equivalence proofs, hand-off note |
| `SKILL_ctx01` | Admission, rounds, gate 1; requirements only, never design |
| `sr-gap-questions` | The ctx01 gap policy (three anti-bias tests, cap 8) |
| `sr-draft-items` | REQ/LIM/AC/DFR with provenance, in dependency order |
| `sr-coverage-contrast` | Backward coverage + blind review |
| `sr-gate-check` | Seven gates as an evidence table; computes, does not decide |
| `sr-dee-report` | The one document the person reads per output |
| `sr-feedback-cycle` | Round table, counters, forced closure at O3 |
| `sr-improvement-plan` | Plan before edits; impact set; escalation |
| `16/17/15` | A different methodology: V-SIL v3 chain, reports, cycles, GT |
| `12` | A different product: audit-profile schema |
| `18` | A different product: scaffold SOTA audit prompt |

**Shared assumptions.** All of A assumes a POSIX shell (`sha256sum`, `jq`, `grep`, `comm`, `diff`), a repo root, and a person who answers in literal tokens. All of B assumes `codeanvil`, `.codeanvil/`, and a runtime with skills. C and D assume neither.

**Where they disagree — five collisions, all textual:**

1. **Which file is the entry point.** `AGENTS.md` says "This file is the entry point" and "read this first"; `16.md`'s own layout diagram says "`AGENTS.md` <- you are here (canonical instructions)" — and it is not named AGENTS.md in this archive.
2. **What a gate verdict is called.** A: `APROBAR` / `AJUSTAR` / `DETENER`, and explicitly *not* `SEGUIR`. B: `HITL: PASS` / `HITL: FEEDBACK`, and "There is **no DENIED** state".
3. **What `R1`/`R2` mean.** Escalation targets (scope/requirements/design) in A's `AGENTS.md`; change classes that "stay within Ctx 01" in `sr-improvement-plan`; presentation rounds in ctx02/ctx03.
4. **What `STK-` means.** A stakeholder entity (`dp-stakeholders-environment`) or a stakeholder requirement (`STK-OPS-001`, `STK-SPEC-001` in B's chain and its fixture).
5. **What a score means.** `12`: `scale` is the *top* score. `18`: `base_score := 0` is perfect and penalties add.

---

## 2. The group trip

**Within A, the trip is encoded — in three places, consistently.** This is the opposite of a group whose order exists only by inference, and it is worth saying precisely where it lives: `AGENTS.md` §5–§6 (start conditions and mode), each orchestrator's step table (steps 1–7 for ctx00; 01.1–01.7 for ctx01), and each leaf's own `Inputs`/`Output`/`Exit condition`. A reader can predict the run without reading a single leaf.

1. **`AGENTS.md` — admit a request.** Mode (stage vs full), input selection (zero/one/multiple files), progress detection from `results/`. *Crosses:* an `@inputs/<doc>` reference and a stage name. *Edge:* written.
2. **`SKILL_ctx00` step 1 → `dp-order-material`.** Material becomes `intake.md` (`STM-nn`, immutable) + section 1 classifications. *Crosses:* `intake.md` + `problem-definition.md` §1. *Edge:* written (the orchestrator names the skill, the file and the exit condition).
3. **Steps 2–5 → objectives, stakeholders, boundary, sources.** Each writes its section, then runs its named verification. *Crosses:* sections 2–6 and `candidates.md`. *Edge:* written.
4. **Step 6 → `dp-close-feedback`.** Eleven sections, gap search full mode, whole-document verification, presentation, `APROBAR`. *Crosses:* the approved `.md`, section 10 log, counters. *Edge:* written.
5. **Step 7 → `dp-freeze-handoff`.** `problem-baseline.json` + `.sha256` + `CONTEXT-ctx00.md`. *Crosses:* three files with hashes. *Edge:* written — and this is the archive's cleanest boundary.
6. **`SKILL_ctx01` 01.1 admission.** Re-verifies ctx00's hashes, `status: frozen`, `APROBAR` with signer, closed questions. *Crosses:* nothing new; it re-reads. *Edge:* written, with shell commands.
7. **01.2–01.5 → `sr-draft-items`.** REQ/LIM/AC/DFR into `record.json`. *Crosses:* `record.json`, the shared artifact.
8. **01.6 → `sr-coverage-contrast` + `sr-gap-questions`.** Coverage table, blind review, omission candidates, new questions. *Crosses:* coverage rows and `OQ`s into `record.json`.
9. **01.7 → `sr-gate-check` → `sr-dee-report`.** Seven gates as an evidence table; then the DEE and response form. *Crosses:* gate rows into `dee.md` §5; the candidate hash into §6.
10. **Human stop → `sr-feedback-cycle` → `sr-improvement-plan` → back to `sr-draft-items`.** Rounds O1–O6. *Crosses:* `response-form.md` → plan rows → items. *Edge:* written, with the round table duplicated in two places ("identical to the orchestrator and PLAN §4").
11. **Freeze.** `requirements-baseline.json` + `.sha256` + `.md` + `CONTEXT-ctx01.md`. **The trip stops here.** ctx02 (`resolve-architecture-v2`) and ctx03 (`compile-build-package-v2`) are named in `AGENTS.md` §2, §3, §5, §6 and in its final-product sentence, and are not in the archive.

**Within B, the trip is encoded as a prerequisite table,** not as a sequence: each skill "checks its prerequisite report itself" and the file states "This is a **chain, not orchestration**". `S0 → G0 → S1 → G1 → S2 → G2`, with `RFD` outside, rework routed by verdict line (`design defect` → S1, `module defect` → S2), and a closed cycle restarted at S0 under a new name.

**Across the archive, the trip exists only by inference — and consists of one edge.** `AGENTS.md` ends at ctx03 with "`results/ctx03/final-spec.md` (the implementation document for the developer)". `16.md` begins at S0 with "`build_package.md` | The author's Build Package. S0 reads it". Same object, two methodologies: **A builds the Build Package that B normalises.** Nothing states it; the artifact name is the only evidence. C and D have no edge to anything, and D's domain (`agentic repository context engineering`, a `scaffold/` tree) does not appear in any other file.

**Loops.** A: ctx00 rounds (3) and gap re-runs (2); ctx01 rounds (6 outputs, 3 improvement feedbacks). B: gate iterations, rework, RFD suspension, cycle restart. No loop crosses from A into B.

---

## 3. Subgroups

**SG1 — ctx00 (`SKILL_ctx00` + 10 `dp-*`).** *Entry:* `AGENTS.md` → `Run ctx00 with @inputs/<doc>`. *Alone:* a complete, human-approved problem definition and a frozen baseline. *Lacks:* nothing it needs — this is the archive's only fully closed stage. *Designed?* Yes, and it is the only subgroup whose every edge is written.

**SG2 — ctx01 (`SKILL_ctx01` + 7 `sr-*`).** *Entry:* `Run ctx01`, gated on ctx00's hashes. *Alone:* a requirements baseline and a DEE. *Lacks:* ctx02/ctx03 to consume its baseline (so its output is terminal); `guardrails.md`, which supplies the seeded requirements it is required to carry. *Designed?* Yes — but its shared artifact `record.json` is read by five skills with three different link semantics (issue 5), which is a design defect inside the subgroup rather than a boundary problem.

**SG3 — B (`16`, `17`, `15`).** *Entry:* none — nothing routes to it. *Alone:* a readable standard for a V-model run, with no skills, no tooling and no GT. *Lacks:* everything it references. *Designed?* As a document, yes; as a member of this archive, no — three copies with no version marker (issue 9).

**SG4 — `12`.** *Entry:* none. *Alone:* a complete field specification for a profile. *Lacks:* the app that validates and the `templates/default.json` it says to start from. *Designed?* Yes, as a standalone format.

**SG5 — `18`.** *Entry:* none. *Alone:* a complete audit protocol for a `scaffold` tree. *Lacks:* the scaffold, and its own §0.2 and §4. *Designed?* Yes, as a standalone prompt — and it is the only member whose self-description ("Act as a Research Engineer…") is a complete statement of what it is for.

---

## 4. Issues

Group-level and propagating only. Member issues with no downstream effect are in `Navaja_group2_DocumentSet.md` and are not repeated.

**1. Two entry documents claim the same filename, the same authority and different chains.**
*Where:* `AGENTS.md` ("# AGENTS.md — Build-Package Methodology (read this first)", "This file is the entry point") against `16.md`'s layout diagram ("`AGENTS.md` <- you are here (canonical instructions)") and its opening ("All instructions below are binding"). `16.md` is the only file in the archive renamed to a number.
*What goes wrong:* an agent or person opening the folder gets A's chain (`ctx00 → ctx03`) and never learns that a second, incompatible chain (`S0 → G2`) claims the same filename and the same bindingness. Conversely a reader handed `16.md` follows a chain whose skills are all absent, and never sees the 20 files that would run.
*Scope:* group-level. *Type:* **concept error** — the archive has no rule for which document governs, and two documents that each say they do.

**2. The chain ends at ctx01, and "full run" is therefore not a mode.**
*Where:* `AGENTS.md` §2 (`ctx02` → `resolve-architecture-v2/SKILL.md`, `ctx03` → `compile-build-package-v2/SKILL.md`), §3 (both folders in the tree), §5 (start conditions naming `architecture-baseline.sha256`), §6 ("Run Full methodology … ctx00 → ctx03").
*What goes wrong:* `Run Full methodology with @inputs/<doc>` halts after ctx01 with no reachable next stage; §2's final product (`results/ctx03/final-spec.md`) cannot exist; and A's own composition edge into B (part 2) therefore has no producer. This is not a wrong instruction — it is an absent half that five sections of `AGENTS.md` assume.
*Scope:* group-level. *Type:* **execution error** (delivery), with a concept consequence: the pipeline's *purpose* (a Build Package a developer can implement) is exactly what the missing half would produce.

**3. The artifact the human approves is not the artifact that carries the approval — in both methodologies.**
*Where:* (a) `sr-dee-report` — "Compute the candidate baseline hash **over the items and exclusions** and show it in the DEE; the baseline is frozen only on approval", against `SKILL_ctx01`'s close, where the frozen `requirements-baseline.json` also carries `status`, the decision, the signer and the gates, so its SHA-256 can never equal the candidate hash and nothing reconciles them. (b) `16.md` — "`HITL: PASS` means the step is done … On a stage (S0, S1, S2), PASS means the output was delivered", and the next gate's prerequisite is "`S0.md` latest iteration `HITL: PASS`".
*What goes wrong:* in A the person signs a digest that no artifact reproduces, so "the approved content" is a claim rather than a check; in B the agent writes the token that admits the next gate, so every prerequisite in the chain can be satisfied by the agent's own markers. Two methodologies, one shape: the authority token is not bound to the content it authorises.
*Scope:* group-level — it is the property both methods are built to guarantee. *Type:* **concept error**.

**4. Four tokens cross member boundaries with two meanings each.**
*Where:* `SEGUIR` (computed by `sr-gate-check` as "no defect found"; named in `AGENTS.md` §1.1 as a reply that must never be read as approval); `AJUSTAR` (gate failure; and the person's request for changes); `R1`/`R2` (`AGENTS.md` §1.3 escalation targets vs `sr-improvement-plan`'s change classes that "stay within Ctx 01" vs ctx02/ctx03's presentation rounds); `Q-id`/`OQ-nn` (`CERRAR_FORZADO: <Q-id>` in `AGENTS.md` and ctx01's form vs `CERRAR_FORZADO: <OQ-nn>` in ctx00).
*What goes wrong:* a DEE showing `AJUSTAR` is read as the person having decided; a person typing `CERRAR_FORZADO: Q-03` cannot be matched to `items[]` ids of the form `OQ-03`; a row marked `R2` is either a design escalation or a requirement-stage edit depending on which document taught the code.
*Scope:* group-level — each collision sits exactly on a hand-off. *Type:* **concept error** for `SEGUIR`/`AJUSTAR` and `R1`/`R2` (the vocabulary was designed in two places); **execution error** for `Q-id`/`OQ-nn` (one identifier, two spellings).

**5. `deriva_de` carries two relations, and five skills read it as one.**
*Where:* `sr-draft-items` — a transferred statement "ends adopted (a REQ names it in `deriva_de`)"; `sr-coverage-contrast` — "covered by a requirement whose `deriva_de` names it" for objectives and in-scope elements; `sr-gate-check` — G01-5's `K1`/`K2` read the same field, NZC-1 reads it for statements; `sr-improvement-plan` — the impact set is computed "by following `deriva_de` downward".
*What goes wrong:* one requirement adopting `STM-07` and serving `OBJ-01` must list both, so the coverage table counts a statement id as an anchor, the gate's `K3` may match an obligation to a statement, and the impact set spreads across both graphs. No check can tell "derived from" from "covers".
*Scope:* group-level — the shared artifact's schema, with four readers. *Type:* **concept error**: traceability needs two edges, and the model has one field.

**6. Every leaf's declared inputs resolve outside the archive.**
*Where:* all ten `dp-*` skills open with `../../references/record-schema.md` (or `source-registry-schema.md`); `dp-order-material` and `dp-close-feedback` also point at `../../SKILL.md`; `SKILL_ctx01` names `references/records.md`, `item-schema.md`, `templates.md`; both orchestrators name `pipeline-layout/`; `AGENTS.md` names `.agents/skills/mapurito/SKILL.md`.
*What goes wrong:* the archive's own rename (`define-problem/SKILL.md` → `SKILL_ctx00.md`, `skills/` → `skills_ctx00.md/`) makes `../../references/` resolve to `<archive>/references/`, which does not exist, and `../../SKILL.md` to a missing file. So every written hand-off inside A terminates in absence: the skills can be read, not run. `SKILL_ctx00`'s claim that "each folder name equals its skill `name`" is false in the bundle for the same reason.
*Scope:* group-level (packaging). *Type:* **execution error**.

**7. The deferred-question queue has no drain, and the DEE cannot show it.**
*Where:* `sr-gap-questions` — "Raise at most 8 as `OQ` this run; record the rest in `not_asked` with their rank and evidence (**not discarded, just deferred**)", and "do not raise any new question in O3–O6"; `sr-dee-report` — "**4 What remains open**" lists "the DFRs … converted assumptions", not `not_asked`.
*What goes wrong:* a candidate deferred at O2 can only be promoted in a raising run, and raising stops after O2; it is never raised, never discarded, and never shown to the person. The stage's "open set" is computed from `OQ` objects, so the deferred queue is invisible at the one moment it could be reviewed.
*Scope:* group-level (the question pipeline spans two skills and the DEE). *Type:* **concept error**: a bounded queue with no drain.

**8. Two checks pass when their evidence is absent.**
*Where:* `sr-gate-check` G01-1 requires "every catalog guardrail present with `sembrado`", while `SKILL_ctx01` admits "An empty guardrail catalog (count `0`) makes the seeded-requirement check **vacuous**: record `guardrail_rows: 0`"; and `18.md` allows `⚪` for `C4`/`C5`/`C8` and says "When a criterion cannot be verified … explicitly state 'could not be verified'", with no scoring consequence.
*What goes wrong:* a project with no guardrails passes the gate that exists to prove guardrails were seeded, and a section whose freshness cannot be checked scores as if it were fresh. Both are "clean" in the only sense the machinery knows.
*Scope:* group-level — it is the same shape in two enclaves. *Type:* **concept error**: the verdict domain has no value for "not established", only for "pass".

**9. Three copies of one document, no version marker.**
*Where:* `16.md` = `17.md` byte-for-byte; `15.md` is a strict subset (no legacy-terminology block, no `S1`/`S2` rows, no execution-targets/MCP sections, no `VL-0`); all three open with the same eight lines and "All instructions below are binding."
*What goes wrong:* the stale copy forbids nothing and permits everything the current one forbids — most concretely, a reader following `15.md` will rewrite archived `service`/`SVC-nnn` artifacts to `subsystem`/`SUB-nnn`, which `16.md` explicitly prohibits ("do not rewrite old snapshots to the new term").
*Scope:* group-level (B's only artifact). *Type:* **execution error**.

**10. Unverifiable, and it sits on the backbone.** Whether `16.md`'s chain behaves as described turns on `codeanvil`, 14 absent skills and the absent `.codeanvil/`; whether A's citations can be verified at all turns on the absent `references/`. *What would settle it:* the `define-problem/references/` and `specify-requirements/references/` folders, `pipeline-layout/`, and the `codeanvil` CLI. *Type:* **unverifiable.** It does not change the verdict: issues 2, 3 and 5 hold without them.

*Educating paragraph.* The cause of 3, 5 and 8 is one habit: each of them was written where the concept is *stated* and not where it is *executed*. The candidate hash is computed where the DEE is drafted, not where the baseline is frozen; `deriva_de` is defined where a statement is adopted, not where coverage reads it; G01-1's "every guardrail" is written for the normal case and the empty-catalog case was discovered later and patched with a counter. That is the classic failure mode of specifications that grow by accretion across stages written at different times — the field called **interface contracts between pipeline stages**, and, for the identity half, the **referential integrity / one-name-one-referent** discipline in schema design. The reading is on traceability models (what a link must carry to be checkable in both directions) and on decision-rule standards for conformity (which also bears on Q1 below).

---

## 5. Concepts and their executions

| Concept | Stated in | Executed in | Concept sound? | Execution sound? | Issues |
|---|---|---|---|---|---|
| Stage decomposition with one orchestrator per stage | `AGENTS.md` §2, both orchestrators | both orchestrators | **Yes** — the set's best idea | Yes for ctx00; truncated for ctx01 | 2 |
| Leaf skills loaded only by their orchestrator | `AGENTS.md` §2, `SKILL_ctx00` "The skills" | both orchestrators | Yes | Partly — `dp-verify-consistency` reads `../dp-gap-search/SKILL.md` directly | — |
| File-only hand-off, no conversation memory | `AGENTS.md` §3 | `CONTEXT-ctxNN.md` | Yes | Yes | 6 |
| Hash-bound baselines with admitted upstream hashes | `AGENTS.md` §1.4, §5 | `dp-freeze-handoff` step 7, ctx01 admission | Yes | Yes | — |
| Human-only gate, literal tokens | `AGENTS.md` §1.1 | `dp-close-feedback`, `dp-freeze-handoff`, ctx01 close | Yes | **No** — `SEGUIR`/`AJUSTAR` collision; 16's agent-written PASS | 3, 4 |
| Provenance classes (`declarado`/`derivado`/`propuesto`) | `AGENTS.md` §1.2, `sr-draft-items` | `dp-verify-citations`, `sr-gate-check` G01-1 | Yes | Partly — bare anchors and uncited `[D]` pass | 8 |
| Immutable statement layer | `dp-order-material` step 5 | `intake.md` | Yes | No — immutability declared before the recount | — |
| Seeded, non-deletable requirements from a catalog | `SKILL_ctx01`, `sr-draft-items` | G01-1, NZC-1 | Yes | No — vacuous when the catalog is empty | 8 |
| Backward coverage K1–K3 | `sr-coverage-contrast`, G01-5 | same | Yes | Partly — `deriva_de` carries two relations | 5 |
| Blind independent review | `sr-coverage-contrast` §B | same | Yes | Partly — falls back to shared context, unblocked | — |
| DEE as the single human-facing narrative | `sr-dee-report` | `dee.md` | Yes | No — candidate hash is decorative; `not_asked` invisible | 3, 7 |
| Gate as evidence table, not decision | `sr-gate-check` | same | Yes | Yes (the clearest contract in the set) | 4 |
| Pair gate with cross-document rules (G0-X) | `16.md` | `G0_valid_req_and_GT` (absent) | Yes | Unverifiable — "the G0-X cross-document rules" are named, never stated | 10 |
| Cycle as the unit of a run | `16.md` | `codeanvil status` (absent) | Yes | Unverifiable | 10 |
| A produces the Build Package B consumes | Nowhere — inferred | Nowhere | **Yes** — the only reading that makes the archive one thing | No — ctx03 absent | 1, 2 |
| Compliance-relevant measurand set | **Nowhere** | **Nowhere** | **Absent** | — | 7, part 7 |
| One authority token bound to one content hash | `AGENTS.md` §1.8 (intent) | neither methodology | Yes | **No** | 3 |

---

## 6. Verdict

**Split** — continue SG1 (`SKILL_ctx00` + 10 `dp-*`), SG4 (`12`) and SG5 (`18`); redo SG2's shared artifact model before ctx02/ctx03 are written; redo SG3 as one versioned document.

**Reasoning.** The archive's problem is not that each member is misconceived — it is that four things were bundled and one of them is half-built at exactly the seam that matters.

- **SG1 meets Continue.** Its hand-offs are written, its artifact model is consistent (`intake.md` immutable, `candidates.md` as a durable queue, `problem-definition.md` as the only prose, `problem-baseline.json` as the only machine copy), and its issues are execution errors inside members: immutability ordered before the recount, `part C` adding questions after numbering, the dual applicability authority in `dp-normative-sources`, the anchor hole in `dp-verify-citations`. Fixing any of them changes nothing another skill consumes.
- **SG2 meets Redo, on its artifact rather than its skills.** `record.json` is one object read by five skills with three incompatible link semantics (`deriva_de` for adoption, coverage and impact — issue 5), a candidate hash that cannot survive freeze (issue 3), and a `not_asked` queue nothing drains (issue 7). Those are the fields ctx02 would inherit: writing `resolve-architecture-v2` against this schema would bake in the ambiguity, which is precisely gDissect_'s Redo test — "resolving the issues would change what the boundaries between members are meant to carry."
- **SG3 meets Redo.** Three copies, no version marker, a chain that denies being a chain, and an agent-issued token admitting every gate (issues 3b, 9). It is one document that needs to be one document.
- **Why not Continue for the archive.** Issue 1 has no member-level fix: two entry points cannot both be "read this first", and choosing which is a group-level decision about what the archive is.
- **Why not Redo for the archive.** That would discard SG1 — the only member set in this corpus that enforces anything, and whose concept errors are confined to members whose inputs and outputs can stay as they are. gDissect_'s rule is to decide by *where* the problems must be resolved, not by how many there are.
- **Why not Undetermined.** Issue 10 is unverifiable but sits behind issues 2, 3 and 5, which do not depend on it.

**What carries forward regardless.** The stage decomposition with one orchestrator per stage; the file-only hand-off with a `CONTEXT` note; hash-bound baselines with admitted upstream hashes; the provenance triple; the immutable statement layer; the gap policy with no quota (and its "no gaps is a valid result"); the gate as an evidence table that computes but does not decide; the coverage table plus blind review; the DEE as the single narrative; the seeded-catalog idea; the pair gate with cross-document rules; the cycle.

**What does not carry forward.** The `SEGUIR`/`AJUSTAR` verdict vocabulary; `deriva_de` as a single relation; the candidate hash as the review anchor; `not_asked` as a queue without a drain; the claim that a check can pass without its evidence (empty catalog, `⚪`); "This file is the entry point" in two files; three copies of one instruction set.

**The phases as the group currently implements them.**

| Phase | Members | Sound? | Affected by |
|---|---|---|---|
| Admit a run (mode, input, progress) | `AGENTS.md` §4–§7 | Sound | 1, 6 |
| ctx00 steps 1–5 (order, objectives, stakeholders, boundary, sources) | 5 `dp-*` | Sound, four execution defects | `dp-order-material`, `dp-normative-sources` |
| ctx00 step 6 (close, rounds, log) | `dp-close-feedback` | Sound | its single recovery path |
| ctx00 step 7 (freeze, hand-off) | `dp-freeze-handoff` | Sound, one over-claiming check | "No threshold" |
| ctx01 admission + drafting (01.1–01.5) | `SKILL_ctx01`, `sr-gap-questions`, `sr-draft-items` | Schema unsound | 5 |
| ctx01 contrast (01.6) | `sr-coverage-contrast` | Sound, two holes | category vocabulary, inline fallback |
| ctx01 gate (01.7) | `sr-gate-check` | Sound mechanism, collision at the token | 4, 8 |
| ctx01 report and rounds | `sr-dee-report`, `sr-feedback-cycle`, `sr-improvement-plan` | Unsound artefact | 3a, 7, `R1`/`R2` |
| ctx02 / ctx03 | — | **Absent** | 2 |
| V-SIL S0–G2 | `16` only | Unverifiable; document-level defects | 3b, 9, 10 |
| Audit profile | `12` | Sound as a format | 2 inert fields, validation gap |
| Scaffold audit | `18` | Scoring unsound | 8, missing §4 |

---

## 7. Answers to the three questions

**Outside the skill's ceiling.** gDissect_ ends at part 6 and forbids prescriptions. The questions ask for judgements and, in the third, for remedies; this part is my analysis of the same evidence and is not something gDissect_ licenses.

### Q1. Is the compliance-relevant measurand set properly specified?

**No — but the answer has changed shape since the first dossier, and the distance is much shorter.**

Three facts, each checked across all 25 files:

1. **The word does not exist, and neither does the concept.** "Measurand" 0 occurrences. "Conformity" 0. "Uncertainty" 0. "Compliance" appears **once**, in `18.md`, meaning "perfect compliance" with an audit criterion — a scaffold's compliance with a SOTA criterion, nothing to do with a regulated quantity. "Exposure" 0. "Emission" once, in `dp-normative-sources`' list of "typically regulated domain[s] (telecommunications, personal data, emissions, regulatory evidence)". A methodology that never names the compliance object cannot have specified its set.
2. **The SDR content is four words.** "SDR" appears 4 times: three are the same example cycle name, `"Test SDR USRP IoT Signals"` → `01_test_sdr_usrp_iot_signals`, in `15`/`16`/`17`; the fourth is `SKILL_ctx01`'s description, "limits of the SDR/platform/RF environment". That description is the **only** place in 25 files where the methodology declares its subject. "Spectrum" appears 6 times, all of them `marconi-survey-spectrum` and "spectrum survey" as GNU Radio tooling. The methodology is domain-agnostic by design; the effect is that its subject enters only through the Ground Truth, which is absent.
3. **What does exist is the specification apparatus, and it is good.** `LIM` (limits) and `AC` (acceptance criteria) are first-class item types, with `REQ` and `DFR`. Quantitative requirements must carry value + unit + operator, and gate **G01-2** checks it; **G01-3** checks that "no numeric REQ or AC exceeds the LIM it cites, compared like-for-like after unit coherence"; **G01-4** checks that "every mandatory REQ has an AC with the five elements … and the AC measures the requirement"; **G01-5** checks coverage `K1`–`K3`. That is a real measurement-specification machinery, and it is the first in this corpus that *enforces* anything.

**The scorecard.** Eight fields make a quantity compliance-relevant; this archive supplies two fully and three partially:

| Field | Status here |
|---|---|
| Quantity identity (what is measured, as a named object) | **Absent.** No item type carries a quantity identity; `AC` links to a `REQ`, and `REQ` links to anchors via `deriva_de`. Nothing names the thing measured. |
| Value + unit + operator | **Present and enforced** (G01-2). |
| Limit, with source, edition and jurisdiction | **Mechanism present, not required of a limit.** `dp-normative-sources` captures `issuer, identifier, version, origin, retrieved, snapshot, hash, status: verified` — exactly the version identity the first dossier lacked. But `sr-draft-items` only asks a LIM for "its five fields and a citation", and a citation may be a statement, not a verified `SRC`. |
| Detector, bandwidth, averaging | **Absent.** `AC.method` is `test`/`analysis`/`inspection`/`demonstration` — *how verification will be shown*, not *how the quantity is measured*. The two are different vocabularies and the archive has only the first. |
| Observation point / orientation | **Partially present, unlinked.** `ENV` conditions exist and include "physical, electromagnetic, network, temporal and access conditions" (`dp-stakeholders-environment`), but `ENV` has no link to any `LIM` or `AC`, so a criterion cannot point at the place it applies to. |
| Uncertainty | **Absent.** 0 occurrences; G01-3's like-for-like comparison has no uncertainty term. |
| Conformity decision rule | **Absent, and actively confused.** G01-3 compares a requirement to a limit — a *design feasibility* test, not a conformity statement. Nothing says how a measured value within `U` of a limit is adjudicated. |
| Disposition when unmeasurable | **Partially present.** `DFR` (controlled deferral) is the nearest mechanism: a deferral with `sin cota` is exactly "this cannot be bounded yet", and it is carried to the signer as a "not acceptable until closure" item. It was built for schedule, not for instrument capability — but the shape fits. |

### Q2. Can these skills serve as the foundation for developing the SDR-based design methodology?

**As a process foundation: yes — the first in this corpus that could be one. As the SDR or compliance foundation: no, and the archive does not claim to be.**

Using the test applied to the first dossier — a foundation is what the next layer is entitled to assume:

| What the next layer must assume | Guaranteed here by | First dossier | This archive |
|---|---|---|---|
| A vocabulary for what counts as evidence | tier model | ✔ (sound) | **✔** provenance classes + `SRC` verification |
| Version identity for a cited source | — / manifest | ✘ (placeholder) | **✔** `SRC.version` + snapshot + hash |
| A rule for when evidence is sufficient | gate `G(θ)` | ✔ but not executable | **✔** G01-1…NZC-2 as an evidence table |
| A requirement identity and a trace | evidence map | ✘ (no ID field) | **◐** `REQ`/`deriva_de`, but one field for two relations |
| A hand-off format between stages | — | ✘ (all implied) | **✔** `CONTEXT-ctxNN.md` + baselines + hashes |
| A gate that only a person can pass | HITL | ◐ | **◐** sound in intent, broken at the token (issue 3) |
| A measurand set | — | ✘ | **✘** (Q1) |
| A conformity decision rule | — | ✘ | **✘** |
| Domain content (SDR, RF, spectrum) | — | ✔ (thin) | **✘** — four mentions, three of them a filename example |
| The complete chain | — | ✘ (no chain) | **✘** — stops at ctx01 |

So: **yes as the machine, no as the content.** Two qualifications matter more than the table. First, the genericness is a *feature*: a domain-agnostic stage machine that refuses to invent values is exactly what an SDR methodology needs, because SDR design is where plausible numbers without sources do the most damage. Second, the subject enters only through the Ground Truth (`build_package.md` → StRS/SyRS), and the Ground Truth is absent from the archive — so what this set can be the foundation *of* is entirely determined by a file it does not contain. That is not a defect in the skills; it is the boundary of what "foundation" means here.

### Q3. Is any information missing from the compliance-relevant measurands? How to close it within the existing workflow

**Nothing is missing that would have to be invented in a new document. Three fields are missing that the machinery cannot express, and the remaining five are already expressible — they are simply not required.**

**Step 1 — What the machinery already provides (no new artifacts).** The archive supplies four of the six mechanisms a measurand set needs, which is why the remedy is short:

- **An authoritative, non-deletable channel:** `pipeline-layout/guardrails.md`. Requirements seeded from it enter every ctx01 with `sembrado: true`, cannot be deleted, are hash-pinned in `record.json`, and are checked by G01-1 and NZC-1. This is the methodology's own definition of "authoritative": catalog-backed, person-owned, non-removable, hash-verified. A measurand set placed anywhere else would be an input-dependent suggestion; placed here it is a standing obligation.
- **A version-identity mechanism:** `dp-normative-sources` — `SRC` with `issuer`, `identifier`, `version`, `origin`, `retrieved`, `snapshot_file`, `snapshot_sha256`, `status`. A limit's edition and jurisdiction become `SRC` fields, and the jurisdiction question already has a route: a `normative` open question resolved by the person, never by the agent.
- **A bound form:** `LIM` with five fields, plus G01-2's value + unit + operator and G01-3's like-for-like comparison.
- **An adjudication form:** `AC` with five elements, a method from a closed set, and G01-4's requirement that the AC measures the requirement.

**Step 2 — What is genuinely missing, and where each gap belongs.**

| Gap | Why the machinery cannot express it | Where it belongs |
|---|---|---|
| **Measurand identity and its binding** | `AC` → `REQ` → `deriva_de` is a requirement graph; no field names the quantity, so two ACs on the same quantity are indistinguishable from two quantities | a `measurand` reference on `LIM` and `AC` (or a `MEA-nn` type) in `item-schema.md`; checked in G01-4 |
| **A limit's citation must be a verified source** | `sr-draft-items` accepts "a citation", which may be a statement; `LIM` can rest on a `[D]` line | tighten G01-2: a `LIM`'s citation resolves to an `SRC` with `status: verified` and a snapshot |
| **Uncertainty as a first-class item** | no field, no gate; G01-3 compares point values | an `AC` whose method is `analysis` and whose measured quantity is the budget — or a `LIM` per term. Nothing new is needed structurally; what is missing is the requirement that the composition exist |
| **Detection/averaging parameters** | `AC.method` is a verification method, not a measurement parameter | the `LIM`'s five fields (bandwidth, detector, averaging window) — a content addition, not a schema one |
| **Observation point and orientation** | `ENV` exists but is unlinked | an `ENV` reference on the `AC`; the ENV type list already includes electromagnetic conditions |
| **The conformity decision rule** | G01-3 is a design-feasibility comparison and is the only place a limit and a number meet | a `decision_rule` field on `AC` (`simple acceptance` / `guard band` / `shared risk`), checked in G01-4. Do **not** overload G01-3 |
| **Class of measurand** | `LIM` has no subtype, so a compliance limit and an envelope limit look alike | a class field on `LIM` (`compliance` / `supporting` / `data-quality`) so coverage K3 and the DEE can separate them |
| **Ownership and change control of the set** | — | already solved by `guardrails.md` being person-owned and hash-pinned; what is missing is only the statement that the measurand catalog *is* that file |

**Step 3 — The sequence, expressed entirely in steps that already exist.** No new phase, no new stage, no new document type:

1. **Seed the catalog.** In `pipeline-layout/guardrails.md`, one row per compliance measurand, in the catalog's own format (`GRD-nn`, `modality_marker`). This is the same act as the existing "only a person changes `guardrails.md`" rule; it converts the measurand set from a document into an obligation.
2. **Source the limit.** For each measurand, one `SRC` through `dp-normative-sources`, with the standard's edition in `version` and the jurisdiction in `issuer`. Where the edition or the jurisdiction is unsettled, the existing `normative` question carries it to the person — the one place in either dossier where jurisdiction has a mechanism.
3. **Bind the bound.** One `LIM` per measurand (five fields + measurand id + class), one restriction `REQ` per limit (already the rule: "one restriction REQ per obligation … with `active: true`"), one `AC` per mandatory requirement with method, decision rule and the `ENV` it applies at.
4. **Let the existing gates carry it.** G01-2 gains one condition (the `LIM`'s citation is a verified `SRC`); G01-4 gains two (the `AC` names a measurand; the `AC` names a decision rule). G01-3 is left alone. No new gate, and no change to the round table.
5. **Report the class.** `LIM.class` flows into the DEE's section 2 and into coverage `K3`, so a reviewer sees which limits are compliance limits and which are envelope limits.
6. **Compose the budget rather than inventing it.** Each uncertainty term is a `LIM` with a source and a value; the budget `AC` measures the combination. The `DFR` with `sin cota` is the honest disposition for a term that cannot be bounded — which is the correct answer for a single-axis sensor's polarization error.

**The closing observation, and it is the useful one.** The two archives are complementary and were written by the same author. The first has the only Class A measurand in the corpus — `14.md`'s `E_z` chain, with a worked uncertainty budget, a declared polarization limitation, and no machine to hold it. The second has the machine — catalog-backed seeded requirements, verified normative sources with editions, limit/acceptance item types, gates that check units and coverage — and no measurand. Neither archive contains both, and the composition needs no new document: `14.md`'s `E_z`, its `K_cal`, its noise floor, its antenna factor and its five budget terms instantiate directly as one `SRC` (EN 50413 / ICNIRP, edition pinned), one compliance-class `LIM` per term, one `AC` for the RMS field over 360 s at a named point, and a decision rule. That is what "establishing an authoritative set" looks like inside this workflow: not a new specification, but a catalog seeded from one document into the other.
