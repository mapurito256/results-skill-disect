# gDissect_ — the eight `Downloads\oscar` documents as a group

Run per `pSkills\gDissect_.md`. Parts 0–6 are the skill's output. **Part 7 is outside its ceiling** — the skill ends at the verdict and forbids prescriptions; the three questions asked require them, so they are answered separately and labelled.

`skill-dissect` is available as text at `pSkills\Navaja_.md` and was run on every member. Both member dissections (first and second pass) are in `Navaja_oscar_DocumentSet_SecondPass.md`, current against the sources.

---

## 0. Members

| # | Member | Kind | Dissection source | Interface block | Files missing |
|---|---|---|---|---|---|
| 1 | `02.md` | Documentation (repo README) | Supplied, current (pass 2) | Appendix A | — |
| 2 | `04.md` | Prompt file — skill plumbing, input side | Supplied, current | Appendix A | `.agents/skills/pseudocode-specific/SKILL.md` |
| 3 | `05.md` | Test fixture — skill plumbing, oracle | Supplied, current | Appendix A | `build_package.md`, `G0_StRS.md`, `G0_SyRS.md`, G0 record, `g0_validate.py`, the v3 skills |
| 4 | `06.md` | Runbook (procedure) | Supplied, current | Appendix A | `02-debian-setup.md`, `03-arch-setup.md`, `04-fedora-setup.md` |
| 5 | `09.md` | Vendor datasheet | Supplied, current | Appendix A | — |
| 6 | `11.md` | Agent definition (`AGENTS.md`) | Supplied, current | Appendix A | `context/AI_RULES.md`, `context/issues-campaign-19may26.md`, `context/copilot-instructions.md`, `context/OPTIMIZATION_ROADMAP.md` |
| 7 | `14.md` | Metrology procedure | Supplied, current | Appendix A | The CLI it invokes (`calibrate`, `calibrate-multi`, `noise-floor`, `measure`, `measure-psd`) is never specified |
| 8 | `19.md` | Methodology specification | Supplied, current | Appendix A | The Golden Reference `[GR]`; external references `[1]`–`[29]` |

**Group boundary.** I treat all eight as members because the request names all eight. Six of them are not skills in gDissect_'s sense (only `11.md` is an agent definition; `04`/`05` are instructions *to* skills; `19` prescribes a procedure for humans). The consequences of that are part 1, and they are decisive.

**Group-level statement of purpose.** None exists. There is no orchestrator, no plugin manifest, no README for the set, no shared frontmatter, and `02.md` — the only README — describes a different repository. Per gDissect_, the absence is itself a finding, and it is issue 1.

**Interface contradictions.** None. Every quote in Appendix A was taken from the source in this session and matches what both dissections assert. One shortfall to disclose: gDissect_ asks for per-member dissection files under `dissections/`. The dissections already exist as one published report (pass 2), so I did not write eight near-duplicate files; Appendix A adds the interface blocks the group analysis needs. The analysis is unaffected.

---

## 1. Group concept

**The job the group does.** Nothing, as a group. Each member does a job; the eight together are a *dossier* — a collection of materials about one subject (SDR-based spectrum work, FM band, HackRF-class hardware, Colombia) assembled by one author across several projects. No member names another, no member consumes another's output, and no artifact specifies what the set is for.

**The stated purpose: none, anywhere.** My reading, marked as inference from the request rather than from any member: the set is the raw material for an SDR design methodology whose subject is compliance — the thing the third question calls "the compliance-relevant measurand set". Under that reading the members sort into six roles, and the sort is coherent even though nothing states it:

