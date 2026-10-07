# Week 1 Public Marking Scheme
## S1-W01-PORTFOLIO · version 1.0 · DRAFT

Prepared 7 October 2026 from curriculum 1.0.0 and the `weekly-lab` rubric baseline v1.0. Published alongside the [Worksheet](Worksheet.md), [Lab Brief](Lab%20Brief.md) and [Deliverable Brief](Deliverable%20Brief.md). Ready to freeze with the exact briefs at activation; no assessment is activated by this document.

**Outcomes:** LO1 — defend an operational definition of AI. LO2 — distinguish symbolic, statistical, discriminative and generative systems.

## One portfolio, 100 points

| Baseline criterion | Worksheet | Lab | Critical piece | Total | Outcome focus |
|---|---:|---:|---:|---:|---|
| Formulation | 0 | 4 | 6 | 10 | LO1 |
| Correctness | 18 | 12 | 0 | 30 | LO1/LO2 |
| Experiments / controlled comparisons | 0 | 20 | 0 | 20 | LO1/LO2 |
| Analysis | 0 | 6 | 14 | 20 | LO1/LO2 |
| Reproducibility | 2 | 8 | 0 | 10 | LO1/LO2 |
| Communication | 0 | 0 | 10 | 10 | LO1/LO2 |
| **Total** | **20** | **50** | **30** | **100** | Both outcomes |

The scenario comparison instantiates the baseline “experiments” criterion without requiring model training. A worksheet answer, a lab table and an essay can refer to the same idea, but each earns only the distinct points below. Do not award the same evidence twice under an undeclared extra criterion. The quiz and optional stretch tasks earn no points.

## General partial-credit rule

Award the listed subpoints for observable evidence. For a one-point element: **1** = correct and adequately supported; **0.5** = recognisable valid approach with a material omission or error; **0** = absent or unsupported/fundamentally incorrect. For a two-point element, use 2/1/0 on the same basis. A three-point element uses 3 for complete, 2 for mostly sound with one material gap, 1 for a limited valid start, and 0 for absent or fundamentally unsound evidence. Where a row specifies a different allocation, use it.

A carried-forward arithmetic error does not erase later valid reasoning: credit a correct method applied consistently to the learner’s earlier result, while recording the original error once. A label alone cannot earn the point reserved for justification. “Uncertain” can earn full credit when the missing evidence is real and its relevance explained; it cannot replace analysis of facts explicitly supplied.

No single definition of AI is the required answer. Accept alternative definitions, classification boundaries and report structures that meet the operational and evidential requirements. Distinguish a defensible interpretation from a contradiction of the supplied scenario. Do not require answers in an instructor’s preferred wording.

## A. Worksheet · 20 points

### W1: explanation · correctness · 6 points

| Evidence | Points |
|---|---:|
| Correct distinction between intelligence and automation, with an explanation of why performing an automated task does not settle the conceptual question | 1 |
| Explains algorithm as a procedure and distinguishes it from the broader AI label | 1 |
| Explains learning from data and its relation to AI without equating the terms | 1 |
| Supplies and justifies a boundary example that tests at least one of the distinctions | 1 |
| Explains symbolic/statistical in terms of representation/mechanism, allowing a justified mixture | 1 |
| Explains discriminative/generative in terms of modelling/task distinction, without treating the four labels as mutually exclusive | 1 |

### W2: sets and manual reasoning · correctness · 8 points

| Evidence | Points |
|---|---:|
| Four requested set expressions: each has correct members (0.5) and count (0.5) | 4 |
| Union identity is substituted and evaluated correctly (0.5); overlap subtraction is explained (0.5) | 1 |
| Each of the three statements has a correct verdict supported by membership or a counterexample (0.5 each; unsupported verdict alone 0) | 1.5 |
| Explains why the supplied sample does not prove a universal definition | 1 |
| Explains the limitation of G’s broad output-based meaning when discussing generative modelling | 0.5 |

### W3: evidence critique · correctness · 4 points

| Evidence | Points |
|---|---:|
| Separates performance, claimed learning mechanism and understanding rather than treating them as equivalent | 1 |
| First concrete missing-evidence request, linked to the conclusion it would affect | 1 |
| Second distinct missing-evidence request, linked to the conclusion it would affect | 1 |
| States a bounded conclusion and what cannot be inferred from the invented statement alone | 1 |

### Worksheet traceability · reproducibility · 2 points

One point for labelled responses and visible calculation steps that permit checking; one for clear supplied-set assumptions and recorded source/assistance use (an accurate “none” is sufficient). These points assess checkability, not the correctness already marked above.

## B. Lab · 50 points

### L1: operational formulation · 4 points

- D1 is a usable decision rule, including an evidence threshold and treatment of uncertainty: **2**.
- Two relevant assumptions or limits are explicit: **1 each**.

### L2: fifteen investigated rows · correctness · 12 points

Each row is worth **0.8**, allocated as follows:

- **0.3**: AI judgement follows D1 and is justified by the supplied case. Award 0.15 for a partly consistent but incomplete justification.
- **0.3**: mechanism and component evidence are technically consistent with the scenario. Award 0.15 for a partly correct account missing an important distinction.
- **0.2**: task/output and model-type label are justified, including “neither”, mixed or uncertain where defensible. Award 0.1 for a plausible label with incomplete reasoning.

