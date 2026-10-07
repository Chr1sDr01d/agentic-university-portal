# Week 1 Lab Brief
## Investigate fifteen systems: what counts as AI?

**Week:** S1-W01 — What Is Artificial Intelligence?  
**Assessment:** S1-W01-PORTFOLIO · version 1.0 · **DRAFT**  
**Curriculum:** 1.0.0 · prepared 7 October 2026  
**Timing:** self-paced; timetable target Saturday **10 October 2026**, Europe/Dublin. This is a planning date, with no automatic late penalty.  
**Outcomes:** LO1 — defend an operational definition of AI; LO2 — distinguish symbolic, statistical, discriminative and generative systems.

These materials are published for preparation. Formal assessed work begins when the Programme Director records activation and freezes this brief and its marking scheme. Publication does not activate an assessment or record completion. The worksheet, lab and critical piece form **one portfolio marked out of 100**. See [Deliverable Brief](Deliverable%20Brief.md) for the shared submission and assistance rules, and [Marking Scheme](Marking%20Scheme.md) for all points and partial credit.

**Your task:** produce a structured investigation in `lab.md`, with a classification table, a controlled comparison of definitions, and a source/uncertainty log. Allow **100–110 minutes**. This lab contributes **50 points** to the shared portfolio. No software implementation is required.

The canonical syllabus specifies **15 systems**. This brief includes the six systems in the earlier pack and adds nine. Expand any work already done into this table; you do not need to repeat it as a second lab.

## 1. Set up your investigation · about 10 minutes

Write an **operational definition D1 of AI**: a rule another person could apply to the described system. State what would count as sufficient evidence, and what would lead you to answer “uncertain”. Record two assumptions or limits. You will defend and, if needed, refine D1 in the critical piece.

Treat three questions separately:

- **AI judgement:** does the system qualify under your chosen definition? Use yes, no or uncertain, with a reason.
- **Mechanism:** what produces its behaviour? Describe explicit rules/search, learned parameters, a mixture, or insufficient information. Explain how you are using symbolic and statistical labels.
- **Task/output and modelling approach:** what is predicted, selected or generated? Use discriminative, generative, both, neither or uncertain only where the description warrants it. A selected action or newly printed output does not, on its own, establish a generative model. A whole application may contain several differently classified components.

For this week a reasoned boundary is more valuable than an unexplained label. There is no requirement that every system be called AI or that every possible label appear exactly once.

## 2. Investigate the fifteen specified cases · about 50–55 minutes

These **hypothetical teaching scenarios** specify implementations so that you can reason without researching fifteen changing commercial products. They are not claims about named products. Cite them as `LAB-S01` through `LAB-S15` in your work. Do not invent training details or results beyond what is stated. An unknown detail can be logged as uncertainty.

| ID | System | Scenario supplied for your investigation |
|---|---|---|
| S01 | Calculator | A handheld device applies fixed arithmetic routines to numbers and operators entered by the user. It neither stores examples for training nor changes its routines from use. |
| S02 | Chess engine | The engine searches possible move sequences under the game rules and scores positions using a human-written evaluation function. It chooses a move using those scores. Its evaluation weights are not learned from games. |
| S03 | Spam filter | A classifier is trained on labelled spam and legitimate messages. At use time it maps message features to a spam probability and applies a threshold; the trained parameters remain fixed until a later retraining run. |
| S04 | Large language model assistant | A neural model was trained on text to predict tokens and can generate a sequence conditioned on a prompt. The application samples or selects tokens from the model’s output distribution. No additional claim about consciousness, truth verification or learning during this conversation is supplied. |
| S05 | Autonomous vehicle prototype | A learned camera model estimates road objects. An explicit planner evaluates candidate routes and actions against traffic constraints; a controller operates steering and braking. Consider the whole system and name the component to which each label applies. |
| S06 | Traditional rule-based intrusion detector | A detector matches network events against human-written signatures and Boolean alert rules. It does not learn from traffic. A matching rule triggers an alert; no autonomous response is described. |
| S07 | Recommendation engine | A model learns user and item representations from earlier interactions and predicts scores for unseen user–item pairs. The application ranks existing catalogue items by score. No text or image generator is included. |
| S08 | Thermostat | A controller switches heating on below a fixed lower temperature and off above a fixed upper temperature. Its thresholds are set manually and it keeps no learned model of the occupants. |
| S09 | Search engine | An index retrieves documents containing query terms. A ranking formula with human-set constants scores the matches using term statistics; no ranking weights are trained from examples. Distinguish the presence of numerical statistics from evidence of learned parameters. |
| S10 | Rule-based conversational menu | A service matches typed keywords to human-written patterns and returns one of a fixed set of responses. It neither trains from conversations nor composes new responses beyond filling a name into a template. |
| S11 | Diagnostic expert system | A knowledge base contains explicit rules supplied by specialists. An inference procedure combines reported facts and the rules to propose a diagnosis and show the rule chain. No learning component is specified. This is a fictional architecture, not a clinical recommendation. |
| S12 | Image classifier | A neural network trained on labelled images maps each new image to scores over ten named categories. The application returns a category and confidence score. It has no image-synthesis component. |
| S13 | Customer clustering tool | An algorithm fits cluster centres from unlabelled purchase-feature vectors and assigns each customer to the nearest centre. It does not receive a target class label and does not model or sample a full distribution of new customers. |
| S14 | Route planner | A graph-search procedure finds a low-cost route between two locations using a road graph and supplied edge costs. No costs or search rules are learned. It returns the selected route, with no claim about adapting to new data. |
| S15 | Image synthesis model | A neural model trained on images and associated text transforms random noise into a new image conditioned on a text prompt. Its weights remain fixed during use. You are not given benchmark scores or evidence of understanding. |