- **the method** — `19.md` (ten phases, evidence tiers, gate, metrics)
- **the evidence** — `09.md` (T2: hardware limits), `14.md` (T1 standards plus T2 antenna data)
- **the acceptance test** — `05.md` (what a wrong claim looks like)
- **the generation contract** — `04.md` (how an artifact is asked for)
- **the machinery** — `06.md` (where the tools run)
- **the instance** — `11.md` (a real deployment's agent contract)
- **the container** — `02.md` (the practice's front door)

**The core idea, and what the split is supposed to buy.** This is not a pipeline decomposition (stages of one run) and not a router-plus-specialists. It is a decomposition by **kind of claim**: what must be known (`09`, `14`), how a claim is produced (`04`), how it is judged (`05`), how it is grounded (`19`), where it runs (`06`), and what an instance looks like (`11`). The split buys exactly one thing, and it is the right thing: it lets a design claim be checked against something other than its designer — evidence at tiers rather than recall, an oracle rather than a reviewer, a deployed instance rather than an abstraction. **That idea is sound.** It is also stated nowhere, and no member implements an edge to anything else, so the split currently buys nothing: seven documents that could support each other, each written as if alone.

**Division of labour, one line each.**

| Member | Role in the whole |
|---|---|
| `19.md` | The only artifact that classifies the others (T1–T6) and defines what "supported" means |
| `14.md` | Turns receiver output into a physical quantity with an uncertainty budget |
| `09.md` | A T2 artifact: what a hardware limit looks like when documented well, and how it fails |
| `05.md` | The only artifact that states what a wrong design looks like |
| `04.md` | The only artifact that states what a request to an agent must contain |
| `06.md` | The only artifact about the machine rather than the method |
| `11.md` | The only artifact that constrains an agent at runtime |
| `02.md` | Names the practice; supplies none of its artifacts |

**Assumptions they share.** A host with Python and `numpy`/`scipy`; a human reviewer in the loop (`19` P7, `05`'s operator, `11`'s "the user's config is the source of truth"); an SDR in the FM broadcast band as the object of interest.

**Assumptions they conflict on — three of them, and they matter.**

1. **Which radio.** `05` and `19` §9: HackRF One. `11`: HackRF One (the one consistent pair). `09`: PlutoSky R2, AD9361/AD9363. `14`: B200/B210, with limits ("RX input power: **-15 dBm max**", gain 0–76 dB, "Analog bandwidth 200 kHz – 56 MHz") that belong to no other member's hardware. Three radio families across eight documents, and no member says which one the methodology is about.
2. **Which system class.** `05`: an FM broadcast spectrogram. `19` §9: FM sensing on a HackRF. `19` §10: an embedded LTE system under compliance. `11`: a fixed spectrum-monitoring sensor with campaign scheduling. `14`: field-strength exposure assessment. That is four different regulatory objects — occupancy, design, emission compliance, human exposure.
3. **Which operating system.** `06`: Windows host, WSL2, GNU Radio inside Linux, explicitly never on Windows. `14`: a Linux host (`/sys/module/usbcore/parameters/usbfs_memory_mb`). `11`: a Raspberry Pi 5 with `libgpiod` and systemd. Nothing says whether these are three machines or one.

---

## 2. The group trip

**The order is not encoded anywhere.** No member references another; there is no orchestrator; the only cross-member term in the whole set is the word "compliance", used in three different senses. Everything below is *inferred* from subject matter and from the artifacts each member produces, and the inference is a finding in its own right (issue 5).

1. **`06` — establish the machine.** Windows host → `usbipd` → WSL2 distro → `lsusb` and `hackrf_info` both succeed.
   *Crosses:* a working attach and a GNU Radio installation. *Edge:* **implied** — `05` says "in Python with GNU Radio 3.10 or libhackrf" and never mentions `06`.
   *Why:* nothing downstream runs without a device the toolchain can see.

2. **`04` — generate.** Ask a coding agent for pseudocode and Python for a 2nd-order Butterworth on synthetic IQ.
   *Crosses:* an unnamed Python file. *Edge:* **none** — no member consumes it.
   *Why:* presumably the convention layer (explicit `END`, `←`, casing) is meant to be reusable; nothing carries it forward.

3. **`05` — accept or reject a design.** Feed `build_package.md` into `S0-1`, the pair into `S0-2`, the pair plus record into `S1-1`.
   *Crosses:* a StRS/SyRS pair, a `G0 GATE VERDICT: PASS`, and a "layered design" carrying requirement IDs `SYS-PSD-001`, `SYS-ACQ-001`, `HWC-BUS-001`, `STK-OPS-001`, `STK-SPEC-001`. *Edge to `19`:* **implied, and lossy** — `19`'s evidence map has `parameters[]`, no requirement-ID field (issue 6).
   *Why:* an oracle is the only way to know a flow found the traps rather than produced plausible prose.

4. **`19` — ground the design.** P0 Θ → P1 corpus → P2 chunk → P3 index → P4 query → P5 retrieve → P6 reason → P7 gate → P8 package → P9 feedback.
   *Crosses:* `design.md`, `parameters.yaml`, `evidence_map.json`, `gate_report.md`. *Edge to `11`:* **implied, and lossy** — `11`'s configuration is environment variables and server-supplied `sample_rate`/`nperseg`/FFT resolution; there is no field for a parameter's provenance.
   *Why:* the whole point is that every number carries a source or is refused.

5. **`14` — measure.** Calibrate (`K_cal`), characterise noise floor, acquire 360 s, Welch, notch the LO spike, convert per bin, integrate, average, report `E_z ± U`.
   *Crosses:* a number in V/m and a five-term uncertainty budget. *Edge to `19`:* **written** — P9 says downstream results are "stored as T4 evidence (SigMF captures, reports)". This is the set's only written cross-member edge. *Edge to `11`:* **implied, and broken** — `11`'s `status.py` reports PSD/power; nothing converts it, and `14`'s hardware is not `11`'s.
   *Why:* a design that is grounded but never measured is untested; `19` §12 concedes exactly this.

6. **`09` — supply or withhold a hardware limit.** Read the variant matrix, pick a SKU, confirm clocking.
   *Crosses:* a T2 claim with a condition attached ("*(with hack)*"). *Edge to `19`:* **implied** (it is the T2 artifact the tier table describes). *Edge to `14`:* **implied and blocked** — `14` needs max input, gain range and bandwidth for whatever board it runs on; `09` gives none.
   *Why:* hardware limits are the tier that bounds every other tier.

7. **`02` — announce.** No step in the trip. It is a front door to a different building.

**Loops.** `19` P7 fail → re-query or expand corpus; P9 → corpus update. No loop crosses a member boundary. **Branches.** Which entry point a request uses is decided by the user, not by anything in the set: a request about a radio reaches `09` or `06`; about a design reaches `05` or `19`; about a measurement reaches `14`; about code reaches `04` or `11`. No description competes for another's trigger, because none of them has a trigger.

**What a reader can predict from this section:** that on a new request exactly one member runs, and the other seven do not.

---

## 3. Subgroups

Four candidate clusters. Only one is a subgroup in gDissect_'s sense.

**SG1 — `{04, 05}`, the generate/grade pair.** *Entry:* either. *On its own:* each does its own job completely (a prompt; a fixture). *Without the rest:* `04` lacks its skill and `05` lacks its pipeline and validator. *Designed or merely possible?* **Merely possible.** They share a house style — named requirements, explicit expected output, an interest in planted failure modes — but they drive different pipelines in different domains (a notebook repo's pseudocode skill; a chat-only requirements chain). Running them together is something a reader might do; nothing makes them one step.

**SG2 — `{09, 14}`, the evidence pair.** *Entry:* either. *On its own:* you can specify a measurement chain, and separately know what a good datasheet looks like. *Without the rest:* `14` cannot be instantiated on `09`'s hardware — no max input, no gain range, no bandwidth — and `09` cannot be verified against `14`'s chain. *Designed?* **Merely possible, and it fails on numbers** rather than on structure.

**SG3 — `{06, 05}`, the reproduction path.** *Entry:* `06`. *On its own:* a working HackRF inside WSL with GNU Radio 3.10, which is exactly what `05` says it needs. *Without the rest:* no oracle, no method, no measurand. *Designed?* **Designed for** — `06`'s opening rule ("Do not install GNU Radio or SDR tools on Windows") and `05`'s "Python with GNU Radio 3.10 or libhackrf" describe the same arrangement, even though neither names the other. This is the set's one real subgroup.

**SG4 — `{19, 11}`, the agent-facing pair.** *Entry:* `19` §11. *On its own:* nothing runs. *Without the rest:* `19` §11 says M2 should expose retrieval and the evidence map as tools to an M3 agent; `11` is an M3 agent's contract. *Designed?* **Merely possible** — `11` has no retrieval, no corpus and no evidence map, and `19` never mentions a sensor. The interface is described in one member and unimplemented in the other.

---

## 4. Issues

Confirmed only, in the order found. Scope is *member-level* or *group-level*; type is *concept*, *execution*, or *unverifiable*. Member issues with no downstream effect are not repeated — they are in the pass-2 report.

**1. No group purpose, and the members serve four different purposes.**
*Where:* the whole set. There is no README for the set, no manifest, no orchestrator; `02.md` — the only README — announces a notebook repository and never mentions SDR, spectrum, field strength or retrieval.
*What goes wrong:* on a request like "ground this receiver design", no member claims it, so whichever file the user opens defines the job. A reader arriving at `02` learns about teaching notebooks and never reaches the other seven; a reader arriving at `19` gets a methodology with no sensor; a reader arriving at `14` gets a metrology chain with no design. The set behaves as eight independent documents wearing one folder.
*Scope:* group-level. *Type:* **concept error** — there is no decomposition decision to be wrong about; the grouping is the folder, not an idea.

**2. The measurand vocabulary is absent, and three incompatible quantity vocabularies stand in for it.**
*Where:* `05` (requirement IDs: `SYS-PSD-001`, `SYS-ACQ-001`, `HWC-BUS-001`, `STK-OPS-001`, `STK-SPEC-001`); `14` (physical quantities: `E_z`, V/m, PSD in digital²/Hz, dBµV/m); `19` (`Θ = {f_s, N_FFT, G_RF, B, P_FA, detector}` — design parameters); `11` (operational outputs: PSD dumps, campaign records, status). The word "measurand" occurs in **none of the eight**.
*What goes wrong:* three kinds of quantity are used under three names and none is labelled as the thing compliance is judged on. A requirement ID from `05` cannot be read as a physical quantity; a parameter from `19` cannot be read as a measurement; a PSD dump from `11` cannot be read as either. On a request like "show that this sensor's output supports a compliance statement", no member can answer, and each member's answer would use a different noun.
*Scope:* group-level — it is the decomposition's missing allocation. *Type:* **concept error**.

**3. The one member that requires versioned evidence is surrounded by members that cannot supply a version.**
*Where:* `19`, `version(S_j) ⊨ target` and "Version applicability — All citations — 1.00", against `09` ("70 MHz - 6 GHz *(with hack)*", no revision, no date), `14` ("aligned with EN 50413 and ICNIRP guidelines" — no edition, no year), `05` ("Clause numbers … are illustrative for testing the methodology").
*What goes wrong:* `19`'s gate can only pass on evidence that states its own revision, and every T1/T2 artifact in the set fails that test — not because it is wrong but because revision identity is absent. A corpus built from `09` and `14` yields citations that either fail `version(S_j) ⊨ target` or pass it vacuously, and `19` §8's "version pinning" has nothing to pin.
*Scope:* group-level, and it propagates `19`'s placeholder-manifest issue into both evidence members. *Type:* **execution error** — the tier model is right; no member performs the normalisation it assumes.

**4. Hardware and system identity drifts, and no member binds a measurand to a device.**
*Where:* `05`/`19` §9 (HackRF One, FM 88–108 MHz), `11` (HackRF One, campaign monitoring), `09` (PlutoSky R2, AD9361/AD9363), `14` (B200/B210, "RX input power: **-15 dBm max**", "RX gain 0–76 dB", "Analog bandwidth 200 kHz – 56 MHz"). Also four regulatory objects: occupancy (`05`), design (`19` §9), embedded LTE compliance (`19` §10), human exposure (`14`).
*What goes wrong:* a `G_RF` grounded under `19` from HackRF numbers cannot be measured under `14`'s B200 procedure, and neither can be checked against `09`'s board, which publishes no equivalent figures. On a request like "design and verify this receiver", the design carries one device's limits and the verification carries another's, and nothing in either document flags the substitution.
*Scope:* group-level. *Type:* **execution error** — a hardware-agnostic method is sound; the texts never attach a device identity to a quantity.

**5. Every hand-off is unwritten, and the trip exists only by inference.**
*Where:* part 2. The single written cross-member edge is `19` P9 → corpus ("stored as T4 evidence"). Every other edge — `06`→`05`, `09`→`19`, `14`→`11`, `19`→`11` — is implied by subject matter. No member names another; the only shared word is "compliance", used in three senses.
*What goes wrong:* nothing makes a step happen. An agent asked to follow the methodology reads `19`, produces a design package, and stops — because no member says a measurement follows, and `14` does not know `19` exists. Conversely `05` can be run forever without `19` ever seeing its requirement IDs.
*Scope:* group-level. *Type:* **execution error** for the edges; the *absence of any sequencing authority* is part of issue 1's concept error.

**6. The backbone hand-off loses the identifier that a traceability claim depends on.**
*Where:* `05` produces `SYS-PSD-001`, `HWC-BUS-001`, `STK-OPS-001`; `19` §6.2's evidence-map record has `name`, `value`, `kind`, `required_tier`, `derivation`, `result_rule`, `support[]`, `depends_on`, `conflicts`, `gate` — and **no field for a requirement or measurand identifier**; `11`'s configuration is `API_URL`, `DEBUG`, `DEVELOPMENT`, interval variables and server-supplied `sample_rate`/`nperseg`/FFT.
*What goes wrong:* a design accepted by `05`'s gate, grounded by `19`'s map, and deployed into `11`'s repo cannot carry the requirement it satisfies or the measurand it serves at any of the three edges. Each document's identifiers die at its own boundary. On a request like "which requirement does this `nperseg` satisfy?", the chain has no answer even when all three documents are open.
*Scope:* group-level — it is the field set of the shared artifact. *Type:* **execution error** (nothing here is unsound in principle; the schema is simply not shared).

**7. A compliance obligation is stated in one member and executed by none.**
*Where:* `11`'s identity line — "managed by the Colombian Spectrum Agency (regulatory body)" — and `19` §8 ("The output feeds engineering and compliance decisions"), against `11`'s actual outputs (`status.py`, PSD dumps, campaign records) and its total absence of the word "compliance". `14` is the only member that produces a compliance-shaped number, and it is a standalone CLI for another radio in another jurisdiction.
*What goes wrong:* the deployed instance exists *because* a regulator needs evidence, and the only member that could turn its output into evidence has no path into it. A monitoring record is therefore indistinguishable from a compliance record, and nothing in the set says which claims the sensor is entitled to make.
*Scope:* group-level. *Type:* **concept error** — the decomposition allocates no member to the obligation it names.

**8. `02.md` is a front door to a different building.**
*Where:* `02`'s four bullets name the genres of `04` ("Prompts and contracts for automated notebook creation") and `05` ("ML notebook audit workflow") without locating either, and never mention SDR.
*What goes wrong:* the set's only README routes a reader into a teaching repository and away from the seven documents that would help. Its fourth bullet is the closest thing the set has to a statement of practice, and it belongs to another project.
*Scope:* group-level (navigation). *Type:* **execution error**.

**9. Unverifiable, and it sits on the backbone.**
`05`'s expectations are ungraded without `g0_validate.py` and the v3 skills; `19`'s gate is ungraded without the Golden Reference. If the validator accepts the placeholder-SyRS arm (issue 2 of the pass-2 report on `05`), then `05` certifies nothing and the `05`→`19` edge carries no evidence at all. *What would settle it:* `g0_validate.py` run on both arms, and a copy of the `[GR]` text. *Type:* **unverifiable.** It does not change the verdict, because issues 2, 4 and 7 are decisive without it.

---

## 5. Concepts and their executions

| Concept | Stated in | Executed in | Concept sound? | Execution sound? | Issues |
|---|---|---|---|---|---|
| Decomposition by kind of claim (method / evidence / test / instance) | Nowhere — inferred from the set | Nowhere | **Yes** — the only coherent reading of the eight | No — no edges, no authority | 1, 5 |
| Tiered evidence T1–T6 | `19` §3.4 | `19` §4.8, §9 | Yes | Partly — scalar test cannot express "T2 + T4" | 2, pass-2 `19`#1 |
| Per-parameter evidence map | `19` §4.8, §6.2 | `19` §6.2 | Yes | Partly — placeholder version, no requirement field | 3, 6 |
| Gate with UPR = 0 (HITL) | `19` §5 P7, §7 | `19` P7 | Yes | No — `faithful` undefined | pass-2 `19`#3 |
| Knowledge layer built once, queries per design | `19` §5 | `19` P0–P3 | **No** — its two hardest inputs belong to the per-query half | No | pass-2 `19`#2 |
| Generate / grade pair (prompt + oracle) | `04`, `05` | `04`, `05` | Yes | No — both members | 5, `04`#1–5, `05`#1–3 |
| Fixture as discovery test (planted traps) | `05` | `05` table | Yes | Partly — oracle keyed to invented IDs | `05`#3 |
| Windows/WSL boundary rule | `06` opening | `06` steps 1–4 | Yes | Mostly | `06`#1–3 |
| Single-axis E_z with declared limitation | `14` §1 | `14` §5, §10 | Yes | No — dominant error outside `U` | `14`#1 |
| Uncertainty budget as an output | `14` §5 | `14` §10 | Yes | No — five terms, one missing | `14`#1, 7 |
| Variant matrix (SKU × RFIC × PA) | `09` | `09` | Yes | Partly — "with hack" | `09`#1 |
| Exclusivity state machine as prose | `11` | `11` | Yes | No mechanism | `11`#1 |
| "Build & verify" | `11` heading | `11` commands | **No** — a repo with no verification cannot have a verify step | No | `11`#1 |
| Compliance-relevant measurand set | **Nowhere** | **Nowhere** | **Absent** — not an unsound idea, a missing one | — | 2, 4, 7 |
| Hardware identity bound to a quantity | Nowhere | Nowhere | **No** — three radios, four regulatory objects | — | 4 |

---

## 6. Verdict

**Redo from defined phases.**

**Reasoning.** All four Redo conditions hold, independently:

- the group purpose is unstated (issue 1) and the members serve four different purposes — teaching notebooks, code generation, requirements engineering, metrology, runtime monitoring, methodology;
- the trip exists only by inference (issue 5), with one written edge in the whole set;
- the decomposition is a concept error for the purpose it is being asked to serve: the measurand set is allocated to no member (issue 2), and the compliance obligation is named but owned by none (issue 7);
- concept errors in several members trace to one missing group-level decision — what the set measures and against what limit. `05`'s oracle is keyed to invented identifiers, `19`'s evidence map has no measurand field, `14`'s budget omits the dominant term, `11`'s outputs have no unit identity: four members, one absent decision.

**Why not Continue.** No issue confined to a member can be resolved without deciding what crosses between members: `05`'s identifier set and `19`'s `parameters[]` cannot both be right, and neither can be fixed from inside its own file (issue 6).

**Why not Split.** Split requires one subgroup to meet the Continue condition. None does, because no subgroup *runs together on part of the job*: SG1 is stylistic, SG2 fails on numbers, SG3 is a single real path but can carry at most one member's idea, SG4 is described in one member and unimplemented in the other. Splitting would preserve four clusters that never operate as clusters.

**Why not Undetermined.** Issue 9 is unverifiable and sits on the backbone, but issues 2, 4 and 7 do not depend on it. The verdict holds under either outcome of the validator.

**What carries forward regardless** (concepts marked sound, wherever they live): the decomposition *by kind of claim* itself (part 1) — it is the right structure for this material even though nothing states it; `19`'s tier vocabulary T1–T6 and the evidence-map idea; `19`'s HITL gate as an idea, with UPR as the quantity; `05`'s planted-trap oracle as a mechanism; `04`'s convention-as-product insight; `14`'s uncertainty-budget-as-output and its declared single-axis scope; `06`'s Windows/WSL boundary rule; `11`'s prohibition style ("this is not a PAIR socket", "no lint commands exist"); `09`'s variant-matrix form.

**What does not carry forward:** `19`'s phase order (knowledge layer before its own inputs); `19`'s scalar tier comparison; `11`'s "Build & verify" heading; `05`'s identifier-keyed oracle *as the grading mechanism*; and the assumption, never stated but governing all eight, that a folder of related documents is a suite.

**The phases as the group currently implements them** (from part 2; this describes what exists, not a proposed plan):

| Phase | Member | Sound? | Affected by |
|---|---|---|---|
| Establish the machine | `06` | Sound concept, execution flawed | `06`#1–3 |
| Generate an artifact | `04` | Concept sound, execution unsound | `04`#1–5 |
| Accept or reject a design | `05` | Concept sound, execution unsound | `05`#1–3, issue 9 |
| Ground a design | `19` P0–P9 | P1, P2, P4, P5 (as retrieval), P6, P9 sound; P0, P3, P7, P8 unsound | issues 3, 6, pass-2 `19`#1–6 |
| Supply hardware evidence | `09` | Sound as a document | `09`#1–2 |
| Measure | `14` | Concept sound, execution unsound | `14`#1–7 |
| Operate | `11` | Concept sound, execution unsound | `11`#1–4, issue 7 |
| Announce | `02` | Not a phase | issue 8 |

---

## 7. Answers to the three questions

**Outside the skill's ceiling.** gDissect_ ends at part 6 and forbids prescriptions ("no fixes, no rewritten steps"). The three questions ask for judgements and, in the third, for remedies. Parts 0–6 are the skill's output; this part is my own analysis of the same evidence, and its recommendations are not something gDissect_ licenses.

### Q1. Is the compliance-relevant measurand set properly specified?

**No. It is not specified at all — and the question's own term does not occur in the material.**

Three findings, in order of weight:

1. **The object does not exist under any name.** "Measurand" appears in none of the eight documents (checked across all eight: zero occurrences). "Compliance" appears once in `05` (a caveat), three times in `14` (a claim of standards-alignment), ten times in `19` (all about the *process* of grounding, never about a quantity) — and **never** in `02`, `04`, `06`, `09` or `11`, including the one document whose stated operator is a regulatory body.

2. **Three quantity vocabularies coexist, and none is the compliance set.** `05` speaks in requirement identifiers (`SYS-PSD-001`, `HWC-BUS-001`, `STK-OPS-001`) — acceptance criteria, not quantities. `19` speaks in design parameters (`Θ = {f_s, N_FFT, G_RF, B, P_FA, detector}`) and says so ("kind: implementation_choice"). `14` speaks in physical quantities (`E_z`, V/m, digital²/Hz, dBµV/m) — the only member that produces something a limit could be compared to. `11` speaks in operational outputs (PSD dumps, status, campaign records) with no unit identity at all. A reader can hold all four open and still not know what the system is supposed to measure.

3. **The one quantity that is properly developed is not properly *bound*.** `14` defines `E_z` end to end — chain, per-bin and in-band forms, 360 s averaging, five-term budget — and then stops one step short of every field that makes a measurand compliance-relevant:

| What a specified measurand needs | Where it stands in the set |
|---|---|
| Quantity and definition | `14` §1/§3, for `E_z` only, single-axis, vertical only |
| Unit and reference (RMS vs peak, per-bin vs integrated, dBµV/m vs V/m) | `14` gives both forms; no detector is ever named |
| Point or region of evaluation | Absent everywhere |
| Averaging time and its source | "6 minutes" asserted for "EN 50413 and ICNIRP" — no edition, no year (`14`#8) |
| Applicable limit, with source, edition and jurisdiction | Absent. `14` cites a European standard and an international guideline; `11`'s operator is Colombian; `05`'s clause numbers are admitted illustrative |
| Measurement uncertainty and its relation to the limit margin | `U = 2u_c` computed, but the dominant term (polarization/orientation) is outside it (`14`#1) |
| Conformity decision rule (guard band, shared risk, simple acceptance) | Absent from all eight |
| Disposition when the instrument cannot measure the measurand | Absent — `14` concedes the limitation in §1 and never carries it into §10's report |

Eight fields, one measurand, two fields satisfied cleanly. That is the whole of the "compliance-relevant measurand set" as it stands.

### Q2. Can these serve as the foundation for developing the SDR-based design methodology?

**As a foundation, no. As a quarry, yes — and three of the eight blocks are load-bearing.**

The distinction is worth being exact about, because "foundation" is a guarantee relation: a foundation is what the next layer is entitled to assume. Test the set against what a design methodology must be able to assume:

| What the next layer must assume | Guaranteed by | State |
|---|---|---|
| A shared vocabulary for what is measured | — | **Absent.** Four vocabularies, no term for the object |
| A measurand set with limits and decision rules | — | **Absent.** Q1 above |
| A rule for what counts as evidence | `19` §3.4 | **Present and sound** — the set's most valuable asset |
| A rule for when evidence is sufficient | `19` §4.8, P7 | **Present, not executable** — `faithful` undefined |
| Version identity for cited sources | `19` P1 | **Intended, unperformed** — no member states a revision |
| A format that survives the hand-offs | — | **Absent.** Issue 6 |
| A tested evaluation discipline | `05` | **Present as a pattern, unusable as written** |
| An instance contract to check designs against | `11` | **Present and unusually good** |
| An environment in which any of it reproduces | `06` | **Present, four execution defects** |
| A metrology chain from samples to a physical quantity | `14` | **Present, seven defects, one of them conceptual** |

Read as a list of assets rather than a foundation: `19` is the only complete methodology skeleton in the set and the only member that *classifies* the others; `14` is the only member that produces a compliance-shaped number and the only worked uncertainty budget; `11` is the only ground truth for what an agent-facing contract has to carry. Those three are why the answer is "not a foundation" rather than "start over from nothing". `04` and `05` contribute reusable *patterns* (a convention-carrying prompt; a planted-trap oracle) rather than reusable content. `09` is one good T2 specimen and three instructive failures. `06` is infrastructure. `02` belongs to another project.

Two qualifications that matter more than the inventory:

- **The methodology 19 describes and the compliance claim 14 supports are not the same object.** `19`'s subject is *design-time parameter grounding*; `14`'s is *field measurement*. Neither member states the relation between a grounded design parameter and a measured quantity, so a methodology built on `19` alone would be able to say "this `f_s` is supported by the datasheet" and never "this receiver's output equals this field strength". The bridge is exactly what a compliance methodology is.
- **If this is the dossier for the neurosymbolic pipeline** (sensing → probabilistic encoder → symbolic constraints → fusion → compliance-aware action; the folder name and the thesis context suggest it, and I mark this as inference about context rather than about the text), then the measurand set is not one input among several — it is the vocabulary the symbolic-constraint layer consumes. A constraint can only be written over a quantity that has an identity, a unit, an averaging window and a limit. The set currently supplies the sensing and the encoding (`14`, `11`) and neither the identity nor the limit, which is why the constraint layer would have nothing to be a constraint *about*.

So: **yes as material for a methodology, no as its foundation**, and the difference is entirely the measurand set plus the identifier format. Both are additions, not rewrites — which is why the verdict above is "redo from defined phases" rather than "discard".

### Q3. Is any information missing from the compliance-relevant measurands? If so, how to address the gaps.

**Most of the information is present but unassembled; five fields are genuinely missing.** The distinction decides the remedy: unassembled content is found by reading the eight documents against each other; missing content has to be sourced from outside the set.

**Step 1 — What is unassembled.** The set already contains enough raw material for a structured measurand set; it has simply never been collected under one name, and nothing distinguishes the three kinds. Sorting by function, using only what the eight documents already contain:

*Class A — compliance measurands (a limit exists that the quantity is compared against).*
- **A1. Electric field strength, `E_z`, RMS, 6-minute average, V/m, at a stated point.** Source: `14` §1–§4. Limit: ICNIRP reference level — **edition missing**. This is the set's only Class A member, and it is single-axis by design.

*Class B — supporting measurands (they enter A1's uncertainty budget, and are compliance-relevant only through it).*
- **B1. Receiver noise floor / sensitivity** — `14` §2.D, §7.3 (`noise_floor.npy`).
- **B2. LO-offset spur level and exclusion width** — `14` §2.B; `05`'s `SYS-PSD-002` (DC spike at 98.0 MHz masking ±19.5 kHz).
- **B3. Passband edge attenuation** — `05`'s `SYS-ACQ-001` (driver default filter ≈ 0.75·f_s cutting the band edges).
- **B4. Full-scale reference / dBFS normalisation** — `05`'s `SYS-PSD-001` (0.1-amplitude tone → −20 ± 0.5 dBFS); `14` §2.A uses digital power without defining full scale.
- **B5. Gain linearity and compression point** — `14` §7.2 (±0.5 dB linearity check); `09` publishes no equivalent.
- **B6. Frequency accuracy and reference lock** — `09` (10 MHz reference, 40 MHz external, no stability figure); `14` §8.1 (`lo_locked` poll).
- **B7. Antenna factor and VSWR** — `14` §2.E, §2.F (LCANOM1075, 6.5 dBi, VSWR ≤ 2.0).
- **B8. Cable loss and preamplifier gain** — `14` §2.G.

*Class C — data-quality measurands (their failure invalidates a run; they do not change the reading's magnitude).*
- **C1. Overflow / dropped-block count** — `14` §8.2 (`overflow_count`); `05`'s `STK-OPS-001`.
- **C2. Sustained throughput against the interface ceiling** — `05`'s `HWC-BUS-001` ("20 MS/s is the USB 2.0 sustained ceiling"); `09` lists 56 MHz beside USB 2.0.
- **C3. Timestamp accuracy and time base** — `11` ("Colombia time (UTC-5), applied as a manual offset").
- **C4. Averaging coverage** — `14` §4 (N blocks over T_avg = 360 s); requirement that blocks be equal length is unstated.

This sort is the single most useful thing the set can produce without new information, because each class has a different consequence: a Class A failure is a wrong verdict, a Class B failure is a wider `U`, a Class C failure is an inadmissible run. Today all nineteen quantities are written in the same register.

**Step 2 — What is genuinely missing.** Five fields, none of which can be recovered from the eight documents:

- **M1. The limit value, with edition and jurisdiction.** Nothing in the set states a numeric exposure or emission limit; `14` names two documents without editions, `05` disclaims its clause numbers, `19` requires `version(S_j) ⊨ target` including jurisdiction and has no instance of it.
- **M2. The conformity decision rule.** No member says how `E_z ± U` is compared to a limit — simple acceptance, guard band, or shared risk — so even a perfect `14` measurement yields no verdict. Note that `19`'s gate is *evidence sufficiency*, not conformity; they are different decisions and the set conflates them by having only the first.
- **M3. The observation point and the orientation protocol.** `14` measures at a point it never defines and in one polarization it assumes rather than establishes. There is no rule for where the sensor sits, at what height, or how many orientations constitute a measurement.
- **M4. The measurand → requirement → design-parameter trace.** `05` has identifiers, `19` has parameters, `14` has quantities, `11` has configuration keys, and no field in any schema joins them (issue 6). This is the field that turns four lists into one set.
- **M5. Ownership, version and change control of the set itself.** "Authoritative" is a procedural property: one owner, one version, one change record. `19` supplies the mechanism for documents (`corpus_manifest.yaml`: `id`, `tier`, `version`, `supersedes`) and applies it to sources, never to measurands.

**Step 3 — How to close them inside the existing workflow.** No new phase, no new tool: each gap maps onto an artifact a member already produces.

1. **Put the set where the workflow already opens.** `19`'s P0 emits `knowledge_requirements.md` with Θ and a tier τ_j per parameter. The measurand set belongs in that same artifact, under the same discipline: every measurand gets an identifier, a class (A/B/C), a definition, a unit, an averaging window, an observation point, a limit reference *or* the budget term it enters, a disposition when unmeasurable, and — for Class A — the decision rule. P0's exit criterion ("Every parameter has a tier requirement and a target version") becomes two criteria, and no phase is added.
2. **Reuse the manifest for the normative binding.** `corpus_manifest.yaml` already carries `id`, `tier`, `version`, `licence`, `supersedes`. M1 and M5 are manifest entries for the limit sources, not new fields invented elsewhere: a limit is a T1 source with an edition, a jurisdiction and a supersession chain. This also repairs issue 3, since the same entry forces the version identity that `09` and `14` omit.
3. **Reuse `05`'s fixture form for validation.** Every Class A measurand should have one planted trap and one deterministic check, in `05`'s style — the set already demonstrates the pattern three times (`SYS-PSD-001` for B4, `SYS-PSD-002` for B2, `SYS-ACQ-001` for B3). A measurand set without a trap per Class A entry is untested in exactly the way `05` exists to prevent.
4. **Complete the budget before it is published.** `14` §5's five terms are the template for Class B's acceptance consequence; M3 (orientation) and any detector choice must appear as terms, otherwise `U` certifies a quantity it does not cover. The rule that follows is not new: a Class A measurand may be reported only when every Class B term is either quantified or declared out of scope.
5. **Carry the set into the instance.** `11` already mandates `atomic_write_bytes` for file writes and a single conventions section; a versioned measurand register is one more file under the same rule, and `11`'s status reporter is where Class C's counters (C1 overflow, C2 throughput, C3 time base, C4 coverage) must be emitted with the record rather than logged separately.
6. **Make the trace a schema field, not a document.** Issue 6 is closed by one addition to `19` §6.2's record — an identifier field for the requirement and the measurand each parameter serves — and by requiring the same identifier in `05`'s expected design and in `11`'s configuration comments. That is the only change in the set that touches three members at once, and it is a field, not a rewrite.

**What "authoritative" will then mean, concretely:** one file, one owner, one version, and a rule for admission — a quantity enters as Class A only if a limit exists in a named jurisdiction with a named edition and a decision rule; as Class B only if it is a named term in a Class A budget; as Class C only if its failure invalidates a run. Everything in the set that cannot meet one of those three tests is a design parameter (`19`'s Θ) or an acceptance criterion (`05`'s identifiers) and should be called that, because those are the two vocabularies currently doing the measurand set's job.

---

## Appendix A — Interface blocks

Verbatim, per gDissect_ Phase 1/2. No paraphrase. Where a member states none of an item, that is recorded as "not stated".

### `02.md`
- **Trigger description:** none — no frontmatter, no invocation. Opening: "**Syntropy** refers to the tendency to create order from chaos — the opposite of entropy."
- **Stated inputs:** none.
- **Stated outputs:** none (no file, path, or format is named).
- **Mentions of other members:** none. Names adjacent technologies: "GNU Radio integration", "NBQA linting pipeline and ML notebook audit workflow", "Prompts and contracts for automated notebook creation".

### `04.md`
- **Trigger description:** "# Prompt: Pseudocode → Code (IIR Filter)"; "## Skill to Use — Load the `pseudocode-specific` skill first, then follow its activation contract."
- **Stated inputs:** "Topic: IIR filter applied to IQ dummy signal"; "Skill: `pseudocode-specific` (from `.agents/skills/pseudocode-specific/SKILL.md`)".
- **Stated outputs:** "1. Pseudocode block following conventions 2. Python/NumPy translation with `scipy.signal` 3. Validation that power changes after filtering". No file name, no path, no schema.
- **Mentions of other members:** `pseudocode-specific` only; `scipy.signal` as a library.

### `05.md`
- **Trigger description:** "# Test inputs — Real-Time FM Spectrogram (HackRF One)"; "Test case for the v3 chat-only skills: a live waterfall of the 88–108 MHz FM band from a HackRF One, in Python with GNU Radio 3.10 or libhackrf."
- **Stated inputs:** the file/stage table — "`build_package.md` | `S0-1`"; "`G0_StRS.md` + `G0_SyRS.md` | `S0-2`"; "`G0_StRS.md` + `G0_SyRS.md` + G0 Record | `S1-1`".
- **Stated outputs:** "A StRS/SyRS pair equivalent to the two files below (Part A → StRS, Part B technical annex → SyRS; without Part B → SyRS placeholders → G0 FAIL)"; "`G0 GATE VERDICT: PASS` (the deterministic `g0_validate.py` gives 0 errors, 0 warnings on both + G0-X)"; "Layered design: HAL for the HackRF, DSP modules (conversion, PSD, DC fix, axis), waterfall buffer/view, gain control".
- **Mentions of other members:** none by name. Names the chain: "v3 chat-only skills", stages `S0-1`/`S0-2`/`S1-1`, gates `G0`/`G1`/`G2.1`/`G2.2`, `g0_validate.py`, `G0-X`, `SX-1`, `RFD-001`.

### `06.md`
- **Trigger description:** none — no frontmatter. "This guide covers how to pass USB SDR devices (HackRF, USRP, RTL-SDR) from Windows into a WSL2 Linux distribution using **usbipd-win**."
- **Stated inputs:** "Windows 10 (21H2+) or Windows 11"; "WSL2 with a Linux distribution installed (Ubuntu 22.04+ recommended)"; "Administrator access on Windows"; a plugged-in device.
- **Stated outputs:** none as a file. End state: "`usbipd attach --wsl --busid <BUSID>`" followed by "`lsusb`" and the vendor tool succeeding.
- **Mentions of other members:** `02-debian-setup.md`, `03-arch-setup.md`, `04-fedora-setup.md` — all absent from this collection.

### `09.md`
- **Trigger description:** none — no frontmatter; product-sheet opening. "The PlutoSky R2 is a high-performance Software Defined Radio (SDR) based on the ADALM-Pluto architecture."
- **Stated inputs:** none.
- **Stated outputs:** none. Delivers four "SKU Code" values (`PLUTOSKY-R2-9361-NOPA`, `-9363-NOPA`, `-9361-PA`, `-9363-PA`).
- **Mentions of other members:** none.

### `11.md`
- **Trigger description:** none in the file; the file's own identity is the trigger. "# AGENTS.md — SDR Spectrum Monitoring Sensor"; "Hybrid **C (data plane) + Python 3.11+ (control plane)** sensor for a HackRF One on a Raspberry Pi 5, managed by the Colombian Spectrum Agency (regulatory body)."
- **Stated inputs:** the repository; `.env`; "`API_URL` defaults to `https://rsm.ane.gov.co:12443/api/sensor` (read from `.env`)"; server-supplied `sample_rate`, `nperseg`, FFT resolution.
- **Stated outputs:** none as a deliverable; constrains existing artifacts — `Logs/install_YYYYMMDD_HHMMSS.log`, `venv/.requirements.sha256`, `/dev/shm/persistent.json`, `ipc:///tmp/rf_engine`, `daemons/` (generated, not committed).
- **Mentions of other members:** none. Names `context/AI_RULES.md`, `context/issues-campaign-19may26.md`, `context/copilot-instructions.md`, `context/OPTIMIZATION_ROADMAP.md` — all absent.

### `14.md`
- **Trigger description:** none — no frontmatter. "To measure electric field strength ($E$, in $\text{V/m}$) using Software Defined Radio (SDR) platforms like Ettus USRPs and the UHD API, you cannot rely on digital IQ samples alone."
- **Stated inputs:** a "fixed-orientation antenna"; a B200/B210 via UHD (`rx_streamer->recv(...)`); a calibrated signal generator and 50 Ω load for calibration; "LCANOM1075 (6.5 dBi)" with "VSWR $\leq$ 2.0".
- **Stated outputs:** "Report measurement as: $E_z \pm U$ dB"; `noise_floor.npy`; `points.json`; and the commands "`calibrate --known-power-dbm -40`", "`calibrate-multi --cal-file points.json`", "`noise-floor --output noise_floor.npy`", "`measure`", "`measure-psd`".
- **Mentions of other members:** none. Names `EN 50413`, `ICNIRP`, UHD, `scipy.signal.welch`.

### `19.md`
- **Trigger description:** none — no frontmatter. Document table: "**Document** | Methodology specification for methodology M2 of the AI-Assisted SDR Design taxonomy"; "**Audience** | SDR, DSP and RF engineers; researchers building evidence-grounded AI design workflows".
- **Stated inputs:** "**Baseline** | Golden Reference (GR): \"Methodologies for AI-Assisted SDR Design\" (text supplied by the requester)"; "**Evidence** | External literature accessed 27 September 2026; full list in Section 14".
- **Stated outputs:** the §6.1 tree — `knowledge_requirements.md`, `corpus_manifest.yaml`, `corpus/T1_normative/` … `T5_reference/`, `index/chunking.yaml`, `index/bm25/`, `index/dense/`, `retrieval/pipeline.py`, `retrieval/regression_set.jsonl`, `designs/fm_sensing_v2/{design.md, parameters.yaml, evidence_map.json, gate_report.md}`, `reports/retrieval_eval_2026-09.md`; plus the §6.2 `evidence_map.json` schema and §6.3 manifest-entry schema.
- **Mentions of other members:** none. Names methodologies `M1`, `M3`, `M4`, `M5`, `M6`, `M7`, `M8` and "step 2 of the integrated framework"; tools `FAISS`, Telco-RAG, RAGAS, ARES, SigMF.
