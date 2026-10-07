# Week 1 Worksheet
## Definitions, sets and evidence

**Week:** S1-W01 — What Is Artificial Intelligence?  
**Assessment:** S1-W01-PORTFOLIO · version 1.0 · **DRAFT**  
**Curriculum:** 1.0.0 · prepared 7 October 2026  
**Timing:** self-paced; timetable target Saturday **10 October 2026**, Europe/Dublin. This is a planning date, with no automatic late penalty.  
**Outcomes:** LO1 — defend an operational definition of AI; LO2 — distinguish symbolic, statistical, discriminative and generative systems.

These materials are published for preparation. Formal assessed work begins when the Programme Director records activation and freezes this brief and its marking scheme. Publication does not activate an assessment or record completion. The worksheet, lab and critical piece form **one portfolio marked out of 100**. See [Deliverable Brief](Deliverable%20Brief.md) for the shared submission and assistance rules, and [Marking Scheme](Marking%20Scheme.md) for all points and partial credit.

**Your task:** answer W1–W3 in `worksheet.md`. Aim for **40–50 minutes**, using concise notes rather than three essays. This worksheet contributes **20 points** to the shared portfolio. It replaces the earlier pack’s eight-question worksheet for this portfolio; those original questions remain optional foundation practice.

Read the “What counts as AI?” lecture and the sets section of the maths tutorial first. You need no calculus, Python installation or paid tool. A diagram may replace a table where it conveys the same information; include a short text description so your reasoning remains accessible.

## W1 — Explain the boundaries · 6 points · LO1/LO2

In approximately **150–200 words total**:

1. Distinguish **intelligence**, **automation**, **algorithm**, **machine learning** and **artificial intelligence** in your own words. Explain the relationship between the terms rather than giving five disconnected dictionary entries.
2. State one boundary where treating two of these terms as synonyms would lead to a misleading conclusion. Give your own small example and justify the distinction.
3. Explain why **symbolic/statistical** and **discriminative/generative** should not be treated as four mutually exclusive boxes. State what each pair describes. You may use component-level labels for a hybrid system and “not applicable” where justified.

Keep your working definition consistent with the lab. If you revise it, preserve both versions and explain the change there.

**Response space**

> My explanation: …  
> My boundary example: …  
> The two classification axes describe: …

## W2 — Work with classification sets by hand · 8 points · LO1/LO2

The following is a **fictional classification exercise**, not an authoritative list of what counts as AI. An analyst has classified six anonymous systems under a stated definition. You are given their sets; you do not need to infer the classifications from real products.

- Universe `U = {a, b, c, d, e, f}`: the six systems considered.
- `A = {a, c, d, f}`: systems the analyst calls AI.
- `M = {c, d}`: systems that learn model parameters from data.
- `G = {d, e}`: systems that produce new content in this exercise’s broad, behavioural use of “generation”. Membership of G alone does not establish a generative statistical model.
- `R = {a, b, f}`: systems using explicit human-written rules in at least one component.

Notation: `X ∩ Y` means members in both sets; `X ∪ Y` means members in either set; `X \ Y` means members in X but not Y; `X ⊆ Y` means every member of X is in Y; `|X|` is the number of members in X. Two sets are disjoint if their intersection is empty.

### W2a — Membership and counts

Copy and complete this table. Show the members before giving the count.

| Expression | Members | Count |
|---|---|---|
| `A ∩ M` | … | … |
| `A \ M` | … | … |
| `G \ A` | … | … |
| `A ∪ G` | … | … |

Check the union count manually using `|A ∪ G| = |A| + |G| − |A ∩ G|`. Write each substituted number and explain why the overlap is subtracted.

### W2b — What follows, and what does not?

For each statement, say whether it is true **for these supplied sets**, giving a membership check or counterexample:

1. `M ⊆ A`.
2. A and R are disjoint.
3. Every member of G is in A.

Then explain why a relationship that holds in this six-system sample is not, by itself, proof of a universal definition of AI. Explain one reason that the broad content-output set G cannot automatically be identified with “trained generative models”.

**Response space**

> Union calculation and interpretation: …  
> Statements 1–3 and evidence: …  
> Limits of the sample and of G’s definition: …

## W3 — Critique a claim · 4 points · LO1/LO2

The following **invented vendor statement** is a prompt for analysis. Do not look for a real company or treat its numbers as measured evidence:

> “Our smart assistant is 98% accurate, learns every time you use it, and understands users because it can produce human-like answers.”

In approximately **100–150 words**:

1. Separate what is claimed about performance, mechanism and understanding.
2. Identify two important missing pieces of evidence. For each, state what evidence you would request and how it could change a classification or conclusion.
3. Give one cautious conclusion justified by the statement alone. Explain what remains undecidable, rather than guessing the architecture.

You are not asked to calculate accuracy from missing data. Use the distinction between an observable output and an inference about internal mechanism.

**Response space**

> Claims: …  
> Evidence request 1 and its purpose: …  
> Evidence request 2 and its purpose: …  
> Bounded conclusion: …

## Make your work checkable · 2 points

Retain W1–W3 labels, the hand calculation and your stated assumptions. Record any reading or assistance used. Do not silently replace supplied set membership with your preferred real-world taxonomy. If you think an assumption is unrealistic, solve the stated exercise and then add your objection.

## Before adding this to your portfolio

- All three questions have an attempt, or an explicit note identifying an unresolved difficulty.
- W2 contains working, not only final numbers.
- Claims and uncertainty are distinguishable.
- `worksheet.md` contains the written answers, with any original handwritten scan supplied alongside it.
- The shared assistance declaration covers the help you received.

No answer key accompanies this worksheet. A valid, clearly reasoned alternative interpretation can receive credit under the public scheme; explain your interpretation rather than trying to guess the marker’s preferred definition.