Copy this table into your response and add **one row for every ID**. Aim for roughly **25–40 words of reasoning per row**, with concise labels in the other columns. Use the supplied scenario as primary evidence for the hypothetical case; external citations are needed only if you introduce external factual claims.

| ID | AI under D1: yes/no/uncertain | Mechanism and component evidence | Task/output; justified model-type label | Reason for AI decision; evidence ID | Missing evidence or confidence limit |
|---|---|---|---|---|---|
| S01 | … | … | … | … | … |
| S02 | … | … | … | … | … |
| S03 | … | … | … | … | … |
| S04 | … | … | … | … | … |
| S05 | … | … | … | … | … |
| S06 | … | … | … | … | … |
| S07 | … | … | … | … | … |
| S08 | … | … | … | … | … |
| S09 | … | … | … | … | … |
| S10 | … | … | … | … | … |
| S11 | … | … | … | … | … |
| S12 | … | … | … | … | … |
| S13 | … | … | … | … | … |
| S14 | … | … | … | … | … |
| S15 | … | … | … | … | … |

You may optionally add ML/neural-network/agent columns from the older six-system table. They earn no additional points and must not replace the required mechanism and output analysis. Do not research proprietary internals to fill an optional column.

## 3. Compare definitions under controlled conditions · about 20 minutes

This is a **classification comparison**, not a performance benchmark or a trained-model experiment.

### Baseline B

Use the deliberately simple baseline rule: **“Call a system AI if the supplied scenario explicitly says it learns model parameters or representations from data.”** If the scenario leaves this unresolved, use uncertain. This is a comparison rule, not an official definition.

Apply B to all fifteen systems. Compare B with your D1 judgements without changing the scenario descriptions. Give the counts and IDs of:

- unchanged decisions;
- changed decisions;
- comparisons left unresolved because either judgement is uncertain.

Use a denominator of 15; state how you count uncertainty. These counts measure agreement between rules, **not classification accuracy**, because no external ground-truth AI label has been supplied.

### Sensitivity comparison D2

Write a defensible alternative operational definition D2, changing an explicit criterion in D1. Apply D1 and D2 to **S08 plus two other cases of your choice**. Keep the architecture descriptions fixed. Record the criterion changed, both judgements and the reason for any change or lack of change.

| Case | D1 decision | D2 decision | Criterion changed | Why this case changes or remains stable |
|---|---|---|---|---|
| S08 | … | … | … | … |
| … | … | … | … | … |
| … | … | … | … | … |

In **80–120 words**, explain what this comparison reveals about definition-sensitive boundaries and what it cannot show about actual capability or understanding. This replaces a separate written response to the thermostat challenge; the same reasoning may be developed in your critical piece.

## 4. Keep evidence and uncertainty visible · about 15 minutes

Choose **two contested rows**, including at least one non-LLM case. For each, identify a missing piece of implementation or behavioural evidence, the question you would investigate, and how the possible findings could change your judgement. Do not claim you ran tests that you did not run.

Maintain a compact log. You may group the fifteen supplied scenarios in one source entry but cite individual IDs in the table. Add the reading actually used in your critical piece; no minimum number of external sources is imposed.

| Source ID | Author/title/year or supplied scenario | Page/section/case supporting the claim | Source type and access date/status | Claim supported | Limit or uncertainty |
|---|---|---|---|---|---|
| LAB | Assessment Designer, Week 1 Lab Brief, v1.0, 2026 | Cases S01–S15 | Supplied hypothetical scenarios; read … | … | … |
| … | … | … | … | … | … |

Separate scenario facts, external source claims and your own inferences. A citation to a book you have not read is not evidence; label access limitations honestly. Classroom scenarios need no external verification, but an additional claim about a real product does.

## 5. Package a reproducible investigation · about 5–10 minutes

Save `lab.md` with D1, all fifteen rows, B and comparison counts, D2 sensitivity table, interpretation, and source/uncertainty log. Keep the original D1 if you revise it. In the portfolio README, state that this was a desk-based scenario investigation, record the editor/spreadsheet used, and explain how to check the counts.

**Environment and data:** any text editor or spreadsheet; CPU only; no Python/GPU/API account required. The supplied scenarios are original teaching prompts with no personal data. No downloaded dataset, train/test split, random seed or statistical metric is required because no model is trained. If you voluntarily use a script to check arithmetic, include it and its run instructions, but there are no extra points for code. Do not upload personal datasets or secrets.

## Success checklist

- Fifteen systems are investigated, with a reason for each AI judgement.
- Mechanism and task/output are considered separately; mixed and uncertain cases are explained.
- The baseline and sensitivity comparison change the classification rule while holding scenario facts fixed.
- Comparison counts are traceable, with uncertainty treated explicitly.
- Two contested cases identify evidence that would actually help decide a question.
- Sources, assumptions and any assistance are recorded; no performance or experiments are invented.
