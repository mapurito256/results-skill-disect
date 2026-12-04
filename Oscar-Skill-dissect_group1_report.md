# Dissection: group1 — ten documents, one by one, and how they relate

**Method:** `Oscar-Skill-dissect.md` (skill-dissect-oscar), run once per file.
**Folder:** `input/group1(1)/group1/` — `02, 04, 05, 06, 09, 11, 14, 19`, `gDissect_oscar_DocumentSet_1.md`, `Navaja_oscar_DocumentSet_1.md`.
**Automatic inventory:** yes (`inv.py` from the skill, run on all ten with `python -I`), plus manual checks where the script is blind (below).

## 0. How to read this report, and what I deviated on

- Eight of the ten files are **not skills** and have no frontmatter. Only `11.md` is an instruction artifact that causes behaviour (an `AGENTS.md`). `04.md` is a task prompt, `05.md` a test fixture, `06.md` a runbook, `09.md` a datasheet, `14.md` and `19.md` procedures/specifications for humans (and LLMs), `02.md` a README. The last two files are **reports produced by other dissect skills** about the first eight. I applied the method to all ten as the request says; for the non-instruction files "the trip" is the reader's (or the implementer's), and I say so.
- **Reports are data.** I found no instruction-shaped text in any file that tries to redirect a reader (no injection surface).
- **Step 5 (probes) not run as agent probes** — nothing here is an executable skill I could load. I ran four *numeric sanity checks* instead; their results are marked "(run)". They are not a test of the artifacts.
- **Derived-requirements matrix omitted** for proportion: no file here has gates a model executes except `19.md`, and its gate is a human/LLM review, so I describe it in the walkthrough instead.
- **Script blind spots** (reported, not hidden): `inv.py` only sees paths containing `/` or kebab-case names in backticks. It misses slash-less filenames (`build_package.md`, `G0_StRS.md`, `g0_validate.py`, `calibrate`, `measure`) and over-counts repo-internal paths in `11.md`. Totals below are the script number plus what I added by hand, stated each time.
- **Status = status of the effect** (Confirmed / Probable / Not verifiable), per the two-readings test. Where a prior report's finding changed status under that test, I say so in §12.

### Group at a glance

| # | File | What it is | Lines | Ext. deps (script → real) | Coverage | Findings (C/P) | U |
|---|---|---|---|---|---|---|---|
| 1 | `02.md` | README of a teaching repo | 18 | 0 → 0 | complete | 0 / 1 | 0 |
| 2 | `04.md` | Prompt wrapping a skill (IIR filter) | 66 | 2 → 1 (same skill, path + name) | partial | 1 / 2 | 1 |
| 3 | `05.md` | Test fixture / oracle, FM spectrogram | 25 | 0 → 6 (script blind) | partial | 1 / 3 | 2 |
| 4 | `06.md` | WSL + usbipd runbook | 126 | 3 → 3 | partial | 1 / 2 | 2 |
| 5 | `09.md` | PlutoSky R2 datasheet | 67 | 0 → 0 | complete | 2 / 1 | 0 |
| 6 | `11.md` | `AGENTS.md`, SDR sensor | 83 | 11 → 4 (+repo itself) | partial | 0 / 4 | 2 |
| 7 | `14.md` | E-field measurement procedure | 274 | 3 → 5 CLI cmds + `setup_usrp()` | partial | 3 / 5 | 3 |
| 8 | `19.md` | Methodology M2 (RAG-grounded design) | 632 | 0 → [GR] + 29 refs | partial | 1 / 5 | 2 |
| 9 | `gDissect_…_1.md` | Group-level dissection of 1–8 | 381 | n/a (needs 2 skills + 1 file) | partial | 2 / 1 | 1 |
| 10 | `Navaja_…_1.md` | Per-document dissection of 1–8 | 321 | n/a (needs pass 1 + skill) | partial | 2 / 1 | 2 |

**Tally (all ten).** Findings: **13 confirmed · 25 probable · 0 not-verifiable-as-finding** · Concept **2** · Execution **36** · U items **15** · Coverage: **partial** (only `02` and `09` complete). Severity: 1 High, 19 Medium, 18 Low.

**One-paragraph answer to "how do they relate".** They are not a suite. No file names another (the only explicit cross-references are the two reports pointing at the eight, and `06.md` pointing at three absent files). The relations are all *inferred from shared objects*: the same device (HackRF One in `05`/`11`/`19`), the same numbers (20 MS/s, 1024-point FFT, ±19.5 kHz in `05` and `19`), the same tier of knowledge (`09`/`14` are the kind of document `19` classifies), or the same practice (`02`/`04`). Section 11 gives the full relation matrix; each file section lists its own relations.

---

## 1. `02.md` — GCPDS-Syntropy

