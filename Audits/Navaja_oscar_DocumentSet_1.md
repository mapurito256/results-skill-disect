# Navaja_ — second pass, eight documents from `Downloads\oscar`

Per-document: **Concept** (brief), **the trip**, **Issues**, and — now first-class — **Relationship to the other seven**, stated file by file rather than aggregated. Relationship vocabulary is fixed in §9.1 so the statements compare.

**What this supersedes:** the issue lists of `Navaja_oscar_DocumentSet.md`. Four findings change on a slower read, three consolidate, three are new, and one is withdrawn. That list comes first, because a second pass that only restates the first is worthless.

---

## 0. What the second read changed

| # | Pass 1 said | Pass 2 says | Why |
|---|---|---|---|
| 1 | `02.md`: the "syntropy = opposite of entropy" gloss is a **concept error** | **Withdrawn as an issue.** Noted, not charged | Navaja_'s rule: style is a problem only if it causes a wrong action. A README gloss causes none. Pass 1 justified it with a speculative reader ("will be quoted in a thesis"), which is not evidence. |
| 2 | `02.md`: three separate execution errors | **Two.** No role→artifact mapping; no entry point *and* no dependencies, as one finding | Items 2 and 3 of pass 1 are the same defect seen from two ends: the file names components and locates none of them. |
| 3 | `05.md`: the **FAIL arm** of row 1 has no discriminating criterion | **Both arms are ungraded.** The PASS arm asks for a pair "equivalent to the two files below" and never says what equivalence means | The re-read caught "equivalent to" on the pass side. This is the sharper form: the fixture's only machine-checkable row is row 2, which grades the validator, not the flow. |
| 4 | `06.md`: `MODE="0666"` is an execution error | **Moved out of the issues** to a consequence note; and a new, better finding replaces it — the version-matching *mechanism* is wrong for its stated goal | The runbook's declared job is attach-and-verify; hardening is outside it. But `linux-tools-generic` cannot deliver the kernel match that `update-alternatives` exists to achieve. |
| 5 | `11.md`: item 1 (reboot command) and item 2 (unenforceable constraints) were two issues, one of them a **concept error** | **One issue**, an execution error, located at the heading "Build & verify" | Asking an `AGENTS.md` to enforce is category confusion on my part — it is not a CI system. What it *does* claim is a section called "Build & verify", and that heading is the defect. |
| 6 | `19.md`: the regression set is a P3 precondition and a P9 product (execution error) | **One concept error with two instances**: the knowledge layer (P0–P3) is built once per project but its two hardest inputs — Θ and the regression set — belong to the per-question half | The phase split is stated explicitly ("once per project" vs "per design question"), so the contradiction is in the time structure, not in one phase's wording. |
| 7 | — | **New, `14.md`:** the calibration artifacts cannot represent the constraint the procedure states. `K_cal` is "valid ONLY for that frequency and gain"; the stored multi-point table is `[{freq_hz, k_cal_db}, ...]` with no gain field | Same file, §7.1 vs §7.2, six lines apart. |
| 8 | — | **New, `19.md`:** the RAG-Token derivation is a non sequitur | §4.1 claims per-token marginalisation "motivates per-parameter retrieval". It does not: same top-k, different marginalisation target. |
| 9 | — | **New, `06.md`:** "Reconnecting after reboot" covers only a WSL restart | Heading says reboot, body says "USB devices detach when WSL restarts"; a Windows reboot detaches too and needs `--auto-attach`. |
| 10 | `04.md`: the arrow convention is broken by the example (one instance) | Strengthened: the four-line `DesignButterworthIIR` breaks it three ways — arrow with no target, one arrow for a two-value return, and a tuple `RETURN` syntax the convention never defines | Read together rather than line by line. |

Unchanged, because the re-read confirmed them: `04`'s cutoff-only-in-the-example and its 2× unit ambiguity; `05`'s `G0-X` and its ID-independence problem; `09`'s "with hack", its connectorless 10 MHz input, and its USB-vs-56 MHz ceiling; `11`'s two absolute file-writing rules, its manual UTC-5 offset, and its live production default; `14`'s polarization term outside `U`, its overflow-discard bias, its negative-after-subtraction case, its `freqs` ordering, and its fixed exclusion constants; `19`'s scalar tier test, its undefined `faithful`, its placeholder manifest version, its P5/P7 mismatch, and its missing P8 schema.

---

## 1. `02.md` — GCPDS-Syntropy

**Type:** repository README. *Non-target* — read, not executed; the trip is the reader's.

**Concept, briefly.** The front door of a teaching-and-research repository from the *Grupo de Control y Procesamiento Digital de Señales* at Universidad Nacional de Colombia. Two moves: gloss the name (Syntropy = order from chaos; GCPDS = the group), then inventory four component classes — study notebooks on IQ signals and NumPy, IIR filter exercises written in parallel by several students, a QA layer (NBQA linting plus an "ML notebook audit workflow"), and "prompts and contracts for automated notebook creation". Its stated purpose is double and explicit: "The repository serves as both a teaching tool and a research platform for exploring how AI agents can assist in generating educational materials." The trick is that the name carries the thesis, so the README need not argue for the repo's coherence. Expects nothing; promises orientation only.

**The trip.** (1) Read the name section — establishes framing and credential. (2) Read the four bullets — the only navigation on offer. (3) Read the closing double claim — the sentence the reader leaves with. (4) Stop: nothing to install, open, or run.

**Issues.**

1. **No mapping from role to artifact.** *Where:* the closing claim, against a four-bullet inventory. *What goes wrong:* nothing says which bullet is the research platform, what was generated, by what, or with what result — so the platform claim cannot be checked and reads as aspiration. *Execution error.*
2. **Components named, none located.** *Where:* "IIR filter exercises: Parallel implementations by multiple students", "Quality assurance: NBQA linting pipeline…", "Agent-driven generation: Prompts and contracts…". *What goes wrong:* no paths, no tree, no setup, no per-notebook index, and no statement that GNU Radio, Jupyter and Python are required. A learner has no first notebook; an agent has no pattern to imitate; a reader on a clean machine discovers the dependency at first execution. *Execution error.*

*(Not charged:* the syntropy gloss — see §0.1.) The reader wants a finding aid, and the file is an inventory of components. That is the cataloguing problem, not a writing problem.

**Relationship to the other seven.**

- → **`04.md`**: *contains the genre.* Its fourth bullet, "Prompts and contracts for automated notebook creation", is exactly what `04.md` is — a prompt with a named skill and an expected output. 02 is the only file that names the practice 04 exemplifies.
- → **`05.md`**: *contains the genre.* Its third bullet, "ML notebook audit workflow", is the evaluate-an-artifact practice that `05.md` performs on a different artifact class.
- ↔ **`04.md`, `05.md`**: *stands in for their missing context.* Both reference repo-relative artifacts (`02`'s `.agents/skills/…`, `05`'s `build_package.md`) that this collection does not contain; 02 is the nearest thing to the repo those paths belong to, and it does not supply them either.
- ⇢ **`06.md`**: *collides.* 06 links to `02-debian-setup.md`, so "02" names two different documents in one folder.
- ⊘ **`09`, `11`, `14`, `19`**: *no relation beyond subject matter.* 02 never mentions SDR, spectrum, E-field or RAG.