A missing row scores 0 for that row. No specific distribution of yes/no decisions is required. Do not infer commercial capabilities absent from these hypothetical scenarios.

### L3: baseline comparison · experiments · 8 points

- B applied to all fifteen cases according to the stated rule: **3** (3 for all sound, 2 for 12–14 sound, 1 for 8–11 sound, 0 for fewer; a reasoned uncertainty counts as sound only when the scenario genuinely leaves it open).
- Unchanged/changed/unresolved groups are reported with both IDs and counts, consistent with the decisions: **2**.
- Denominator 15 and handling of uncertain judgements are explicit: **1**.
- Comparison holds the scenario facts fixed: **1**.
- Interprets agreement counts without claiming accuracy against a nonexistent ground truth: **1**.

### L4: sensitivity comparison · experiments · 12 points

- D2 changes a specific D1 criterion, with a plausible rationale: **3**.
- S08 and two further cases are each analysed: **2 per case** (1 for both D1/D2 judgements with unchanged scenario facts; 1 for reasoned explanation of the change or stability): **6**.
- Interpretation explains definition sensitivity and one limit on capability/understanding claims: **3**.

There is no bonus for forcing a changed decision. A well-explained stable result can receive full credit. A comparison that changes both the architecture and the definition cannot establish the requested sensitivity on its own.

### L5: contested evidence · analysis · 6 points

Two cases, including at least one non-LLM case, worth **3 each**: identifies a specific uncertainty (1), requests evidence relevant to it (1), and explains how alternative findings would affect a conclusion (1). Generic “more data needed” without a decision link earns at most the uncertainty point.

### L6: reproducibility · 8 points

- D1, B and D2 versions plus case IDs are preserved so another reader can reconstruct what was compared: **2**.
- Source/uncertainty log provides traceable locations and honest access/provenance status: **2**.
- Supplied scenario facts, external claims and learner inference are visibly distinguished: **2**.
- README records the desk-based method and how to check counts, including optional tool details when relevant: **1**.
- Assistance declaration describes actual help and independent work, or accurately says none: **1**.

Do not deduct for not writing code, not using commercial systems or not conducting a benchmark; none is required. Record an absent artifact explicitly rather than assuming it exists.

## C. Critical piece · 30 points

### C1: formulation · 6 points

- The main text states and motivates an operational AI definition: **3**.
- Scope and assumptions are clear, including the distinction between a task and how it is implemented: **3**.

The lab earns formulation points for having a checkable rule; the piece earns them for defending and communicating why that rule is a reasonable choice. Copying the rule without its rationale does not earn the latter in full.

### C2: analysis · 14 points

- Uses at least four case IDs, meeting the specified case coverage, as evidence that tests the argument: **4** (1 per substantively analysed case up to 4; if required thermostat/rule-or-search/learned coverage is absent, this subcriterion is capped at 3).
- Weighs a defensible alternative and a counterexample/objection, using a controlled comparison or equivalent evidence from the lab: **4** (2 for a fair alternative; 2 for reasoned response to pressure on the chosen boundary).
- Handles mechanism/output distinctions accurately within the argument and identifies a material limit on inference about understanding or generality: **3** (1 for mechanism distinction, 1 for output/model distinction, 1 for the bounded inference).
- Closing reflection identifies a changed/clarified view (1), a remaining uncertainty (1), and evidence that could resolve it (1): **3**.

### C3: communication · 10 points

- A clear line of argument connects claim, evidence and conclusion: **3**.
- Terminology and prose allow a reader to follow reasoning without having to guess the meaning of labels: **2**.
- Borrowed ideas/external factual claims are attributed accurately; scenario IDs and source locations permit checking: **3**. A small set of well-used sources can earn full credit; reference quantity itself is not marked.
- The required title, actual word count and focused 900–1,100-word main piece are supplied: **2** (1 for title and honest count; 1 for focused delivery in the range). A length departure affects only this explicit point unless it independently leaves other required evidence missing or unclear. No blanket percentage penalty is applied.

## Classification and outcome decision

Add the criterion points out of 100; use the unrounded total for classification and round only for display. Bands: 70–100 distinction; 60–less than 70 merit; 50–less than 60 competent; 40–less than 50 pass; below 40 rework required. These are local self-study classifications.

In this task, strong work operationalises its definition, tests hard cases, separates architecture from output, and reasons honestly about evidence. Adequate work may have a usable definition and mostly sound distinctions but shallow comparisons or substantial gaps. Unsupported labelling, absent working or invented evidence limits credit under the corresponding subpoints. These descriptions guide interpretation; they are not extra marks or penalties.

Report LO1 and LO2 evidence separately with exact file/line references. A total of 40 alone does not establish Week 1 completion if an outcome is unevidenced. The Director decides recorded progression from the frozen assessment and outcome evidence. Missing work is identified as incomplete; it is not silently treated as a complete zero-mark semester component.

## Marking and resubmission controls

Mark from the exact frozen briefs, scheme and immutable submission snapshot. Quote short verified evidence and line locations for judgments; state what cannot be verified. Do not use teaching conversations, a desired grade or assumed effort as evidence. A fresh marking session is preferred. Feedback may identify errors and corrective targets without completing remaining assessed work.

The shared allowed-aids, self-paced deadline, one-resubmission policy and solution-release conditions are in the Deliverable Brief. The same rubric stays frozen for resubmission. Any requirement change requires a new declared version before activation; never add hidden criteria after reading the work.
