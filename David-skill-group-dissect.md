---
name: david-group-dissect
description: >
  Audit a set of skills, agents, or instruction files as one connected system.
  Use when reviewing whether a group of definitions fit together: whether triggers
  route correctly, outputs feed the next step's inputs, hand-offs are wired, and
  the group's overall workflow is actually specified. Produces a diagnostic report
  and a structural verdict — does not propose fixes. Triggers on: "audit this
  group of skills", "do these skills work together", "group dissect", "interface
  map", "check hand-offs between skills", "are these agents wired correctly",
  "system-level audit", "skill group audit", "workflow coherence check".
user-invocable: true
disable-model-invocation: false
version: "1.0.0"
author: "David"
tags:
  - dissect
  - group-audit
  - interface-map
  - hand-off
  - workflow-coherence
  - structural-verdict
---
 
# Group Dissect
 
> **Diagnostic, not corrective.** This skill produces a group-level report and
> a structural verdict. It does not propose fixes or a new design.
 
> **Leading words:** group dissect, interface map, hand-off audit, trigger
> overlap, coverage gap, workflow coherence, structural verdict, group boundary,
> skill group, agent group, system audit.
 
## Invocation
 
```
/david-group-dissect <path-or-glob>
/david-group-dissect .claude/skills/deploy-*
/david-group-dissect .claude/agents/*.md
/david-group-dissect skill-a.md skill-b.md skill-c.md
```
 
If no target is given, ask the user to identify the group members.
 
---
 
## Core Concept
 
**Group Dissect** treats a collection of skill or agent definitions as one
system. It combines **individual dissections** with an **interface map** to
reveal failures invisible when reviewing members separately — unwired hand-offs,
conflicting assumptions about a shared field, trigger overlaps that send requests
to the wrong member, or workflow steps that nobody orchestrates.
 
The final output is a **structural verdict**: continue building on the current
structure, redo it from defined phases, split the work into subgroups, or defer
judgment because a key fact is unverifiable.
 
---
 
## Workflow
 
### Phase 1 — Set the Group Boundary
 