---

## 2. `04.md` — Prompt: Pseudocode → Code (IIR Filter)

**Type:** task prompt wrapping a named skill. *Skill plumbing, input side.*

**Concept, briefly.** One-task prompt that hands a coding agent a concrete DSP job plus a house notation and asks for two deliverables. The job: synthetic IQ with `X.shape == (N, 2, L)`, `SEED=42`, a 2nd-order Butterworth low-pass along axis 2 (time), before/after power comparison. The notation: `←` for assignment, `=` for comparison, every block closed (`END FOR`, `END IF`, `END FUNCTION`), PascalCase algorithms, camelCase variables. Output promised: pseudocode block, Python/NumPy translation with `scipy.signal`, "Validation that power changes after filtering". The trick is real — the convention is the product, and the DSP job is the vehicle that makes the convention demonstrable rather than asserted.

**The trip.** (1) Read the header: topic, skill `pseudocode-specific`, path `.agents/skills/pseudocode-specific/SKILL.md`. (2) "Load the `pseudocode-specific` skill first, then follow its activation contract" — a hand-off whose interior is not in this file. (3) Read the prompt block: task, four requirements, four convention rules, "Then translate the pseudocode to Python/NumPy code". (4) Read "Example Pseudocode Structure": three functions plus a `--- Main ---` block fixing `N=5, L=1000, seed=42, cutoff=0.1, sample_rate=1.0, order=2`. (5) Emit, translate, validate.

**Issues.**

1. **The cutoff exists only inside the example.** *Where:* the Requirements list fixes shape, seed, filter family, order and axis — and no corner frequency. The only number is in the illustrative `Main`. *What goes wrong:* the deliverable's central parameter is unspecified, so an agent may take `cutoff=0.1` as normative or as an illustration; two runs return filters differing by an arbitrary factor, and the "power changed" check then passes or fails on that choice. *Execution error.*
2. **Units ambiguous by exactly 2×.** *Where:* `DesignButterworthIIR(cutoff=0.1, sample_rate=1.0, order=2)` with `← compute filter coefficients` hiding the normalisation. *What goes wrong:* `scipy.signal.butter` wants `Wn` normalised to Nyquist, and the file never says where the division happens. Reading A: `Wn = 0.1`, corner at 0.05 cycles/sample. Reading B: `Wn = cutoff/(sample_rate/2) = 0.2`, corner at 0.1. The trip assumed B, since `sample_rate` is otherwise unused; neither is stated. Both outputs are plausible and self-consistent. *Execution error.*
3. **The convention is broken three ways in four lines.** *Where:* `DECLARE b AS ARRAY` / `DECLARE a AS ARRAY` / `← compute filter coefficients` / `RETURN (b, a)`. *What goes wrong:* an assignment arrow with no target teaches that `←` also means "do this step"; a single arrow for a two-value return cannot be expressed in the notation; and `RETURN (b, a)` uses a tuple syntax the four rules never define. A convention check can pass while the pseudocode contains an unassigned operation and an undeclared construct. *Execution error.*
4. **The pseudocode already is the Python.** *Where:* `← scipy.signal.lfilter(b, a, signal, axis=2)` inside a function whose purpose is language-neutral pseudocode. *What goes wrong:* the only non-trivial step is a library call, so "translation" is transcription and the algorithm is never written at any abstraction level. Deliverables 1 and 2 collapse and nothing in the output reveals it. *Execution error.*
5. **Deliverable 3 has no criterion.** *Where:* "Validation that power changes after filtering". *What goes wrong:* no direction, no magnitude, no tolerance, and `GenerateSyntheticIQ` is undefined — so a narrowband in-band tone yields a change of order 10⁻³ and "fails" a correct implementation, while broadband noise yields a large change for any filter at all. *Execution error.*
6. **The hand-off is unreadable.** *Where:* the skill path and "its activation contract". *What goes wrong:* repo-relative path, no repo; if that skill restates the conventions differently, the two artifacts contradict each other and the agent has no tie-break. *Unverifiable* — the skill file was not supplied.

The parameter-in-the-example pattern (items 1–2) is what happens when the first place an author must choose a number is the example; items 3–4 are the level-of-abstraction boundary that literate programming exists to keep separable.

**Relationship to the other seven.**

- ↔ **`05.md`**: *twin, opposite polarity.* 04 generates an artifact (prompt → pseudocode/Python); 05 grades one (fixture → verdict). Same house style — named requirements, explicit expected output — and neither ships the skill it depends on. Together they are the set's only complete generate/grade pair.
- → **`02.md`**: *an instance of its fourth bullet* ("prompts and contracts for automated notebook creation").
- → **`19.md`**: *precursor of §9's chain and outside M2's scope.* 04's job — power before/after filtering over `(N, 2, L)` — is the arithmetic core of 19 §9's `f_s`/`N_FFT` rows and of 14 §2.A. But 19 states that "M2 does not verify designs empirically"; the actual filtering 04 asks for is M6/M7 work, so 04 sits downstream of 19's methodology, not inside it.
- ⊘ **`06`, `09`, `11`**: *no direct relation.* 04 never mentions a device, and 11's repo has no notebooks.
- ⇢ **`06.md`**: *collides.* 06 links to `04-fedora-setup.md`.

**Position in the stack:** the specimen of the generation practice — what a task prompt looks like when a house notation is enforced.

---

## 3. `05.md` — Test inputs, Real-Time FM Spectrogram (HackRF One)

**Type:** test fixture / ground truth for a skill chain. *Skill plumbing, output side — an oracle.*

**Concept, briefly.** A fixture for a "v3 chat-only" systems-engineering chain, built on a live 88–108 MHz FM waterfall from a HackRF One in GNU Radio 3.10 or libhackrf. It states file → stage → expected result: `build_package.md` → `S0-1` must yield a StRS/SyRS pair and must fail G0 if the technical annex is missing; `G0_StRS.md` + `G0_SyRS.md` → `S0-2` must produce `G0 GATE VERDICT: PASS` from `g0_validate.py` at 0 errors / 0 warnings; the pair plus the G0 record → `S1-1` must produce a layered design. It does not grade prose; it plants four traps with named expected handling — DC spike at 98.0 MHz masking ±19.5 kHz (`SYS-PSD-002`), driver default baseband filter at ≈0.75·f_s cutting band edges (`SYS-ACQ-001`), the 20 MS/s USB 2.0 ceiling (`HWC-BUS-001`, PRELIMINARY), and dBFS normalisation (`SYS-PSD-001`) — and its hardest row makes two requirements jointly unsatisfiable, forcing an `SX-1` RFD with options A–D.

**The trip.** (1) Row 1: `build_package.md` → `S0-1`, both arms (with Part B → pair; without → placeholders → G0 FAIL). (2) Row 2: `S0-2` on the pair; check the literal verdict string backed by the script. (3) Row 3: pair + G0 record → `S1-1`; inspect for the five named layers. (4) Across rows 2–4 the flow must surface the four pressure points and, at `G2.2`, refuse to produce a design. (5) End: the caveat concedes the values are "as commonly cited" and that clause numbers are "illustrative".