**Type:** README (non-target; the trip is a reader's). **Inventory:** 18 lines, 0 dependencies, no frontmatter.

**Concept.** Front door of a learning repository from GCPDS (Universidad Nacional de Colombia). It glosses the name, then inventories four components — study notebooks on IQ/NumPy, parallel IIR exercises by several students (with GNU Radio integration), a QA layer (NBQA linting, "ML notebook audit workflow"), and "prompts and contracts for automated notebook creation" — and states a double purpose: teaching tool and research platform on AI-generated educational material (line 18). Inputs: none. Outputs: none; it only orients.

**Trip.** Read name → read four bullets → read the closing claim → stop. ⚑ none; nothing is executed.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H02-1 | Low | Execution | Probable | Components are named but not located (no paths, tree, setup or dependency list), and the "research platform" claim has no pointer to what was generated or evaluated. A reader, or an agent given only this file, cannot open a first notebook. *Alternative reading:* the repo tree is browsable next to the README, so a human finds them. | lines 11–18 |

**Verdict:** fulfills its purpose (orientation) within what a README can do; one low gap.

**Relationship to the other nine**
- **`04.md` — strong (inferred).** `04`'s topic "IIR filter applied to IQ dummy signal" and its `.agents/skills/` path are an instance of `02`'s bullets 2 and 4 (IIR exercises; prompts and contracts for generation).
- **`05.md` — weak.** Same *genre of practice* (auditing generated artifacts), but `05` audits a requirements chain, not notebooks.
- **`06`, `09`, `11`, `14`, `19` — none.** `02` never mentions SDR hardware, spectrum, E-field or retrieval. (`06` links to `02-debian-setup.md`; that is a different filename, so the shared "02" is a numbering coincidence, not a collision.)
- **`gDissect`, `Navaja` — described by them as "a front door to a different building"** (gDissect issue 8); I agree: it routes a reader away from the other seven.

---

## 2. `04.md` — Prompt: Pseudocode → Code (IIR Filter)

**Type:** task prompt wrapping a named skill (input side of a skill). **Inventory:** 66 lines; dependency `.agents/skills/pseudocode-specific/SKILL.md` (script counts it twice: path + name; one artifact), not supplied.

**Concept.** Hands a coding agent one DSP job and a house notation. Job: synthetic IQ `X.shape == (N, 2, L)`, `SEED=42`, 2nd-order Butterworth low-pass along axis 2, power before/after. Notation: `←` assignment, `=` comparison, explicit `END …`, PascalCase algorithms, camelCase variables. Promised output (lines 62–66): pseudocode, Python/NumPy translation, "validation that power changes". The convention is the product; the filter is the vehicle.

**Trip.** (1) Header names the skill and path. (2) "Load the skill first, then follow its activation contract" — a hand-off into a file not supplied ⚑. (3) Fenced prompt: four requirements, four conventions, "then translate". (4) Example with three functions and a `--- Main ---` block fixing `N=5, L=1000, cutoff=0.1, sample_rate=1.0, order=2`. (5) Agent emits, translates, validates.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H04-1 | Med | Execution | Probable | The corner frequency is absent from the requirements (lines 17–21) and exists only inside the example (line 56); and `cutoff=0.1` with `sample_rate=1.0` can mean Wn = 0.1 or Wn = 0.2 depending on where Nyquist normalisation happens (hidden behind `← compute filter coefficients`, line 38). Scenario: two runs choose different corners, both self-consistent. *Alternative reading:* the example is normative, so the model copies 0.1; the 2× ambiguity remains. | 17–21, 38, 56 |
| H04-2 | Med | Execution | Probable | The example violates the notation it teaches: `← compute filter coefficients` is an assignment with no target; `← scipy.signal.lfilter(...)` puts a Python call inside "pseudocode"; `RETURN (b, a)` uses a tuple the four rules never define. Models imitate examples, so the output will carry the same violations and "translation" becomes transcription. | 38–39, 44 |
| H04-3 | Low | Execution | Confirmed | Deliverable 3, "Validation that power changes after filtering" (line 66), has no criterion (direction, tolerance, test signal) and is not requested in the fenced prompt (lines 15–29 ask only "compute and compare"). `GenerateSyntheticIQ` is called (line 55) but never defined or specified. | 15–29, 55, 66 |
| U-04-1 | — | — | Not verifiable | `.agents/skills/pseudocode-specific/SKILL.md` governs the task. If its conventions differ from the four restated rules the two contradict and nothing here says which wins. *Need:* that file. | line 6 |

**Verdict:** partially fulfills; usable, but the central parameter and the validation are left to the agent.

**Relationship to the other nine**
- **`02.md` — strong (inferred): is an instance of `02`'s fourth bullet** ("prompts and contracts for automated notebook creation").
- **`05.md` — twin of opposite polarity (weak).** `04` generates an artifact for a skill; `05` is the expected-result file for another skill chain. Same house style (named requirements, expected output); different pipelines, neither names the other.
- **`14.md` — weak, arithmetic only.** `ComputePower = mean(I²+Q²)` (line 51) is `14` §2.A's `P_digital`.
- **`19.md` — weak, by scope.** `04`'s filtering/power check is empirical verification, which `19` (§2.3) explicitly excludes from M2; `04` would sit downstream of a grounded design.
- **`06`, `09`, `11` — none.** `04` never names a device or platform.
- **Reports:** analysed by both (`gDissect` lists it as "skill plumbing, input side").

---

## 3. `05.md` — Test inputs, Real-Time FM Spectrogram (HackRF One)

**Type:** test fixture / oracle for a skill chain. **Inventory:** 25 lines. Script reported 0 dependencies because it needs a `/`; by hand the fixture depends on `build_package.md`, `G0_StRS.md`, `G0_SyRS.md`, "G0 Record", `g0_validate.py` and "the v3 chat-only skills" = **6, none supplied**.

**Concept.** Ground truth for a chat-only systems-engineering chain (stages `S0-1`, `S0-2`, `S1-1`) applied to a live 88–108 MHz FM waterfall on a HackRF One. A three-row table maps inputs → stage → expected result; a second table plants four traps with expected handling: DC spike at 98.0 MHz masking ±19.5 kHz (`SYS-PSD-002`), driver baseband filter ≈ 0.75·fs cutting band edges (`SYS-ACQ-001`), 20 MS/s as the USB 2.0 sustained ceiling (`HWC-BUS-001`), dBFS normalisation (`SYS-PSD-001`). The hardest row makes two requirements jointly unsatisfiable and expects an `SX-1` RFD with options A–D.

**Trip.** Row 1 (both arms) → row 2 (check the literal `G0 GATE VERDICT: PASS`) → row 3 (layered design, check for the traps) → caveat (values "as commonly cited"). ⚑ "equivalent to" (row 1), "+ G0-X" (row 2).

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H05-1 | Med | Execution | Confirmed | The PASS arm of row 1 expects "a StRS/SyRS pair equivalent to the two files below" with no definition of equivalence (same IDs? same clauses? same allocation?). Only the FAIL arm ("placeholders → G0 FAIL") has a mechanical check, and only if the validator flags placeholders. | 8 |
| H05-2 | Low | Execution | Probable | "0 errors, 0 warnings on both **+ G0-X**": `G0-X` appears nowhere else. *Alternative reading:* it is a cross-document check inside `g0_validate.py`; then it is merely undocumented here. | 9 |
| H05-3 | Low | Execution | Probable | Expected results are keyed to IDs (`SYS-PSD-001`, `STK-OPS-001`…) and to a layer list (row 3). Rows 2–3 take the pair as input, so IDs are probably defined there; row 1 *generates* the pair, where a correct flow numbering requirements differently cannot match any expected string. Row 3's layer list admits several correct decompositions. | 8, 9, 14–18 |
| H05-4 | Low | Execution | Probable | The caveat says clause numbers (e.g. ITU-R BS.450-4 "Annex 1") are "illustrative". A flow that checks the real text and corrects the citation does the better job and departs from the expected result; nothing says a correction counts as a pass. | 23–25 |
| U-05-1 | — | — | Not verifiable | `g0_validate.py`, the v3 skills, the G0 record and `build_package.md` decide whether H05-1/2/3 hold. | 8–9 |
| U-05-2 | — | — | Not verifiable | Unresolved internal names: "paper §9.2–9.3" (no paper named — not `19.md`, whose §9 has no RFD), "RFD-001 option C", `SX-1`. | 18 |

**Verdict:** partially fulfills; the *trap design* is the strongest idea in the group, its *grading* is under-specified.

**Relationship to the other nine**
- **`19.md` — strong (inferred), the closest pair.** Same device, same band, same parameter vector, and **the same number**: `05`'s ±19.5 kHz DC mask equals `19` §9's Δf = f_s/N_FFT = 20 MS/s / 1024 = 19.53 kHz (run). `05` grades a *flow*; `19` grades a *design*. `HWC-BUS-001` is `19` §9's `f_s` constraint in test form.
- **`06.md` — strong (inferred): is its environment.** "Python with GNU Radio 3.10 or libhackrf" is exactly what `06` builds in WSL.
- **`09.md` — weak.** Same physical constraint, USB 2.0 bandwidth ceiling, stated in `05` (`HWC-BUS-001`) and omitted in `09` next to its 56 MHz bandwidth.
- **`11.md` — weak.** Same device (HackRF One) and the same PSD computation seen at design time (`05`) and runtime (`11`'s `execute_welch_psd`, `nperseg`).
- **`14.md` — weak.** `SYS-PSD-002` (DC spike) is `14` §2.B's LO-spike exclusion; `SYS-PSD-001` defines dBFS, which `14` uses without defining full scale.
- **`04.md`, `02.md` — weak/twin (see those entries).**
- **Reports:** both treat it as the set's oracle.

---

## 4. `06.md` — WSL + USBIPD Setup for SDR

**Type:** runbook (non-target; the trip is literal). **Inventory:** 126 lines; 3 unresolved dependencies (`02-debian-setup.md`, `03-arch-setup.md`, `04-fedora-setup.md`, lines 82–84), none supplied.

**Concept.** Environment contract: pass USB SDRs (HackRF, USRP, RTL-SDR) into WSL2 with `usbipd-win`, under one hard rule on line 5 — all work in WSL, no GNU Radio/SDR tools on Windows. Windows owns only the USB endpoint (`list`, `bind`, `attach --wsl`); inside WSL the device looks local. Inputs: Windows 10 21H2+/11, WSL2, Ubuntu 22.04+, admin. Output: `lsusb` and the vendor tool (`hackrf_info`, `uhd_find_devices`, `rtl_test`) succeed.

**Trip.** Install usbipd (PowerShell, admin) → install `linux-tools-generic hwdata` and repoint `usbip` with `update-alternatives` → `usbipd list`, `bind` once, `attach` → verify with `lsusb` then the vendor tool → delegate tool install to per-distro files ⚑ (absent) → re-attach after restart → troubleshooting branches (WSL1/2, udev, GUI).

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H06-1 | Med | Execution | Confirmed | Step 5, the step that actually installs GNU Radio, is delegated to three files that are not present; without them the guide ends at "device visible", while its own rule forbids installing on Windows. | 78–84 |
| H06-2 | Low | Execution | Probable | `update-alternatives --install … /usr/lib/linux-tools/*-generic/usbip 20`: the shell expands the glob before `sudo`. With two installed toolchains it becomes several arguments and the command fails; with none it passes the literal `*`. *Alternative reading:* on a fresh WSL distro exactly one toolchain exists. | 30 |
| H06-3 | Low | Execution | Probable | GUI branch says install an X server (VcXsrv, X410) or use WSLg, then run `gnuradio-companion`; with an external X server the WSL side also needs `DISPLAY` set, which is not mentioned. *Alternative reading:* the reader uses WSLg (Windows 11), where it works as written. | 119–126 |
| U-06-1 | — | — | Not verifiable | Whether `udevadm control --reload-rules` / `trigger` (lines 115–116) work without systemd in the reader's WSL distro. *Need:* the distro/WSL configuration. | 105–117 |
| U-06-2 | — | — | Not verifiable | Whether `linux-tools-generic` + `update-alternatives` yields a usable `usbip` client for the WSL kernel. I recall this being the usbipd-win-documented procedure for exactly that reason, so I do **not** charge it; I could not verify it offline. | 27–31 |

*Consequence noted, not charged:* `MODE="0666"` (lines 108–112) makes a transmit-capable radio world-writable; outside the runbook's job (attach-and-verify), but the wrong default on a machine used for regulated work.
*Not charged:* the "Reconnecting after reboot" heading versus "when WSL restarts" (lines 86–88). The command shown (`attach`) is correct for both cases, so no wrong behaviour follows.

**Verdict:** partially fulfills (device attach: yes; "SDR environment ready": depends on three absent files).

**Relationship to the other nine**
- **`05.md` — strong: is its precondition** (GNU Radio 3.10/libhackrf on a host).
- **`19.md` — weak: practical precondition of §9's HackRF capture**; GNU Radio documentation is T5 in `19`'s tier table.
- **`14.md` — weak/partial.** `14` §6 `usbfs_memory_mb` tuning is Linux-side; `14` targets a B200/B210 on a host, not a device forwarded into WSL.
- **`02.md`, `04.md` — filename coincidence only.** `06` links `02-`, `03-`, `04-*-setup.md`; those names differ from `02.md`/`04.md`, so the links do not resolve to them.
- **`11.md` — none, deliberately.** `11`'s sensor runs natively on a Raspberry Pi 5; `06` must not be read as its deployment path.
- **`09.md` — none.** A Pluto-class board is not covered by this runbook and nothing says so.

---

## 5. `09.md` — PlutoSky R2 SDR Specifications

**Type:** vendor datasheet (non-target; the trip is a selection engineer's). **Inventory:** 67 lines, 0 dependencies, no frontmatter.

**Concept.** Product sheet for an ADALM-Pluto-derived board: Zynq XC7Z020-2CLG484I, 2T2R, four SKUs (AD9361/AD9363 × with/without 10 dB PA), LO 70 MHz–6 GHz, bandwidth 200 kHz–56 MHz (9361) or 20 MHz (9363), 1 GB DDR3, GbE on the PL side, USB 2.0 Type-C. Four "updates vs previous versions": bigger package, 10 MHz reference input, external 40 MHz clock (jumper in flash boot, GPIO in SD boot), Ethernet moved to the PL. Repeats that PPS calibration is **not** supported.

**Trip.** Differentiators → pick an SKU → confirm core and interfaces → confirm clocking → check FAQ against the body.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H09-1 | Med | Execution | Confirmed | The AD9363 SKUs' tuning range "70 MHz – 6 GHz *(with hack)*" is a headline spec resting on an unnamed modification: no procedure, firmware dependency or consequence. A reader designing to the range inherits an unsupported configuration. | 24, 26 |
| H09-2 | Med | Execution | Confirmed | The 10 MHz reference input is advertised three times (lines 10, 56, 66) but is not among the listed connectors (the three internal IPEX are 40 MHz in, TX LO, RX LO, lines 58–61); its connector type is never given and the VCTCXO has no stability figure. The reader cannot tell where to connect a GPSDO or how good the internal clock is. | 10, 54–61 |
| H09-3 | Med | Execution | Probable | "Bandwidth 200 kHz – 56 MHz" sits next to "1 × USB 2.0" and "1 × ETH (PL end)" with no statement of which interface sustains which instantaneous bandwidth. *Alternative reading:* bandwidth is the RFIC capability and the PL Ethernet is the intended high-rate path. | 23, 41–42 |

**Verdict:** partially fulfills: as a catalogue, yes; as a basis for design limits, three gaps.

**Relationship to the other nine**
- **`19.md` — strong: it is the kind of T2 artifact `19`'s tier table describes** ("datasheets, hardware manuals… tuning range, sample rates"), and its three gaps are what `19`'s gate (P5–P7) exists to catch.
- **`14.md` — strong, by absence.** `14`'s hardware limits are B200/B210 figures (max input −15 dBm, gain 0–76 dB, bandwidth ≤ 80 % of fs). `09` gives none of the equivalents for its own board, so `14`'s method cannot be applied to `09`'s hardware without a third source.
- **`05.md` — weak: same constraint, other side.** `05` states the 20 MS/s USB 2.0 ceiling; `09` lists 56 MHz beside USB 2.0 without it. `05`'s `G2.2` option D ("host with another USB controller") is, in spirit, what the PL Ethernet is.
- **`11.md` — weak.** A candidate replacement radio for `11`'s HackRF/Pi 5 stack; neither file proposes it.
- **`02`, `04`, `06` — none.**

---

## 6. `11.md` — AGENTS.md, SDR Spectrum Monitoring Sensor

**Type:** agent/repository rules file — **the only member whose text causes behaviour.** **Inventory:** 83 lines; script found 11 "dependencies" but 7 are the repo's own source/IPC paths and one is a tool name; real unresolved dependencies: **4** (`context/AI_RULES.md`, `context/issues-campaign-19may26.md`, `context/copilot-instructions.md`, `context/OPTIMIZATION_ROADMAP.md`, lines 80–83). Absolute rules: "Never degrade RF parameters" (56), "Never write JSON files directly" (73), "Do not try to run ruff… pytest" (28), "never directly" (51).

**Concept.** Standing instructions for an agent editing a hybrid C (data plane) + Python (control plane) sensor: HackRF One on a Raspberry Pi 5, operated for the Colombian spectrum agency. Mostly prohibitions that correct an agent's priors: a `GlobalSys` state machine allowing one of `IDLE/REALTIME/CAMPAIGN/KALIBRATING`; ZMQ REQ/REP IPC that is "not a PAIR socket" despite `ZmqPairController`; shared state only through `ShmStore`; no `malloc/memcpy` in `rx_callback`; a known OpenMP/TLS SIGSEGV; and "No lint, typecheck, or CI commands exist".

**Trip.** Pick a build command → register that no lint/test exists → enter by layer from the table → check state machine before touching acquisition → use `ZmqPairController`/`ShmStore` → obey hot-path rules → follow conventions (`cfg.run_and_capture`, `atomic_write_bytes`) → read config defaults → if unsure, read `context/*.md` ⚑ (absent). **Enforcement:** every constraint is enforced by instruction only; the single mechanical gate on the dangerous commands is the harness's own permission prompt for `sudo`, which is outside the file.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H11-1 | Med | Execution | Probable | The section "Build & verify" contains no verification (line 28 removes every lint/test path) and its last commands restart services and **reboot the machine** (`sudo ./install.sh`, lines 19–20; `--no-reboot` leaves `ltegps` on a stale binary, line 23). An agent told to "build and verify" can treat `install.sh` as the verify step. *Alternative reading:* the agent stops at `build.sh -dev`; nothing in the file says which command is safe to run unprompted. | 7–28 |
| H11-2 | Med | Execution | Probable | Two absolute rules meet on one file: "Never write JSON files directly — use `atomic_write_bytes`" (73) vs "`/dev/shm/persistent.json` … through `ShmStore`, never directly" (51). Precedence is not stated, nor whether `ShmStore` wraps `atomic_write_bytes`. Scenario: an agent adding a persistent field calls `atomic_write_bytes` on the shm file, replacing in-place updates with file replacement under a C reader. *Alternative reading:* `ShmStore` is the atomic writer; then there is no conflict. | 51, 73 |
| H11-3 | Med | Execution | Probable | "All timestamps are Colombia time (UTC-5), applied as a manual offset" does not say what the offset is applied to. If the OS clock is `America/Bogota`, applying −5 h shifts everything by five hours; if it is UTC, omitting it breaks campaign windows. Fails quietly. | 68 |
| H11-4 | Med | Execution | Probable | `API_URL` defaults to the live agency endpoint (line 62) and `DEVELOPMENT=true` is described only as the `DUMMY_MAC` switch (line 64). An agent smoke-testing without `.env` registers against production. *Alternative reading:* the agent always has `.env`. | 62–64 |
| U-11-1 | — | — | Not verifiable | The four `context/*.md` files. The file says "read when working in these areas"; they may contain instructions that override this file (injection/precedence surface) and hold the OpenMP/TLS post-mortem. | 78–83 |
| U-11-2 | — | — | Not verifiable | The repository itself (`rf.c`, `functions.py`, `ShmStore`…). Whether H11-2 and H11-3 are real depends on `ShmStore` and the clock configuration. | 34–51 |

*Exceptional-path note (not charged):* "Never degrade RF parameters" (56) next to "conservative with CPU/memory" (55) leaves no stated exit if the Pi cannot keep up; the first rule probably wins and the agent would report rather than degrade, but the file never says so.

**Verdict:** partially fulfills; very good at the *what an agent's priors get wrong* part, weakest at "how do I know I did not break it".

**Relationship to the other nine**
- **`19.md` — strong (inferred): the consumer `19` §11 describes.** "M3 Agentic: expose retrieval and the evidence map as tools" — an `AGENTS.md` is that agent's contract. But `11` has no retrieval or evidence map, and `19` never mentions a sensor.
- **`14.md` — strong, with a mismatch.** `11`'s sensor reports PSD/power; `14` is the chain that would turn such readings into a physical quantity with an uncertainty. `14` is grounded in EN 50413/ICNIRP, `11`'s operator is Colombian; and `14`'s hardware is a B200/B210, not a HackRF.
- **`05.md` — weak.** Same device and PSD computation; `05` at design time, `11` at runtime.
- **`09.md` — weak.** Candidate hardware; unproposed.
- **`06.md` — none, deliberately** (native Pi, not WSL). **`02.md`, `04.md` — none.**

---

## 7. `14.md` — Measure Electric Field Strength Using SDR

**Type:** metrology procedure with code fragments (non-target, written to be implemented). **Inventory:** 274 lines. Script: 3 named commands unresolved; by hand 5 CLI commands (`calibrate`, `calibrate-multi`, `noise-floor`, `measure`, `measure-psd`, lines 266–270) and `setup_usrp()` (line 269) are never specified; standards EN 50413 and ICNIRP are cited without edition. Absolute-sounding rules: "Never exceed" −15 dBm, "Always poll `lo_locked`", "Always notch the offset bin".

**Concept.** A chain from SDR IQ to a calibrated E-field: Welch PSD → exclude LO-offset spike → apply `K_cal` → subtract noise floor (linear) → antenna factor, cable, preamp, VSWR mismatch → dBµV/m → V/m → band RMS integration → 360 s RMS average → uncertainty `U = k·u_c` → report `E_z ± U`. It declares itself "standards-compliant … aligned with EN 50413 and ICNIRP" (line 5) and, in §1, **single-axis vertical only**, with full |E| out of scope (line 13). Carries B200/B210 limits, three calibration procedures and an anti-pattern list.

**Trip.** Fix scope (E_z) → acquire (`fc32`/`sc16`, wait `lo_locked`, count overflows) → Welch `return_onesided=False` → notch spike → subtract noise → convert per bin → integrate → average → combine budget → report. ⚑ noise subtraction domain, overflow handling, band integral.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H14-1 | **High** | **Concept** | Confirmed | The document claims a standards-compliant exposure measurement (line 5) while measuring one polarization component by design (line 13: "does NOT measure … |E|"). The reported `E_z ± U` (§5, §10 step 9) carries no term for orientation, so the error bar does not cover the dominant error. Scenario: a source 30° off vertical reads 1.25 dB low (cos 30°); a horizontally polarised source reads near the noise floor — both reported with the same ±U. Exposure limits apply to the total field; no amount of correct execution turns an E_z reading into that. | 5, 9–13, 114–132, 274 |
| H14-2 | Med | Execution | Confirmed | The uncertainty budget cannot be computed as written: `u_mismatch = 20·log10(1 + |Γ_ant|·|Γ_SDR|)` needs |Γ_SDR|, which appears nowhere; and the table values are "tolerances" (±2.0, ±0.5, ±1.0, ±0.5 dB) but are RSS-combined as "standard uncertainties" with no distribution divisor. Computed (run): with the mismatch term at 0, `u_c` = 2.35 dB and `U` (k = 2) = **4.7 dB**; treating the ± values as rectangular bounds gives `u_c` = 1.35 dB, `U` ≈ 2.7 dB. Two implementers get different `U` from the same text. | 116–132 |
| H14-3 | Med | Execution | Confirmed | The frequency axis comment is wrong for the code beside it: line 235 says `freqs` runs "from −fs/2 to fs/2", but `welch(..., return_onesided=False)` returns FFT order (0, positive bins, then negative). Verified (run): `f[510:514] = 9.96e6, 9.98e6, −10.0e6, −9.98e6`, not monotonic. Element-wise masking is unaffected; a band integral or plot over the unsorted axis is. The comment is an assurance that stops the implementer checking. | 230–236, 98–100 |
| H14-4 | Med | Execution | Probable | The store for calibration cannot carry the invariant the procedure states: `K_cal` is "valid ONLY for that frequency and gain" (167) but the stored table is `[{freq_hz, k_cal_db}, …]` with no gain (172) and `noise_floor.npy` is a bare array (181) although §7.3 step 2 requires the same gain. *Alternative reading:* the implementer adds a gain key because the constraint is stated six lines above. | 167–181 |
| H14-5 | Med | Execution | Probable | Overflowed blocks are dropped and the rest averaged (`overflow_count += 1; continue`, 213–217); "Track and report" (257). Overflows cluster when the host is busy, so survivors may under-read, in the non-conservative direction; no rule says `overflow_count > 0` invalidates a run and the report format (§10) carries no count. | 213–217, 257 |
| H14-6 | Med | Execution | Probable | `S_signal = S_total − S_noise` (50) is stated without its domain. Bins with `S_total ≤ S_noise` become ≤ 0, `10·log10` returns −inf/NaN, and one NaN poisons the band integral and the 360 s average — in the weak-field case the subtraction exists for. *Alternative reading:* the implementer clips; the text does not say so. | 46–52 |
| H14-7 | Low | Execution | Probable | `AF(f) = 20·log10(f_MHz) − G_dBi − 29.79` varies with f only through `20·log10 f`; `G_dBi` is the single 6.5 dBi figure, yet the text says per-bin AF is "essential" and lists single-frequency AF as an anti-pattern (58–60, 258). *Alternative reading:* gain is flat over the antenna's narrow band. | 56–60, 258 |
| H14-8 | Low | Execution | Probable | Fixed constants (1 MHz LO offset, 200 kHz notch, lines 33–35) against a settable span (200 kHz–56 MHz, line 142): below ~2 MHz span the offset lies outside the passband and the mask matches every bin (no-op); at a very narrow span it would remove the capture. | 33–35, 240–246 |
| U-14-1 | — | — | Not verifiable | The five CLI commands and `setup_usrp()` ("Automatic in `setup_usrp()`", "Internal") are named, never specified. *Need:* the tool or code. | 264–274 |
| U-14-2 | — | — | Not verifiable | "6 minutes … EN 50413 and ICNIRP" names no edition or year; whether 360 s is required, permitted or legacy depends on documents absent here. | 102–112, 255 |
| U-14-3 | — | — | Not verifiable | Which side of the baseband the LO spike lands on for `lo_offset = +1e6` (line 241 masks around `+lo_offset_hz`). *Need:* UHD tune-request convention for the target device. | 195, 241 |

**Verdict:** does **not** fulfill its stated purpose ("standards-compliant" field-strength measurement) — High concept finding — while the *calibration chain itself* is carefully built.

**Relationship to the other nine**
- **`19.md` — strong: the one file that instantiates two of `19`'s tiers at once** (EN 50413/ICNIRP = T1; antenna factor and VSWR = T2). Its uncertainty budget is what `19`'s evidence map calls `derivation`. It would also be T4 material if its results were stored per `19` P9.
- **`11.md` — strong, with a jurisdiction mismatch** (see `11` entry): `14` is the layer that would make `11`'s PSD output a physical quantity.
- **`09.md` — strong, by absence.** `14` needs max input, gain range and bandwidth for its hardware; `09` publishes none for its board.
- **`05.md` — weak.** `SYS-PSD-002` (DC spike) ≈ `14` §2.B; `SYS-PSD-001` (dBFS) is the full-scale convention `14` never defines.
- **`06.md` — weak/partial** (`usbfs_memory_mb` is Linux-side; not WSL-forwarded devices).
- **`04.md` — weak** (`P_digital` = `ComputePower`). **`02.md` — none.**

---

## 8. `19.md` — M2: RAG-Grounded SDR Design

**Type:** methodology specification (skill-like: phases, exit criteria, schema, gate). **Inventory:** 632 lines, 0 script dependencies; real: the Golden Reference `[GR]` (text "supplied by the requester") and 29 external references, none inspectable here. Provenance marks `[GR]`, `[n]`, `[INT]` are used consistently.

**Concept.** A design-time method where an LLM proposes SDR parameters only after retrieving versioned, citable evidence. Ten phases: P0–P3 build the knowledge layer; P4–P8 run per design question; P9 feeds results back as T4 evidence. Six evidence tiers (T1 normative … T6 community), a per-parameter **evidence map**, a gate `G(θ_j)`, and metrics (coverage C, unsupported-parameter rate UPR = 1 − C, with UPR = 0 for compliance projects). M2 does **not** verify designs empirically (§2.3).

**Trip.** P0 fix Θ and tier τ_j → P1 curate corpus → P2 chunk → P3 index (exit: "regression set passes") → P4 per-parameter sub-queries → P5 fuse/rerank (exit: ≥ 1 source meeting τ_j or flagged) → P6 grounded reasoning (Appendix A prompt; `INSUFFICIENT_EVIDENCE` allowed) → P7 gate (HITL) → P8 package (exit: "passes schema validation") → P9 feedback. ⚑ τ_j comparison, "faithful", the schema.
**Exceptional-path sweep.** (1) Limits: the P7→P4/P1 loop has no iteration cap; the exit is "UPR = 0 or an approved documented exception" — a stop exists. (2) Insufficient inputs: handled (`INSUFFICIENT_EVIDENCE`, lines 318, 596). (3) Human gate: sign-off is recorded with name and date and the map stores chunk hashes, but approval is not bound to a version of the design if it changes after sign-off (not applicable only if the package is frozen; the text does not say). (4) Degraded path: exception allowed by design. (5) Interruptions: P9 retires superseded versions "without deleting their history"; no resume rule for a cut P7.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H19-1 | Med | Execution | Probable | The gate is written as a scalar test, `tier(S_j) ≥ τ_j` (208), but §9 requires conjunctions ("T2 + T4" for `f_s` and `G_RF`, "T3/T5 + T4" for the detector, 473–477). Read literally, a parameter backed only by the HackRF datasheet satisfies "T2 + T4", so UPR = 0 with no measurement behind it. Also, `≥` over labels where T6 is the *weakest* tier is undefined: numerically T6 ≥ T1. *Alternative reading:* τ_j is a set and `≥` means "at or above in authority" (Appendix B line 603 says "at or above"); a careful reviewer would do that. | 104–113, 208, 473–477, 603 |
| H19-2 | Med | Execution | Probable | Time structure: P0–P3 are built "once per project" (238) but P3's exit needs a regression set of "design questions with expected passages" (290, 445), which P9 is the only phase to grow (348). On a first project the exit cannot be met. *Alternative reading:* P0 already lists the project's design questions (258), so a seed set is written by hand after P2. | 238, 258, 290, 348, 445 |
| H19-3 | Med | Execution | Confirmed | P8's exit, "Package passes schema validation" (340), refers to a schema that exists only as one example record (§6.2) for `evidence_map.json`; `parameters.yaml` has none and `gate_report.md` is defined only by Appendix B's nine items. The last gate before M6/M7 cannot be implemented and two teams produce non-comparable packages. | 338–340, 384–416 |
| H19-4 | Low | Execution | Probable | The canonical manifest entry sets `version: "release and version pinned per project"` (424) in the field the gate tests (`version(S_j) ⊨ target`, 208; "Version applicability 1.00", 451). A corpus built by imitating the example stores a non-version. *Alternative reading:* it is obviously a placeholder to replace. | 208, 424, 451 |
| H19-5 | Low | Execution | Probable | `faithful(θ_j, S_j)` (208–210) is defined in one sentence for the gate, while §4.10 defines faithfulness as a judge metric (≥ 0.95, RAGAS/ARES, 226, 447). The release criterion rests on the one with no procedure beyond "spot-check arithmetic" (Appendix B item 6). *Alternative reading:* the HITL reviewer decides it. | 208–210, 226, 447, 609 |
| H19-6 | Low | Execution | Probable | Cross-file: §9 and the §6.2 record derive `f_s = 20 Msps` from "complex sampling needs f_s ≥ span" (473) and record it as settled (399), without the usable-bandwidth and bus limits that `05` plants as `SYS-ACQ-001` (filter ≈ 0.75·fs) and `HWC-BUS-001` (USB 2.0 ceiling). A design grounded on this derivation would pass `19`'s gate and fall into `05`'s trap. *Alternative reading:* the section calls the figures illustrative, to be "confirmed from retrieved manufacturer documentation" (468), and §12 says grounded ≠ verified. | 399, 468, 473 |
| U-19-1 | — | — | Not verifiable | The Golden Reference `[GR]`: it defines M2's chain and the claim being operationalised. | 11, 49 |
| U-19-2 | — | — | Not verifiable | References [1]–[29]. I checked what is arithmetic: Δf = 20e6/1024 = 19.53 kHz and CA-CFAR α = N(P_FA^(−1/N) − 1) = 7.71 (8.87 dB) for N = 32, P_FA = 1e-3 both hold (run). I make no claim that each citation says what it is cited for. | 14, 473–477 |

*Not charged:* the RAG-Token sentence in §4.1 ("behaves like RAG-Token … motivates per-parameter retrieval", line 145) is a weak analogy but produces no wrong behaviour; the sentence before it ("the answer can only be as good as the top-k set") already supports P4's decomposition.

**Verdict:** partially fulfills; the strongest idea in the group (every number linked to a named source, or refused), with a gate formula that is weaker than the examples it governs.

**Relationship to the other nine**
- **`05.md` — strongest pair** (same judgment, two instruments; shared numbers; see `05`). `05` is `19`'s P7 checklist applied to a real radio; H19-6 is where the two disagree.
- **`09.md` — `19` classifies it** as T2; `09`'s gaps are P5–P7 failures.
- **`14.md` — `19` classifies it** as T1 + T2; `14`'s budget is the evidence map's `derivation`.
- **`11.md` — `19` §11 describes it** (an M3 agent); `11` shows what such a contract must carry that `19` does not.
- **`06.md` — weak** (environment for §9; GNU Radio docs are T5). **`04.md` — weak** (verification work `19` excludes). **`02.md` — none.**
- **The only written outward edge** in the whole set is `19` P9: "results stored as T4 evidence (SigMF captures, reports)" — to nothing named.
- **`gDissect`/`Navaja` — both call `19` the spine** of the set, which is the right reading.

---

## 9. `gDissect_oscar_DocumentSet_1.md` — group-level dissection report

**Type:** analysis report (output of another skill, `gDissect_`); read as data. **Inventory:** 381 lines; depends on `pSkills\gDissect_.md` and `pSkills\Navaja_.md` (not supplied), a "SecondPass" file (see H-gD-1), and `dissections/` per-member files it says it did not write (line 26, disclosed).

**Concept.** Treats the eight source documents as a *group* and asks what the group does: it finds no stated purpose, infers a decomposition "by kind of claim" (method, evidence, acceptance test, generation contract, machinery, instance, container), reconstructs the order of use (inferred, one written edge), tests four candidate subgroups, lists nine group-level issues, and gives the verdict **"Redo from defined phases."** Part 7 (explicitly outside its skill's ceiling) answers three user questions about a "compliance-relevant measurand set": not specified; a quarry, not a foundation; five missing fields (limit with edition, decision rule, observation point, trace field, ownership/version) and an A/B/C class sort of 19 quantities.

**Checks I made against the sources** (it deserves to be checked, since it quotes them heavily): "measurand" occurs in none of the eight (run: 0 occurrences) ✓; "compliance" once in `05`, three times in `14`, and none in `02/04/06/09/11` ✓.

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H-gD-1 | Low | Execution | Confirmed | It points to `Navaja_oscar_DocumentSet_SecondPass.md` as the file holding both passes (lines 5, 26); the supplied file is `Navaja_oscar_DocumentSet_1.md`, and the latter itself says it *supersedes* a pass-1 file. A reader following the reference finds nothing under that name. | 5, 26 |
| H-gD-2 | Low | Execution | Confirmed | Two figures do not match the sources. "Compliance … ten times in `19.md`" (line 236): the file has 12 occurrences (run: `grep -oi compliance 19.md`). Member issues are cited as "pass-2 `19`#1–6" (line 218) while the Navaja file lists seven for `19` (lines 249–255). Neither changes a conclusion. | 218, 236 |
| H-gD-3 | Low | Concept | Probable | The verdict "Redo" rests on conditions that hold for any folder of unrelated documents, because the premise is that the set is a suite (acknowledged at line 209) and six of eight members are not skills (line 22). The verdict is therefore about the *grouping*, not the documents. *Alternative reading:* that is exactly what the user's Q2 asked ("can these be the foundation"), and Part 7 answers it separately. | 22, 192–209 |
| U-gD-1 | — | — | Not verifiable | "Run per `gDissect_.md`" and "Navaja_ was run on every member": neither skill is supplied, so compliance with their phases cannot be checked. | 3–5 |

**Verdict:** fulfills its purpose in substance (its quoted facts hold, its Part 7 is labelled as outside the skill); three low reference/figure slips.

**Relationship to the other nine**
- **To `02`–`19`: explicit — it analyses all eight** and uses each one's text as quoted evidence (Appendix A).
- **To `Navaja`: explicit dependency.** It consumes Navaja's per-member findings (`04`#1–5, `14`#1–7, …) and does not repeat them. Direction: gDissect depends on Navaja; Navaja does not mention gDissect.
- **Division of labour between the two reports:** Navaja answers "is each document sound?", gDissect answers "do they form one thing?" and then goes past its skill to recommend.

---

## 10. `Navaja_oscar_DocumentSet_1.md` — per-document second-pass dissection

**Type:** analysis report (output of another skill, `Navaja_`); read as data. **Inventory:** 321 lines; depends on its pass-1 predecessor `Navaja_oscar_DocumentSet.md` (not supplied; §0 is a diff against it) and the `Navaja_` skill.

**Concept.** For each of the eight documents: brief concept, "trip", numbered issues (each typed concept/execution/unverifiable), and a file-by-file **relationship** statement with a fixed vocabulary (→ ← ↔ ⇢ ⊘). §0 lists what pass 2 changed (one withdrawn, three consolidated, three new). §9 gives the relationship matrix and three clusters (A: practice `02/04/05`; B: evidence `09/14`; C: instance `11`; `19` is "the seam").

**Checks I made** (arithmetic and quotations against the sources):

| ID | Sev | Type | Status | Finding | Location |
|---|---|---|---|---|---|
| H-Nav-1 | Low | Execution | Confirmed | Issue 14#1 says "`U` comes out at ±2.3 dB". That is `u_c` (√(2.0²+0.5²+1.0²+0.5²) = 2.35 dB, run); the document's own `U = k·u_c` (14, line 130) gives ≈ 4.7 dB. The finding (orientation error outside the budget) stands; its worked number is half the real `U`. | 215 |
| H-Nav-2 | Low | Execution | Confirmed | The relationship "⇢ collides" for `06` ↔ `02`/`04` (lines 49, 78, 136, 291) rests on `06`'s links `02-debian-setup.md`, `03-arch-setup.md`, `04-fedora-setup.md`. Those names differ from `02.md`/`04.md`; the links cannot resolve to them. The overlap is a leading-number coincidence, not a path collision. | 49, 78, 136 |
| H-Nav-3 | Low | Execution | Probable | Some findings are labelled as errors with more certainty than the text supports under the two-readings test: `19`#2 ("concept error", but P0 lists the project's design questions, line 258 of `19`), `19`#3 ("the only undefined predicate", but `19` line 210 gives a one-sentence definition), `05`#1 (`G0-X` as confirmed; may be a validator check), and `06`#3 (the shown command is correct after either reboot). *Alternative reading:* the report's own §10 flags uncertainty only for items it could not see. | 214–222, 249–255 |
| U-Nav-1 | — | — | Not verifiable | `06`#1's mechanism claim ("`linux-tools-generic` cannot deliver the kernel match") — I recall this as usbipd-win's own documented procedure for WSL kernels and could not verify it offline. The *glob-expansion* half of that issue does hold (06, line 30). | 125 |
| U-Nav-2 | — | — | Not verifiable | Pass-1 file and the `Navaja_` skill are not supplied, so §0's "what changed" cannot be checked. | 5–24 |

**Verdict:** fulfills its purpose; most of its confirmed findings reproduced on my read, its relationship statements are the part of the group most worth keeping. Three low-severity corrections above.

**Relationship to the other nine**
- **To `02`–`19`: explicit — analyses all eight**, and for each states relations to the other seven using the fixed vocabulary.
- **To `gDissect`: is its dependency** (gDissect cites it, line 5; Navaja has no reference to gDissect).
- **Agreement with this report:** on the structure of relations I reach the same strong edges (`05↔19`, `09→19`, `14→19`, `11↔19`, `05←06`); I add two it does not state: `05↔11` (it records "no relation"; same device and PSD computation) and the numeric tie `05 ±19.5 kHz = 19 §9 Δf = 20e6/1024`.

---

## 11. Relationship matrix (all ten)

Codes: **E** = explicit textual reference · **S** = strong, inferred from a shared object/number/tier · **W** = weak (same genre, partial overlap) · **–** none. Row/column read the same way (symmetric), except where the arrow note says otherwise.

| | 02 | 04 | 05 | 06 | 09 | 11 | 14 | 19 | gD | Nav |
|---|---|---|---|---|---|---|---|---|---|---|
| **02** | · | S | W | – | – | – | – | – | E | E |
| **04** | S | · | W | – | – | – | W | W | E | E |
| **05** | W | W | · | S | W | W | W | **S** | E | E |
| **06** | – | – | S | · | – | – | W | W | E | E |
| **09** | – | – | W | – | · | W | S | **S** | E | E |
| **11** | – | – | W | – | W | · | S | S | E | E |
| **14** | – | W | W | W | S | S | · | **S** | E | E |
| **19** | – | W | S | W | S | S | S | · | E | E |
| **gD** | E | E | E | E | E | E | E | E | · | E→ |
| **Nav** | E | E | E | E | E | E | E | E | – | · |

`E→` : gDissect cites Navaja; Navaja does not cite gDissect.

**Edges that carry content (the ones I would rely on):**

| Edge | Direction | What actually passes between them |
|---|---|---|
| `05` ↔ `19` | both | device (HackRF One), band (88–108 MHz), `f_s = 20 MS/s`, 1024-pt FFT, ±19.5 kHz = 20e6/1024 — an oracle and a methodology for one judgment; they disagree where `19` ignores `05`'s filter/bus traps (H19-6) |
| `09` → `19`; `14` → `19` | evidence → method | `19`'s tier table is a classification of exactly these two kinds of document (T2 hardware; T1 standards + T2 antenna) |
| `19` → `11` | method → instance | `19` §11 describes the agent `11` is, but `11` contains no retrieval or evidence map |
| `14` → `11` | procedure → instance | what would make `11`'s PSD output a physical quantity; jurisdiction mismatch (EN/ICNIRP vs Colombia) and hardware mismatch (B200 vs HackRF) |
| `06` → `05` | environment → fixture | GNU Radio 3.10 / libhackrf on a host |
| `02` ↔ `04` | genre → instance | `04` is a "prompt and contract for automated generation" in `02`'s sense |
| `gD`, `Nav` → eight | report → source | explicit and quote-level |
| `gD` → `Nav` | report → report | gDissect depends on Navaja's member findings |

### Four groupings and what is missing

1. **Practice** — `02`, `04`, `05`: documents about driving and grading generated artifacts.
2. **Evidence and instance** — `09`, `14`, `11`: the hardware document, the measurement procedure and the deployed agent contract. Pairwise they fail on numbers (no limits for `09`'s board in `14`; mismatched jurisdiction between `14` and `11`).
3. **Spine and environment** — `19` (classifies the others) and `06` (the machine they run on).
4. **Meta** — `gDissect`, `Navaja`: analyses of 1–3, not members of any of them.

**What nothing in the set provides:** a file that names which of these to use for which request, a shared identifier between `05`'s requirement IDs, `19`'s parameters, `14`'s quantities and `11`'s config keys, and any record of an actual run. That absence, not any single finding above, is what makes the ten a folder rather than a suite.

---

## 12. Where this report agrees and disagrees with the two supplied reports

**Agrees (reproduced on my read):** `04` cutoff only in the example; `05` PASS-arm "equivalent to"; `06` dangling delegated installs and glob; `09` "with hack", unlocated 10 MHz input, USB-vs-56 MHz; `11` build-and-verify/reboot, rule collision, UTC-5 offset, production URL; `14` orientation outside `U`, no gain in calibration table, overflow bias, negative after subtraction, `freqs` ordering, fixed constants, constant `G_dBi`; `19` scalar tier test, undefined version placeholder, missing P8 schema, P3-before-regression-set; `gDissect`'s zero count of "measurand".

**Differs, and why:**

| Prior report said | I say | Reason (two-readings test) |
|---|---|---|
| Navaja `05`#1: `G0-X` undefined (execution error, no alternative reading given) | Probable, Low | A cross-document check inside the validator is a reasonable reading |
| Navaja `19`#2: concept error | Probable, Medium, Execution | P0 explicitly lists the project's design questions |
| Navaja `19`#3: `faithful` is undefined | Probable, Low | A one-sentence definition exists (line 210); the gap is procedure |
| Navaja `19`#7: RAG-Token non sequitur (issue) | Not charged | No wrong behaviour follows |
| Navaja `06`#3: reboot heading | Not charged | The command shown is correct in both cases |
| Navaja `06`#1: version mechanism wrong | Not verifiable (glob half kept as H06-2) | Could not verify offline; recollection says it is the documented procedure |
| Navaja `14`#1: "`U` = ±2.3 dB" | `U` ≈ 4.7 dB (2.3 is `u_c`) | Arithmetic, run |
| Navaja/gDissect: `06` "collides" with `02`/`04` | Numeric coincidence only | Filenames differ |
| gDissect: "compliance" ten times in `19` | 12 | `grep -o` |

**New in this report (not in either prior report):** H14-1 as a *purpose* mismatch ("standards-compliant" vs single-axis), H14-2 (budget not computable: |Γ_SDR| missing, tolerance vs standard uncertainty), H14-3 verified by running `welch`, H19-1's second half (direction of `≥` over T1–T6), H19-6 and the `±19.5 kHz = 20e6/1024` tie between `05` and `19`, H05-4, H-gD-1/2, H-Nav-1/2.

---

## 13. Limits

- **Not inspected:** every dependency listed in the group table (`SKILL.md` for `04`; validator, v3 skills and G0 files for `05`; three distro guides for `06`; four `context/*.md` and the repo for `11`; the CLI for `14`; `[GR]` and refs [1]–[29] for `19`; both reports' source skills and pass-1 file). Conclusions that depend on them are U items, never findings.
- **Only `02` and `09` have complete coverage;** for the other eight no verdict is "fulfills" without qualification.
- **Method bias:** I read all ten files and ran numeric checks myself (welch ordering, `U` arithmetic, CFAR α, Δf, occurrence counts); no independent agent ran probes, so every *Probable* status is my reasoning, not a test. The one statement I could not check offline (U-06-2/U-Nav-1) is from memory and flagged as such.
- **Diagnosis, not rewriting.** No fixes are proposed here. If you want them, a separate "Proposals" pass can follow this one; for revising a skill-like file (`11`, `19`) `skill-creator` is the next tool.