1. Identify every member file. Read each one in full.
2. Note missing or unresolvable references (a member mentions a skill that
   doesn't exist in the group or on disk).
3. Look for a **stated group purpose** — a README, a top-level comment, a
   shared description, or a CLAUDE.md entry that says what this group is for.
4. **If there is no stated purpose**, say so explicitly in the report and label
   any interpretation of the group's intent as `INFERRED`.
**Output of this phase:** a member roster table:
 
| # | File | Name | Exists | Has Stated Purpose |
|---|------|------|--------|--------------------|
 
---
 
### Phase 2 — Dissect Each Member
 
For each member, extract and record — using **exact quotes** from the file:
 
| Field | What to capture |
|-------|-----------------|
| **Trigger** | The `description`, `when_to_use`, or trigger keywords — the text that decides when this member activates. |
| **Inputs** | What the member expects to receive: files, arguments, context variables, prior outputs, user state. |
| **Outputs** | What the member produces: files, reports, side-effects, state changes, messages. |
| **Assumptions** | Implicit prerequisites — tools that must exist, files that must be present, ordering that is expected but not enforced. |
| **References** | Explicit mentions of other skills, agents, tools, or external systems. |
| **Vocabulary** | Domain-specific terms the member defines or relies on (e.g., "phase", "scope map", "deviation"). |
 
If a prior dissection exists and is current (same file hash or version), reuse
it. If it is stale, re-run the extraction.
 
**Output of this phase:** one dissection block per member.
 
---
 
### Phase 3 — Build the Interface Map
 
Using the per-member dissections, construct the group's interface map:
 
#### 3a. Member Role Summary
 
For each member, write one sentence: what role it plays in the group.
 
#### 3b. Connection Matrix
 
For every pair of members that reference each other or share an input/output,
record:
 
| From | To | What crosses | Explicit or Implied | Evidence (quote + file) |
|------|----|-------------|---------------------|-------------------------|
 
**Explicit** = the source member's text names the target or its output.
**Implied** = the connection is inferred from matching output→input shapes,
naming conventions, or ordering cues.
 
#### 3c. Entry Points
 
Which members can be invoked directly by a user or an orchestrator? List them
and state why (trigger keywords, `user-invocable: true`, etc.).
 
#### 3d. Orchestration
 
Who sequences the members? Options:
- **A member orchestrates** — name it and quote the orchestration logic.
- **An external system orchestrates** — name it (CLAUDE.md, a parent agent, a
  CI pipeline).
- **No orchestrator found** — the group has no defined sequencing. Flag this.
#### 3e. Subgroups
 
Are there clusters of members that form a tighter unit within the group? If
yes, name each subgroup and its members. If no, say so.
 
**Output of this phase:** the interface map (sections 3a–3e).
 
---
 
### Phase 4 — Describe the Group's Concept and Trip
 
Two sections:
 
#### 4a. Division of Labor (Concept)
 
In 3–5 sentences, describe the intended division of labor. What problem does
the group solve by being multiple members instead of one? What does each member
own that the others do not?
 
#### 4b. Request Trip (Execution)
 
Trace how a representative request moves across the group:
 
```
[Entry] → Member A (trigger: "...") 
       → produces: scope-map.md 
       → Member B (receives: scope-map.md, trigger: "...") 
       → produces: findings.md 
       → Member C (receives: findings.md, trigger: "...")
       → produces: final-report.md
```
 
For each hand-off, state:
- What crosses the boundary (file, variable, context).
- Why it crosses (quote the instruction that causes the hand-off).
- Whether the ordering is **instructed** or **inferred**.
If multiple trips are possible (branching workflows), trace each branch.
 
---
 
### Phase 5 — Audit Group-Level Problems
 
For each problem found, record:
 
| ID | Problem | Scope | Type | Evidence |
|----|---------|-------|------|----------|
 
**Scope** (where the problem lives):
- `MEMBER` — contained within one member; fixing that member fixes it.
- `GROUP` — affects the connection between members; no single-member fix.
**Type** (what kind of problem):
- `CONCEPT` — the idea itself is flawed (e.g., two members own the same
  responsibility with no arbitration).
- `EXECUTION` — the idea is sound but the instructions don't implement it
  (e.g., a hand-off is described in prose but no output file is named).
- `UNVERIFIABLE` — the problem may or may not exist; the evidence is
  insufficient to confirm (e.g., a member references a tool that might or
  might not be available at runtime).
**Problem categories to check:**
 
1. **Mismatched hand-off** — Member A produces X, Member B expects Y. The
   shape, name, or location differs.
2. **Unwired hand-off** — Member A produces something that Member B needs, but
   neither member's instructions say to pass it.
3. **Trigger overlap** — Two or more members activate on the same input. Which
   one wins? Is there a priority rule?
4. **Coverage gap** — A step in the group's workflow has no member responsible
   for it.
5. **Contradiction** — Two members give conflicting instructions about the same
   artifact, field, or behavior.
6. **Incompatible assumptions** — Members assume different environments, tool
   availability, file structures, or execution contexts.
7. **Vocabulary collision** — Two members use the same term to mean different
   things, or different terms for the same thing.
8. **Dead member** — A member that nothing triggers and nothing references.
---
 
### Phase 6 — Separate Concept from Execution
 
Two-column summary:
 
| Concept (the idea) | Execution (the instructions) |
|--------------------|------------------------------|
| What appears sound as a design idea, independent of how it is currently written. | Whether the current instructions actually implement that idea — and where they fall short. |
 
This separation is meant to show **what is worth preserving** even if the
current implementation is flawed. A good concept with bad execution is a
rewrite; a bad concept with good execution is a redesign.
 
---
 
### Phase 7 — Structural Verdict
 
Deliver exactly one of these verdicts, with justification:
 
#### Verdict A: CONTINUE
> The group's problems are contained within individual members. The structure
> connecting them is sound. Fix the members and the group works.
 
#### Verdict B: REDO
> The group's problems affect the structure itself — hand-offs, sequencing,
> orchestration, or responsibility boundaries. Individual fixes won't resolve
> them. The group should be redesigned from defined phases.
 
#### Verdict C: SPLIT
> The group contains subgroups with different problems. Some subgroups are
> sound; others need rework. Identify which subgroups fall into which category.
 
#### Verdict D: DEFER
> Key facts are unverifiable from the available evidence. The verdict cannot
> be determined until [state what is missing]. Do not guess.
 
**Justification requirements:**
- Reference specific problem IDs from Phase 5.
- Reference the concept/execution analysis from Phase 6.
- Do not justify by counting problems. Justify by explaining where in the
  structure the problems sit and whether they are containable.
---
 
## Report Template
 
The final report uses this structure:
 
```markdown
# Group Dissect Report
 
## 1. Group Boundary
- **Members:** [count] files examined
- **Stated purpose:** [quoted] or NONE (inferred: "...")
- **Missing references:** [list or NONE]
 
## 2. Member Dissections
### [Member Name] — [file path]
- **Trigger:** [exact quote]
- **Inputs:** [list]
- **Outputs:** [list]
- **Assumptions:** [list]
- **References:** [list]
- **Vocabulary:** [list]
 
(Repeat for each member.)
 
## 3. Interface Map
### Roles
(One sentence per member.)
 
### Connections
| From | To | What crosses | Explicit/Implied | Evidence |
|------|----|-------------|------------------|----------|
 
### Entry Points
(List.)
 
### Orchestration
(Who sequences, or "NONE FOUND".)
 
### Subgroups
(Named clusters, or "NONE".)
 
## 4. Concept and Trip
### Division of Labor
(3–5 sentences.)
 
### Request Trip
(Flow diagram with hand-off annotations.)
 
## 5. Problems
| ID | Problem | Scope | Type | Evidence |
|----|---------|-------|------|----------|
 
## 6. Concept vs. Execution
| Concept | Execution |
|---------|-----------|
 
## 7. Verdict
**[CONTINUE | REDO | SPLIT | DEFER]**
 
(Justification referencing problem IDs and concept/execution analysis.)
```
 
---
 
## Rules
 
1. **Quote, don't paraphrase.** When citing a member's trigger, input, or
   output specification, use the exact text from the file. Paraphrasing hides
   the mismatch bugs this skill exists to find.
2. **Label every inference.** If a connection, ordering, or purpose is not
   explicitly stated in the files, mark it `INFERRED` and explain the basis.
3. **Do not fix.** The report describes problems. It does not suggest
   solutions, rewrites, or new designs. The user decides what to do next.
4. **Do not score.** There is no numeric score or letter grade. The verdict
   is structural, not quantitative.
5. **One report, one group.** If the user provides multiple unrelated groups,
   run a separate Group Dissect for each. Do not merge them.
6. **Stale dissections.** If reusing a prior member dissection, verify the
   file has not changed. If it has, re-extract. State which dissections were
   reused and which were fresh.
7. **Absent members.** If a member file is referenced but does not exist on
   disk, record it as `MISSING` in the roster and flag every connection that
   depends on it as `UNVERIFIABLE`.
 