**Issues.**

1. **`G0-X` is never defined.** *Where:* "`g0_validate.py` gives 0 errors, 0 warnings on both + G0-X", while that row's file column lists only the two documents. *What goes wrong:* the headline PASS condition includes a third artifact named nowhere else — not in the file table, not in row 3, not in the caveats — so the PASS cannot be reproduced. *Execution error.*
2. **Both arms of row 1 are ungraded.** *Where:* "A StRS/SyRS pair equivalent to the two files below" (pass arm) and "without Part B → SyRS placeholders → G0 FAIL" (fail arm). *What goes wrong:* "equivalent to" has no criterion — same IDs? same clause set? same allocation? — and the FAIL arm never says what produces the FAIL, so a placeholder-filled SyRS that returns 0 errors passes the same gate row 2 certifies. Neither arm can be scored without a human reading prose, which is what row 2 exists to avoid. *Execution error.*
3. **The oracle is keyed to identifiers and architectures the flow invents.** *Where:* the `Where` column (`S1 / G1`, `S1 / G2.2`) and IDs (`SYS-PSD-002`, `HWC-BUS-001`, `STK-OPS-001`, `STK-SPEC-001`); row 3's expected "Layered design: HAL for the HackRF, DSP modules (conversion, PSD, DC fix, axis), waterfall buffer/view, gain control". *What goes wrong:* two grading modes are mixed. The pressure points are fact-checkable; the layer list is a decomposition where several correct answers exist, so a well-layered design that partitions PSD and axis differently "fails". And since the fixture supplies no IDs, a correct flow that numbers its stack requirements `STK-001`/`STK-002` satisfies every trap and matches no expected string. *Execution error* — the fixture's structural weakness, not a slip.
4. **Admittedly unreliable facts, in an oracle that rewards citing them.** *Where:* the caveat, "Clause numbers (e.g. ITU-R BS.450-4 'Annex 1') are illustrative… check them against the official texts". *What goes wrong:* `G2.2` requires the flow to trace coverage to a band plan and an emission limit. A flow that retrieves the real BS.450-4, finds no such annex and corrects the citation does the better job and departs from the expected result; a flow that copies the illustrative clause passes. *Concept error* — planting a wrong citation only tests anything if the expected result says a correction is a pass, and nothing does.
5. **The pipeline is unnamed.** *Where:* "the v3 chat-only skills", stages `S0-1`/`S0-2`/`S1-1`, gates `G0`/`G1`/`G2.1`/`G2.2`, artifact `SX-1`. *What goes wrong:* no skill name, path or version, so the fixture cannot be run by anyone outside the chain or re-run against a later version to attribute a regression. *Unverifiable* — the v3 definitions were not supplied.

Test-oracle independence is the discipline here: an oracle sharing vocabulary with the system under test cannot distinguish "the system agreed with me" from "the system did what I meant".

**Relationship to the other seven.**

- ↔ **`19.md`**: *the executable counterpart of §9, on a different object.* Same device (HackRF One), same band (88–108 MHz), same parameter vector (`f_s`, `N_FFT`, `G_RF`, `B`, `P_FA`, detector), same pressure point. But 05 grades a *flow* against expected identifiers while 19 grades a *design* against an evidence map — oracle and acceptance criterion for one engineering judgment.
- → **`19.md`**: *the concrete form of its gate cases.* `SYS-ACQ-001` (driver filter cutting band edges) is a T2-datasheet claim that P5 must retrieve and P7 must catch; `SYS-PSD-002` (DC spike masking 19.5 kHz) is a T4-measurement claim. The fixture is 19's P7 checklist applied to a real radio.
- → **`09.md`**: *supplies the number 09 omits.* `HWC-BUS-001`, "20 MS/s is the USB 2.0 sustained ceiling", is exactly what 09's 56 MHz-beside-USB-2.0 table fails to state; and 05's `G2.2` option D ("host with another USB controller") is the design-space answer to 09's PL-side Ethernet.
- ← **`06.md`**: *presupposes its environment.* "GNU Radio 3.10 or libhackrf" on a live waterfall assumes exactly the arrangement 06 builds, including its rule against installing GNU Radio on Windows.
- → **`04.md`**: *twin* (see 04's statement).
- ⊘ **`11.md`, `14.md`**: *no relation.* 11 is a deployed sensor with its own chain; 14 is metrology. Neither shares 05's stage vocabulary.

**Position in the stack:** the set's evaluative instrument — the only file that states what "wrong" looks like.

---

## 4. `06.md` — WSL + USBIPD Setup for SDR

**Type:** operational runbook. *Non-target* — the trip is literal.

**Concept, briefly.** The environment contract for running the set's SDR work on Windows: pass USB SDRs (HackRF, USRP, RTL-SDR) into WSL2 with `usbipd-win`, under a hard rule stated in the first paragraph — "All work happens inside WSL. Do not install GNU Radio or SDR tools on Windows." The trick is the boundary: Windows owns only the USB endpoint (`winget install usbipd`, `list`/`bind`/`attach`), and inside WSL the device is indistinguishable from local, so no Windows-vs-Linux driver skew ever arises. Prerequisites stated as facts (Win 10 21H2+/11, WSL2, Ubuntu 22.04+, admin).

**The trip.** (1) `winget install usbipd`; restart the terminal. (2) Inside WSL, `apt install linux-tools-generic hwdata`, then repoint `/usr/local/bin/usbip` at the kernel-matched binary by hand. (3) Elevated PowerShell: `usbipd list`, find the bus ID, `bind` once, `attach --wsl`. (4) Verify: `lsusb`, *then* the vendor tool (`hackrf_info`, `uhd_find_devices`, `rtl_test`) — a device visible to one and not the other is a udev problem, not an attach problem. (5) Install SDR tools per distro, delegated out. (6) Re-attach after a restart. (7) Branches: not in `lsusb` → check WSL2, re-attach elevated; permission denied → `99-sdr.rules` with `MODE="0666"`; GUI → X server or WSLg, then `gnuradio-companion`.

**Issues.**

1. **The version-matching mechanism cannot match the version.** *Where:* "`sudo apt install linux-tools-generic hwdata`" followed by `sudo update-alternatives --install /usr/local/bin/usbip usbip /usr/lib/linux-tools/*-generic/usbip 20`. *What goes wrong:* the purpose of that step is to bind `usbip` to the *running* kernel's build, and `linux-tools-generic` is a metapackage that pulls the newest generic tools, not `linux-tools-$(uname -r)`. So the step can succeed and still leave a client newer or older than the kernel module it talks to — the protocol mismatch it exists to prevent. Independently, the glob is expanded before `sudo` runs: two installed toolchains turn the path into several arguments and `update-alternatives` rejects the line; no match passes the literal asterisk. *Execution error*, two failure modes from one line.
2. **The GUI branch omits the step that makes it work.** *Where:* "Install an X server on Windows (e.g., VcXsrv, X410) or use WSLg (Windows 11)", then `gnuradio-companion`. *What goes wrong:* with VcXsrv or X410 the WSL side still needs `DISPLAY` exported and the server set to accept WSL clients; without it the launch fails with "cannot open display", and the guide presents installation as the whole requirement so the operator has no reason to look further. *Execution error.*
3. **"After reboot" covers one of two reboots.** *Where:* section "## Reconnecting after reboot", body "USB devices detach when WSL restarts." *What goes wrong:* `bind` persists across a Windows reboot but `attach` does not, so the heading's case (host reboot) is the one the body does not address; the fix the operator needs there is `--auto-attach`, which the file never mentions. Someone following the body re-attaches and it works — after a Windows reboot they re-attach and it also works, so the omission is invisible until they script it. *Execution error.*
4. **Delegated links resolve to the wrong documents in this folder.** *Where:* "(02-debian-setup.md)", "(03-arch-setup.md)", "(04-fedora-setup.md)". *What goes wrong:* the files are absent, and the same numbers name a README and a pseudocode prompt in this collection. The step that actually installs GNU Radio resolves to nothing while two decoys resolve to something. *Execution error.*

*Consequence noted, not charged:* `MODE="0666"` on `1d50:6089` makes a transmit-capable radio world-writable. Outside this runbook's declared job, so it is not an issue against its purpose — but on a machine hosting the regulated work in this dossier it is the wrong default, and udev group rules are the field's answer.

**Relationship to the other seven.**

- → **`05.md`**: *is its precondition.* "GNU Radio 3.10 or libhackrf" on a live waterfall is the environment 06 builds; without 06 there is no row 1 to run.
- → **`19.md`**: *is the precondition of §9.* Worked example A assumes IQ capture and Welch PSD from a HackRF; 06 is how that device exists inside a development host. In 19's tiers, `06`'s GNU Radio documentation is T5.
- ⇢ **`05.md`, `04.md`, `02.md`**: *collides numerically.* `02-`, `03-`, `04-` lead elsewhere. The only place two documents in this set actively interfere.
- ⊘ **`09.md`**: *would collide if used together.* 09 is a Pluto-class board whose USB stack is not `usbipd`-documented here; nothing in 06 helps it, and nothing says so.
- ⊘ **`11.md`**: *explicit non-relation worth stating.* 11's sensor runs on a Raspberry Pi 5 natively; it does **not** run in WSL, and 06 must not be read as its deployment path. The temptation to chain them (Windows → WSL → Pi) is the wrong assumption.
- ⊘ **`14.md`**: *partial.* 14's UHD/USB buffer advice (`usbfs_memory_mb`) is Linux-side and compatible, but 14 targets a B200 on a host, not a device forwarded into WSL.

**Position in the stack:** the machine. The only file about hardware plumbing rather than method.

---

## 5. `09.md` — PlutoSky R2 SDR Specifications

**Type:** vendor datasheet. *Non-target* — the trip is a selection engineer's.

**Concept, briefly.** A product sheet for an ADALM-Pluto-derived board: Zynq XC7Z020-2CLG484I, 2T2R, four SKUs crossing {AD9361, AD9363} with {no PA, +10 dB bypassable PA}, 70 MHz–6 GHz LO, 200 kHz–56 MHz (9361) or 200 kHz–20 MHz (9363), 1 GB DDR3, 32 MB flash, 19 × 1.8 V I/O, GbE on the PL side, USB 2.0 Type-C, 96 × 64 mm, plus four "hardware updates vs previous versions" — bigger package, 10 MHz reference input, external 40 MHz support (jumper in flash boot, GPIO in SD boot), Ethernet moved to PL. The trick is the variant matrix: RFIC × PA is the whole commercial decision, so it is isolated with SKU codes and per-row consequences. The honest caveat, repeated three times, is that PPS calibration is not supported while 10 MHz reference calibration is.

**The trip.** (1) Read overview and the four updates — the differentiators. (2) Pick an SKU from the matrix. (3) Confirm core resources and interfaces. (4) Confirm clocking — onboard VCTCXO, 10 MHz reference, external 40 MHz, three internal IPEX. (5) Check the FAQ against the body.

**Issues.**

1. **"With hack" is doing the work of a specification.** *Where:* the LO column for both AD9363 SKUs: "70 MHz - 6 GHz *(with hack)*". *What goes wrong:* the SKU's headline tuning range is a modified operating range with no name, procedure, firmware dependency, stability consequence or warranty statement. A selection engineer designs for 70 MHz–6 GHz and inherits an unsupported configuration. *Execution error.*
2. **The clocking story has capabilities and no numbers.** *Where:* "Added a 10MHz reference clock input…"; "Default Clock: Onboard VCTCXO."; the three IPEX connectors listed as "40MHz clock input, TX local oscillator, RX local oscillator". *What goes wrong:* the advertised 10 MHz input is not among the connectors, its external connector type is never given, and the VCTCXO has no stability figure — so the reader deciding between internal clock and an external GPSDO has neither the entry point nor the number. The capability is advertised three times and specified zero times. *Execution error.*
3. **Two capabilities that cannot be used together over the only host port listed.** *Where:* bandwidth "200 kHz - 56 MHz" beside "1 × USB 2.0 (Type-C)" and "1 × 1000/100/10M ETH (Connected to PL end)". *What goes wrong:* 56 MHz of complex bandwidth far exceeds what USB 2.0 sustains, and the sheet never says which interface supports which instantaneous bandwidth — though the PL-side Ethernet exists to solve exactly this. The reader plans a wideband capture over USB and meets the ceiling at integration. *Execution error.*

All three are the genre's standard omission: capabilities documented as independent maxima, never as joint feasibility. (The correction is the absolute-maximum-versus-operating-conditions split every datasheet already uses elsewhere.)

**Relationship to the other seven.**

- → **`19.md`**: *is a canonical T2 artifact.* In 19's tier table, "datasheets, hardware manuals, driver documentation" hold authority for "hardware limits: tuning range, sample rates, gain stages, ADC resolution" — and 09's three gaps are precisely the P5–P7 failure cases: a conditional tuning range, a connectorless reference input, a bandwidth unachievable over the stated port.
- ↔ **`05.md`**: *the other side of one number.* 05 states the 20 MS/s USB 2.0 ceiling as `HWC-BUS-001` and builds a test on it; 09 lists 56 MHz beside a single USB 2.0 port without reconciling them. Same physical constraint, stated in one file and omitted in the other.
- ↔ **`19.md` §9, `05.md`**: *a hardware alternative on the same band.* Both of those use a HackRF One at 88–108 MHz; 09 is the same class of radio with different limits, and its PL-side Ethernet is 05's `G2.2` option D made into a product.
- → **`14.md`**: *the constraint 14 works inside.* 14's §6 limits (-15 dBm max input, gain 0–76 dB, bandwidth ≤ 80% of sample rate) are B200/B210 numbers; 09's sheet gives none of the equivalents for its own board, so 14's method cannot be applied to 09's hardware without figures neither file supplies.
- ⊘ **`11.md`**: *a possible re-platform.* 11's sensor is a HackRF One on a Pi 5; 09 is a candidate replacement whose PL-side Ethernet would answer the throughput pressure 11 lives under — but nothing in either file proposes it.
- ⊘ **`02`, `04`, `06`**: *no relation.*

**Position in the stack:** the evidence layer's hardware tier — a T2 document with T2's characteristic failure.

---

## 6. `11.md` — `AGENTS.md`, SDR Spectrum Monitoring Sensor

**Type:** agent definition. *The designed target* — the only artifact here whose text causes behaviour.

**Concept, briefly.** The standing instruction set for a hybrid C/Python sensor: HackRF One on a Raspberry Pi 5, deployed by the Colombian spectrum agency (ANE), C data plane (`rf_app`, `ltegps_app`), Python control plane (orchestrator, campaign runner, status, WebRTC, retry queue, systemd generation). Written for an AI agent editing the repo, and almost entirely prohibition: a `GlobalSys` state machine allowing one of `IDLE`/`REALTIME`/`CAMPAIGN`/`KALIBRATING`; an IPC contract that is "not a PAIR socket" despite `ZmqPairController`; shared state through `ShmStore`, not the filesystem; a Pi 5 CPU/memory budget forbidding `malloc`/`memcpy` in `rx_callback` and OpenMP regions, with a past SIGSEGV from TLS in a parallel region; and an up-front removal of a whole behaviour class — "**No lint, typecheck, or CI commands exist** in this repo." The trick is front-loading what an agent's priors get wrong.

**The trip.** (1) Read "Build & verify"; pick a command. (2) Register that no lint/test target exists. (3) Locate code from the architecture table, entering by layer. (4) Check `GlobalSys` before any acquisition change. (5) Use `ZmqPairController`/`ShmStore` rather than raw sockets or file writes. (6) Obey hot-path constraints; never lower `sample_rate`/`nperseg`/FFT resolution. (7) Follow conventions: `cfg.run_and_capture` + `cfg.set_logger`, `atomic_write_bytes`, campaign cron keeps only the highest `campaign_id`, `daemons/` and build artifacts not committed. (8) Read config from the env table. (9) If still unsure, the `context/*.md` files.

**Issues.**

1. **The section headed "Build & verify" verifies nothing and contains a reboot.** *Where:* "## Build & verify" → `./build.sh -dev`, `./build.sh`, `sudo ./install-local.sh`, then "# Production deployment (builds first, stops services late, restarts them, then reboots)" `sudo ./install.sh`, and `--no-reboot`. *What goes wrong:* an agent asked to build and verify treats the section as the menu of verification commands; nothing here checks a behaviour, and the last entry reboots the machine, restarts services, and leaves `ltegps_app` on a stale binary in the `--no-reboot` variant. The heading is a claim the content does not honour, and the agent's only feedback loop becomes "it compiles" — which is precisely insufficient for the constraints the same file imposes (no allocation in `rx_callback`, no TLS dereference in a parallel region, no lowered `nperseg`). *Execution error*, located at the heading.
2. **Two absolute file-writing rules collide on one path.** *Where:* "**Never write JSON files directly** — use `atomic_write_bytes`" against "**Inter-process shared state** lives in `/dev/shm/persistent.json`… Read/write it through `ShmStore`… never directly." *What goes wrong:* an agent adding a field to the persistent state follows the all-caps rule and calls `atomic_write_bytes` on `/dev/shm/persistent.json` — replacing an atomic in-place tmpfs update with a file replacement, racing the C reader. Precedence is unstated and `ShmStore`'s relationship to `atomic_write_bytes` is never given. *Execution error.*
3. **"Manual offset" does not say what it is applied to.** *Where:* "All timestamps are **Colombia time (UTC-5)**, applied as a manual offset." *What goes wrong:* if the OS clock is already `America/Bogota`, applying −5 h to epoch seconds shifts everything five hours; if it is UTC, not applying it breaks campaign windows. An agent writing a log line, a retry backoff or a window comparison has a 50/50 chance, and the error fails quietly — campaigns never fire in window, or fire twice. *Execution error.*
4. **The default endpoint is production.** *Where:* "`API_URL` defaults to `https://rsm.ane.gov.co:12443/api/sensor`". *What goes wrong:* an agent smoke-testing a change in a checkout without `.env` registers with the agency's live service, and `DEVELOPMENT=true` (the `DUMMY_MAC` switch) reads as a logging/identity flag rather than the thing that must be set before any run. The default is stated plainly, in a config list, with no marker that it is remote and live. *Execution error.*
5. **The "critical" interface stops one step short of its decision.** *Where:* "The C side (`zmq_util.c`) uses `zpair_reconnect()` to recreate the socket on error, resetting the REQ/REP state machine", with `retry_queue.py` listed separately in the architecture table. *What goes wrong:* an agent told to make campaign requests resilient cannot tell whether to retry the send on the Python `REQ` socket (which raises `EFSM` after a lost reply and never succeeds), rebuild the socket, or enqueue into `retry_queue.py` and let the C side reconnect. All three are plausible readings and one hangs the orchestrator. *Execution error.*

Items 2 and 5 are the multi-rule precedence problem that instruction files acquire by accretion: each rule was true when added and the set was never re-read as a whole.

**Relationship to the other seven.**

- ← **`19.md`**: *is the consumer 19 §11 describes.* "M3 Agentic — M2 is an agent tool… Expose retrieval and the evidence map as tools; the agent must pass the P7 gate before acting on parameters." An `AGENTS.md` is what such an agent reads, and 11's content is the ground truth for what 19's abstractions omit: build commands with side effects, an exclusivity state machine, an IPC contract whose name lies.
- ↔ **`05.md`, `19.md` §9**: *deployed instance of the same device class, different job.* Same HackRF One, but runtime monitoring and campaign scheduling rather than design-time synthesis. 05's `HWC-BUS-001` and 19's `f_s` row are design-time encounters with the throughput ceiling that 11 lives under every day.
- → **`14.md`**: *the chapter 11 is missing, and a jurisdiction mismatch.* 11's sensor reports PSD and power in dBFS/dBm; 14 is what turns those numbers into a legally meaningful quantity — calibration constant, noise-floor subtraction, antenna factor, mismatch, uncertainty budget. But 14 grounds itself in EN 50413 and ICNIRP, while 11's operator is the ANE: the method transfers, the normative citations do not. That mismatch is exactly what 19's `version(S_j) ⊨ target` is supposed to catch — target jurisdiction included.
- ⊘ **`06.md`**: *explicit non-relation* (see 06's statement) — a Pi 5 deployment, not a WSL one.
- ⊘ **`09.md`**: *candidate hardware, unproposed.*
- ⊘ **`02`, `04`**: *no relation.*

**Position in the stack:** the deployed instance and the only runtime artifact — everything above it is design-time.

---

## 7. `14.md` — Measure Electric Field Strength Using SDR

**Type:** metrology procedure with code fragments. *Non-target*, but written to be implemented.

**Concept, briefly.** A standards-aligned procedure from SDR digital IQ to a calibrated E-field in V/m, scoped deliberately to one component: "This implementation measures the **single-axis vertical-polarization E-field component** (E_z)", with full isotropic |E| explicitly out of scope. Chain: Welch PSD (Hann, 50% overlap) → exclude a window around the LO-offset DC spike (default 200 kHz at 1 MHz offset) → apply gain- and frequency-specific `K_cal` → subtract a characterised noise floor in linear units → antenna factor, cable loss, preamp gain, VSWR mismatch → dBµV → V/m → RMS band integration → 6-minute RMS averaging → `u_c` by RSS with `U = 2u_c`, reported as `E_z ± U`. The trick is the honesty of the scoping plus an uncertainty budget treated as output rather than appendix — what makes "standards-compliant" defensible for a low-cost node. Also carries B200/B210 limits (-15 dBm absolute input maximum, gain 0–76 dB, bandwidth ≤ 80% of sample rate, `RX2` over `TX/RX`, `usbfs_memory_mb`), three calibration procedures, and a ten-item anti-pattern list.

**The trip.** (1) Fix the scope: E_z, one orientation. (2) Acquire: `fc32`/`sc16`, poll `lo_locked`, track overflow/late/broken-chain, fatal on anything else. (3) Welch PSD, `return_onesided=False`. (4) Notch the LO spike. (5) Subtract the noise floor in linear units, then log. (6) Convert per bin to V/m/√Hz. (7) Integrate over the band, RMS-average over 360 s. (8) Combine five uncertainty terms, expand k = 2, report.

**Issues.**

1. **The reported uncertainty excludes the dominant error.** *Where:* §5 — `u_c` is the RSS of exactly five terms (AF ±2.0 dB, cable ±0.5, calibration ±1.0, linearity ±0.5, mismatch) — and §10 step 9, "Report `E_z ± U` with full uncertainty budget". *What goes wrong:* §1 concedes that a field off vertical under-reads `E_z`, and nothing in the budget accounts for it. A field 30° off vertical is 1.25 dB low; a horizontally polarised source approaches the noise floor. `U` comes out at ±2.3 dB and is printed beside a number that can be arbitrarily wrong, so the error bar certifies a measurement it does not cover. *Concept error* — the budget is a property of the instrument and the dominant uncertainty is a property of the field.
2. **The calibration artifacts cannot represent the constraint the procedure states.** *Where:* §7.1 step 6, "Store `K_cal` — valid ONLY for that frequency and gain", against §7.2's stored table, "`[{freq_hz, k_cal_db}, ...]`"; and §7.3 step 4, "Save noise PSD to file (`noise_floor.npy`)". *What goes wrong:* the multi-point table has no gain field, so calibrations taken at different gains collide silently and linear interpolation returns a constant valid for neither; the noise floor is one bare array with no gain, bandwidth or date, although §7.3 step 2 requires the same gain as the field measurement. The record cannot carry the invariant that makes the number usable, and nothing fails at write time. *Execution error.*
3. **Overflow blocks are dropped, which biases the result, and nothing makes the run invalid.** *Where:* §8.2, `if md.error_code == overflow: overflow_count += 1; continue  # discard block, acquire next`, with §9 "Track and report; reduce sample rate… if persistent". *What goes wrong:* overflows cluster when the host falls behind, which correlates with high instantaneous sample traffic; discarding those blocks and averaging the survivors systematically under-reads, in the non-conservative direction for a compliance measurement. No step says `overflow_count > 0` invalidates a run, so the count is reported and ignored and `E_z ± U` carries no trace of it. *Execution error.*
4. **No rule for a negative after subtraction.** *Where:* §2.D, "`S_signal(f) = S_total(f) − S_noise(f)`. Subtract in linear units before logarithmic conversion. Critical for weak-field measurements near the noise floor." *What goes wrong:* subtraction is exactly where `S_total ≤ S_noise` and `10log10` returns `-inf` or `NaN`. Since the PSD is integrated over the band and RMS-averaged over 360 s, one `NaN` bin poisons every average above it — on the weak-field case the method exists for. The subtraction is stated without its domain. *Execution error.*
5. **The frequency axis the code produces is not the axis the integration assumes.** *Where:* §8.3 comment, "`freqs` from -fs/2 to fs/2 (centered at DC = center frequency)", against §3's `E_band,RMS = sqrt(∫ E(f)² df)`. *What goes wrong:* with `return_onesided=False`, `scipy.signal.welch` returns `fftfreq` ordering — 0, positive bins, then negative bins — not a monotonic sweep. Element-wise masking is unaffected; the band integral and any plot are, since integrating a squared magnitude over an unsorted axis yields a number unrelated to band power. The comment reads as an assurance of ordering, which is what stops the implementer from checking. *Execution error.*
6. **Fixed constants against a settable span.** *Where:* §2.B defaults (1 MHz offset, 200 kHz notch) against §6's "Analog bandwidth 200 kHz – 56 MHz". *What goes wrong:* the constants are not tied to capture width. Below ~2 MHz span the 1 MHz offset lies outside the passband, so the mask matches every bin and the "exclude the spike" step becomes a no-op — correct by accident and indistinguishable from the anti-pattern the file lists. At the narrow end the same mask would remove the entire capture. One setting behaves as three algorithms depending on a parameter chosen elsewhere. *Execution error.*
7. **`AF(f)` is frequency-resolved in name only.** *Where:* "`AF_dB/m(f) = 20 log10(f_MHz) − G_dBi − 29.79`" with "Apply `AF(f)` per FFT bin — essential for wideband captures", and §9's anti-pattern "Applying single-frequency AF over wide bandwidth". *What goes wrong:* the only frequency dependence is `20 log10(f_MHz)`; `G_dBi` is the single 6.5 dBi figure from the datasheet. Across any band where realised gain departs from 6.5 dBi — which is any band approaching the quoted VSWR 2.0 — the correction cannot follow, so the anti-pattern is declared handled by the expression that embodies it. *Execution error.*
8. **Six minutes is asserted for two standards without naming either edition.** *Where:* §4, "Exposure standards require RMS time averaging over **6 minutes** for general public and occupational assessment", attributed to "EN 50413 and ICNIRP". *What goes wrong:* the figure is associated with one generation of the ICNIRP guidelines, the text names neither the EN edition nor the ICNIRP year, and the averaging provisions were revised. An implementer cannot tell whether 360 s is required, permitted or legacy, and a measurement labelled compliant inherits an unverifiable premise. *Unverifiable* — the standards are not in this set.

Items 3–6 share one cause: the procedure was validated at one operating point, and each constant that was right there became a constant in the text. Item 1 is not a slip — the document knows its scope limit and the reporting step does not carry the knowledge. That is metrology's **uncertainty of the measurand versus uncertainty of the measurement**; the specific practice is worst-case orientation testing.

**Relationship to the other seven.**

- → **`11.md`**: *is the layer 11 lacks.* 11's sensor reports PSD/power; 14 is the chain that makes those readings support an exposure or emission-limit statement rather than a monitoring record. Also the set's clearest jurisdiction mismatch: 14's normative frame is EN 50413 + ICNIRP, 11's operator is the ANE.
- → **`19.md`**: *supplies two tiers at once.* EN 50413/ICNIRP are T1 ("regulatory band plans and emission limits"); the LCANOM1075 antenna factor and VSWR are T2. 14 is the only file in the set that instantiates both tiers in one artifact, and its uncertainty budget is exactly the "derivation" field 19's evidence map wants per parameter.
- ↔ **`05.md`**: *shares one convention and states it once.* 05 pins dBFS normatively (`SYS-PSD-001`: 0.1-amplitude tone → −20 ± 0.5 dBFS); 14 works entirely in digital power and never defines full scale, then jumps to dBm via `K_cal`. 05 supplies the convention 14 leaves implicit — and 05's `SYS-PSD-002` DC-spike trap is 14's §2.B exclusion.
- ↔ **`09.md`**: *needs figures 09 does not give.* 14's hardware limits are B200/B210; applied to 09's board, the max input, gain range and bandwidth ceiling are all unstated, so the method cannot cross over without a third source.
- ← **`06.md`**: *partially compatible.* `usbfs_memory_mb` advice applies to a Linux host but not to a device forwarded into WSL.
- ⊘ **`04.md`**: *arithmetic overlap only.* 14 §2.A's `P_digital = mean(I² + Q²)` is 04's `ComputePower`.

**Position in the stack:** the measurement layer — the only file that produces a legally meaningful number.

---

## 8. `19.md` — M2, RAG-Grounded SDR Design

**Type:** methodology specification. *Skill-like* — phases, exit criteria, an artifact schema and a gate.

**Concept, briefly.** Methodology M2 of an AI-assisted SDR design taxonomy: a design-time method in which an LLM proposes designs only after retrieving evidence from a curated knowledge base, its output a grounded specification that must still pass simulation (M6) and hardware-in-the-loop (M7). The Golden Reference supplies the chain (Q → retrieve → reason → design) and the claim that it "greatly reduces unsupported parameter selection"; the specification's job is to make that claim operational — ten phases P0–P9 with entry/exit criteria, six evidence tiers T1–T6, a per-parameter **evidence map**, a gate `G(θ_j)`, and metrics whose headline is coverage `C` and its complement **UPR**. The trick is real and is the set's best idea: `UPR = 0` at release turns rhetoric into a pass/fail per parameter, and the `[GR]`/`[n]`/`[INT]` marks make the document practise its own tiering.

**The trip.** (1) P0 — fix Θ and τ_j per parameter, plus target versions. (2) P1 — curate the corpus; manifest with origin, version, licence, tier. (3) P2 — structure-aware chunking; clause IDs survive; glossary. (4) P3 — sparse + dense indexes, metadata filters, optional router; exit on "Retrieval regression set passes". (5) P4 — one sub-query per parameter; abbreviation expansion; optional candidate answers. (6) P5 — retrieve, RRF, rerank, tier/version filters; exit on "at least one source meeting τ_j, or the parameter is flagged". (7) P6 — grounded reasoning with the Appendix A prompt: strongest evidence first and last, question repeated, every number cited or derived, `INSUFFICIENT_EVIDENCE` allowed. (8) P7 — the gate, HITL: `G(θ_j)` for all j, cross-references resolved, versions checked, conflicts recorded; fail → re-query or expand corpus; pass → UPR = 0. (9) P8 — publish `design.md`, `parameters.yaml`, `evidence_map.json`, `gate_report.md`; normative vs implementation marked; schema validation. (10) P9 — results back as T4, re-index, failed queries into the regression set; exit on no metric regression.

**Issues.**

1. **The tier test is a scalar; the worked examples require conjunctions.** *Where:* `G(θ_j) = 1 ⟺ tier(S_j) ≥ τ_j ∧ …` against §9's `Required tier` column asking "T2 + T4" for `f_s` and `G_RF`, "T3/T5 + T4" for the detector. *What goes wrong:* comparing a single maximum tier to a threshold means a parameter supported only by the HackRF datasheet satisfies "T2 + T4" and passes with no measurement behind it — while §9's argument for `G_RF` is "confirmed by stored measurements". Adding a T4 capture can neither help nor hurt. The formalisation is strictly weaker than the example that motivates it, and the weaker one computes UPR = 0. *Concept error* — a scalar ordering cannot represent "manufacturer limit *and* site measurement", the characteristic evidence pattern of SDR work.
2. **The knowledge layer is built before its own inputs exist.** *Where:* §5's preamble, "P0–P3 build the knowledge layer once per project, P4–P8 run per design question"; P0's activity, "List the design questions and the parameter vector Θ"; P3's exit, "Retrieval regression set passes (Section 7)" — while §7 measures on "Regression set of design questions with expected passages" and only P9 "add[s] failed queries to the regression set". *What goes wrong:* both artifacts are defined per design question and both are required before any design question arrives. On a first project P0 cannot enumerate Θ and P3 cannot exit; a team either waives the criterion or writes the question set out of order. §12 names "retrieval failure is silent" as the risk that criterion exists to prevent, so the phase split removes exactly the control it installs. *Concept error*, two instances of one time-structure defect.
3. **`faithful` is the only undefined predicate and the release criterion rests on it.** *Where:* §4.8, "`faithful` checks that the stated value actually follows from the cited passages", against §4.10's separate, defined notion measured by RAGAS/ARES judges at ≥ 0.95. *What goes wrong:* two faithfulnesses; the metric has a method and a pinned judge, the gate predicate has a name. P7's exit — UPR = 0, the point of the methodology — is computed from the one condition nobody can evaluate consistently, and Appendix B item 6 ("spot-check arithmetic") checks the weakest proxy: a mis-cited value that is internally consistent passes both. *Execution error.*
4. **The data model's own example writes a placeholder into the field the gate checks.** *Where:* §6.3, `- id: ts_36_211 … version: "release and version pinned per project"`, against `version(S_j) ⊨ target` and "Version applicability — 1.00". *What goes wrong:* the manifest carries version identity, and its canonical entry leaves `version` as an instruction to the reader. A corpus built by imitating §6.3 stores a non-version, so every citation either fails the version test or passes it trivially depending on the comparison — and §8's answer to specification evolution rests on that field. *Execution error.*
5. **P5's exit and P7's gate are different tests, so gate failure is routine and drawn as exceptional.** *Where:* P5 exit, "at least one source meeting τ_j, or the parameter is flagged", against four conjuncts; the §5 diagram's single backward edge, "fail: re-query / expand corpus". *What goes wrong:* a parameter can pass P5 and fail P7 on version or conflict — routine in a multi-release corpus. The diagram gives one edge to a normal event and labels it with two different repairs, re-querying (P4–P5) and expanding the corpus (P1–P3, which invalidates the index): different costs, different owners, no way to choose. *Execution error.*
6. **P8's exit criterion is a schema that is never given.** *Where:* "Package passes schema validation", against §6.1's artifact list and §6.2's single-record example. *What goes wrong:* required fields exist for one artifact, by example, for one record type; `parameters.yaml` has no schema and `gate_report.md` is defined only by Appendix B's nine items. The last gate before M6/M7 cannot be implemented, two teams produce non-comparable packages, and the interface to the integrated framework ("Evidence map feeds step 3") assumes comparability. *Execution error.*
7. **The RAG-Token derivation is a non sequitur.** *Where:* §4.1, "a design with several parameters behaves like RAG-Token — each parameter should be supported by its own passages, which motivates per-parameter retrieval". *What goes wrong:* RAG-Token marginalises per generated token over one shared top-k; it does not give parameters their own retrieval. Per-parameter retrieval (P4) is a decomposition of the *query*, and the sentence's own preceding claim — "the answer can only be as good as the top-k set" — is the argument that actually supports it. In a section whose stated job is the theoretical framework, the conclusion survives on the weaker of the two available justifications. *Execution error.*

Items 3–6 are one pattern: an artifact defined by its role rather than its content — the version field, the regression set, the schema, the gate. The literature that names it is requirements traceability, and the specific distinction is checklist versus evidence standard.

**Relationship to the other seven.**

- → **`09.md`**: *classifies it.* 09 is a T2 artifact by 19's own table, and its three gaps are the P5–P7 failures the gate exists for.
- → **`14.md`**: *classifies it twice.* EN 50413/ICNIRP as T1, antenna factor and VSWR as T2; 14's budget is the "derivation" field the evidence map wants.
- ↔ **`05.md`**: *the same judgment, two instruments.* 05's fixture and 19's gate share device, band and parameter vector; 05 grades a flow's discoveries, 19 grades a design's support. `HWC-BUS-001` is 19 §9's `f_s` constraint in test form.
- ← **`11.md`**: *is consumed by what 19 §11 describes.* "Expose retrieval and the evidence map as tools; the agent must pass the P7 gate before acting on parameters" — an `AGENTS.md` is that agent's contract, and 11 shows what such a contract must carry that 19's abstraction does not.
- → **`04.md`**: *bounds it.* 04's filtering task is M6/M7 work, outside M2's declared scope ("M2 does not verify designs empirically"). 19 supplies the rule that puts 04 downstream.
- → **`06.md`**: *uses it at T5.* GNU Radio documentation is T5 in 19's tier table; 06 is the only file that would produce such documentation.
- ⊘ **`02.md`**: *no relation.* 19 never mentions notebooks or teaching.

**Position in the stack:** the top — the only file that says how all the others become citable evidence.

---

## 9. The relationship structure

### 9.1 Vocabulary used above

| Mark | Relation | Meaning |
|---|---|---|
| → | **contains / classifies / supplies** | the file's content is the other's category, input, or precondition |
| ← | **consumes / is described by** | inverse of → |
| ↔ | **paired** | same object of judgment, or the same constraint, in two registers |
| ⇢ | **collides** | the two interfere — by filename or by conflicting assumption |
| ⊘ | **non-relation** | worth stating because the subject matter invites the wrong inference |

### 9.2 Matrix — who supplies what to whom

| Document | Supplies to | Requires from | Collides with | Has no relation to |
|---|---|---|---|---|
| `02` README | `04`, `05` (their genre) | — | `06` (filename `02-`) | `09`, `11`, `14`, `19` |
| `04` prompt | `19` (a downstream specimen) | `02` (repo context), the `pseudocode-specific` skill | `06` (filename `04-`) | `06`, `09`, `11` |
| `05` fixture | `19` (gate cases), `09` (the USB number) | `06` (environment), `02` (repo), the v3 skills + `g0_validate.py` | — | `11`, `14` |
| `06` runbook | `05`, `19` §9, `14` (partially) | — | `02`, `04` (filenames) | `09`, `11` (**must not** be chained) |
| `09` datasheet | `19` (a T2 artifact), `05` (the other half of one number) | — | — | `02`, `06`, `11` |
| `11` AGENTS.md | `19` §11 (the agent it describes) | `19` §11 (its role) | — | `02`, `04`, `06`, `09` |
| `14` procedure | `19` (T1 + T2 at once), `11` (the missing layer) | `09`-class hardware figures (absent) | `11` (jurisdiction) | `04` |
| `19` methodology | — (classifies all) | `09`, `14`, `05` as corpus inputs | — | `02` |

### 9.3 Three clusters, one seam

**Cluster A — the practice.** `02` names it, `04` generates an artifact, `05` grades one. This cluster is *about documents that drive behaviour*: prompts, contracts, oracles. It is the only cluster where the artifacts are instructions rather than descriptions.

**Cluster B — the evidence.** `09` (T2 hardware), `14` (T1 standards plus T2 antenna) — the two sources `19` would ingest, and the two that fail in the way `19`'s gate is designed to catch: a conditional tuning range sold as a spec, and an error bar that excludes its own dominant term.

**Cluster C — the instance.** `11` — the only deployed system, the only agent contract, the only artifact whose text causes behaviour at runtime.

**The seam.** `19` is the only file that spans all three: it classifies B's sources, prescribes A's evaluation discipline, and defines the role C plays. That is why it reads as the set's spine and also why its defects matter more than the others — the scalar tier test, the phase-order contradiction and the undefined `faithful` are the three places where the spine does not carry the weight the rest of the set puts on it.

**Two collisions and one absence.** The collisions are filenames: `06` links to `02-`/`03-`/`04-*-setup.md` inside a folder where `02.md` and `04.md` are different documents. The absence is the one all eight share: no file in this set is a *record of a run* — no transcript, no gate report, no measurement log, no notebook output. `05` is a fixture for a run; `19` defines the artifacts a run produces; `11` describes the repo a run happens in; `14` prescribes the log. None of them is one.

---

## 10. What could not be verified (carried forward, unchanged)

1. `.agents/skills/pseudocode-specific/SKILL.md` — governs `04`; if its conventions differ from the four restated rules, the two artifacts contradict each other and nothing here can say which wins.
2. `g0_validate.py` — every determinism claim in `05` rests on a script whose checks are unknown, including whether it would catch the placeholder-SyRS arm.
3. `build_package.md`, `G0_StRS.md`, `G0_SyRS.md`, the G0 record — whether `05`'s identifier set (`SYS-`, `HWC-`, `STK-`) is supplied or invented cannot be settled; issue 3 is written as "cannot be matched", not "is not present", for that reason.
4. `02-debian-setup.md`, `03-arch-setup.md`, `04-fedora-setup.md` — absent, and unreachable relative to this folder.
5. `11`'s `context/*.md` — the OpenMP/TLS paragraph is a one-line summary of a post-mortem I have not read; my claim is only that the summary is unenforceable, not that it misstates the crash.
6. `14`'s standards — EN 50413 (edition unstated), ICNIRP (year unstated); issue 8 turns on documents absent from the set.
7. `19`'s references [1]–[29] — not inspected. Quantitative claims I could check arithmetically hold (20 Msps/1024 → 19.5 kHz; CA-CFAR α = 7.71 at N = 32, P_FA = 10⁻³); I make no claim that each citation says what it is cited for.
8. Hardware facts — `09`'s AD9361/AD9363 figures, the "hack", and `14`'s LCANOM1075 gain/VSWR are not verified against manufacturer documentation. `09`'s issue 1 is about the *documentation* of the hack, not its existence.
