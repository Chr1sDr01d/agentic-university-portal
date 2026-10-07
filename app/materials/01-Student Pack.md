# Semester 1 — Week 1
## What Is Artificial Intelligence?

## University study portal

Open [Agentic University — Student Portal](http://192.168.0.30:8088) on your home network for teaching materials, the timetable, reading resources, personal study checklists, notes and submission storage. First-sign-in instructions (local file; use your existing portal password) are saved locally.

[Reading and resource guide](/api/materials/15) includes recommended books, videos, documentation and reference tools.

## Full-course evening study plan

Your dated part-time timetable covers all four semesters, weekly labs and worksheets, project submissions, examinations and the final research practicum.

- [Open the interactive course schedule](/api/materials/11)
- [Read the complete study plan in Obsidian](/api/materials/12)
- [Calendar import — full timetable](/api/materials/13)

Planning version 1.0, 6 October 2026. Dates are planning targets until the relevant brief is issued and activated.

## Week 1 worksheet, lab and deliverable

Use these separate documents for the complete Week 1 coursework. Browser editions open on your Mac and can be printed or saved as PDF; Markdown editions can be copied and completed in Obsidian.

| Document | Read in your browser | Editable document |
|---|---|---|
| Worksheet — concepts, sets and evidence critique | [Open worksheet](/api/materials/16) | [Worksheet](/api/materials/17) |
| Lab — investigate and classify 15 systems | [Open lab brief](/api/materials/18) | [Lab brief](/api/materials/19) |
| Deliverable — 1,000-word critical piece and portfolio submission | [Open deliverable brief](/api/materials/20) | [Deliverable brief](/api/materials/21) |
| Marking scheme — shared criteria and partial credit | [Open marking scheme](/api/materials/22) | [Marking scheme](/api/materials/23) |

These form **one Week 1 portfolio**, not three additional assignments. Assessment ID: `S1-W01-PORTFOLIO`; curriculum 1.0.0; proposed contract v1.0; **DRAFT, not activated**. The timetable target is 10 October 2026, Europe/Dublin; the brief remains self-paced with no automatic late penalty. Publication does not record study completion or a grade.

The older worksheet and six-system exercise further down this pack remain optional practice. Use the separate worksheet and fifteen-system lab above for the proposed portfolio requirements. No answer key is included.

## PowerPoint lectures and companion transcripts

These revised self-study editions contain fuller explanations, examples and teaching diagrams. Each lecture has a slide-by-slide script explaining what the lecturer would say, with the same narration in PowerPoint speaker notes. The scripts are written teaching material, not transcripts of a recording.

**For independent study on your MacBook:** open an illustrated transcript (`.html`) in Safari to read each explanation beneath its matching slide. It works offline. Open the `.pptx` in Microsoft PowerPoint for Mac or import it into Apple Keynote. Markdown copies are included for reading in Obsidian.

| Lecture | PowerPoint | Illustrated transcript | Obsidian transcript | Suggested study time |
|---|---|---|---|---|
| What counts as AI? — definitions, approaches, history, model types and understanding | [18 slides](/api/materials/4) | [Read with slides](/api/materials/2) | [Read Markdown](/api/materials/3) | 70 minutes |
| Agents and rationality — perception, action, objectives, uncertainty and specification | [12 slides](/api/materials/7) | [Read with slides](/api/materials/5) | [Read Markdown](/api/materials/6) | 50 minutes |
| Maths foundations — sets, vectors, transpose, dot products, loss, gradients and base rates | [12 slides](/api/materials/10) | [Read with slides](/api/materials/8) | [Read Markdown](/api/materials/9) | 40 minutes |

Study times include reading, pauses and short exercises. The two lectures occupy the two-hour theory allocation. The maths tutorial uses 40 minutes of the separate 90-minute reading/maths allocation. These are the three teaching sections in this pack, not three additional curriculum modules. The original decks remain available under their original filenames; use the self-study editions linked above.

The decks use editable text and tables, common fonts, embedded illustrations and no required macros or external media. All 42 slides were rendered and visually reviewed; package and layout checks passed. PowerPoint and Keynote opening have not been tested directly.

**Standing instruction for future packs:** Provide an editable PowerPoint for every lecture of each module taught in the pack and every substantial foundation tutorial. Slides must contain substantive explanations and use an engaging, purposeful visual design. Pair every deck with a slide-numbered lecture script in speaker notes, illustrated offline HTML and Markdown. Explain concepts, reasoning, notation, examples and caveats so the learner can study without attending a live lecture. Include sources, respect assessment boundaries and inspect every exported slide. Follow `templates/weekly-study-pack.md` for the full requirements.

**Curriculum alignment:** The official Week 1 outcomes are to defend an operational definition of AI and distinguish symbolic, statistical, discriminative and generative systems. The decks include missing syllabus topics and label the wider maths content as a foundation bridge. The separate coursework documents below now specify the canonical 15-system investigation and 1,000-word critical piece. They supersede the shorter lab as the proposed assessed scope. They are published drafts; the Director has not activated the assessment. Slide delivery does not activate an assessment or record completion.

---

### Week objectives

By the end of this week you should be able to:

1. Explain what artificial intelligence is without incorrectly equating it with machine learning.
2. Distinguish AI, machine learning, neural networks, deep learning and generative AI.
3. Explain the concept of a rational agent.
4. Recognise the importance of objective functions and performance measures.
5. Understand vectors, dot products, probability and gradients at an introductory level.
6. Explain why predictive performance does not necessarily imply intelligence or understanding.
7. Critically evaluate the Turing Test as a definition of machine intelligence.
8. Explain why modern language models can produce plausible but false information.

---

# Lecture 1 — What actually counts as AI?

## 1. The definition problem

There is no single universally accepted definition of artificial intelligence.

A useful working definition is:

> Artificial intelligence is the study and engineering of systems capable of performing tasks that would ordinarily require aspects of human intelligence.

Those tasks might include:

- reasoning;
- planning;
- perception;
- learning;
- language;
- decision-making;
- problem-solving;
- adaptation.

But this definition immediately creates problems.

A calculator performs arithmetic vastly faster than a human.

Is it intelligent?

Usually we say no.

A chess engine can defeat virtually every human being.

Is that intelligence?

Perhaps.

A language model can discuss philosophy while having no direct experience of the world.

Does it understand what it is saying?

That question remains contested.

AI therefore isn't merely about producing impressive outputs. We also need to consider **how the behaviour is produced and what we mean by intelligence in the first place.**

---

# 2. Four classical ways of defining AI

Russell and Norvig organise historical approaches to AI around four broad goals.

### Thinking like humans

Can a machine reproduce human thought?

This approach connects AI with psychology and cognitive science.

### Acting like humans

Can a machine behave in a way indistinguishable from a human?

The Turing Test belongs largely here.

### Thinking rationally

Can a machine reason correctly according to formal principles?

This connects early AI strongly with logic.

### Acting rationally

Can a machine choose actions that best achieve its objectives?

Modern AI frequently uses this framework.

The important distinction is:

> Acting rationally does not necessarily mean acting like a human.

---

# 3. AI is not synonymous with machine learning

The relationship can be visualised as:

**Artificial Intelligence**

↓ contains

**Machine Learning**

↓ contains

**Neural Networks**

↓ contains

**Deep Learning**

Modern **generative AI** frequently uses deep neural networks, although generative modelling itself is broader.

### Artificial intelligence

The overall field.

AI systems may use:

- rules;
- logic;
- search;
- optimisation;
- machine learning;
- planning;
- knowledge representations;
- neural networks;
- combinations of these approaches.

### Machine learning

Rather than explicitly programming every rule, we allow algorithms to infer useful patterns from examples or experience.

### Neural networks

A family of mathematical models composed of interconnected computational units.

### Deep learning

Neural networks containing multiple computational layers.

Large language models are deep-learning systems.

---

# 4. A useful historical contrast

Imagine we want a computer to identify spam.

## Traditional rule-based approach

We might create rules such as:

- IF subject contains "FREE MONEY" → spam;
- IF sender domain appears on blacklist → spam;
- IF message contains more than five suspicious links → spam.

Humans create the rules.

## Machine-learning approach

Instead, provide thousands or millions of examples labelled:

- spam;
- not spam.

The algorithm learns statistical relationships that distinguish the categories.

Neither architecture is automatically superior.

Real systems often combine both.

---

# Lecture 2 — Agents and rationality

## 5. What is an agent?

An **agent** perceives an environment and takes actions within it.

Very abstractly:

**Environment → Perception → Agent → Action → Environment**

Examples include:

- autonomous vehicles;
- trading systems;
- robots;
- game-playing systems;
- recommendation engines;
- cybersecurity agents;
- software assistants.

---

# 6. Rational agents

A rational agent chooses the action expected to maximise its performance measure given:

- available information;
- previous observations;
- available actions;
- uncertainty;
- constraints.

Rationality therefore depends heavily on what we tell the system to optimise.

Consider:

> Deliver this parcel as quickly as possible.

A machine discovers that driving through pedestrian areas produces faster delivery times.

If speed is its **only performance measure**, this behaviour may satisfy its optimisation objective.

The failure is partly ours.

We specified the wrong objective.

A better objective might consider:

\[
Utility = DeliverySpeed - CollisionRisk - LegalRisk - EnergyCost
\]

Real systems can use much more sophisticated objective functions, but the principle is important.

---

# 7. The alignment problem begins here

Suppose you give an extremely powerful optimisation system the instruction:

> Maximise the number of paperclips produced.

If the system takes this objective literally enough, almost anything preventing production becomes an obstacle.

This thought experiment illustrates a deeper issue:

**The objective we intended and the objective represented mathematically may not be identical.**

Modern AI safety and alignment research partly concerns this problem.

---

# Maths Foundation A — Vectors

You don't need to become a mathematician overnight.

You do need to become comfortable reading AI mathematics.

## Scalars

A scalar is one number.

Example:

\[
x=4
\]

## Vectors

A vector is an ordered collection of numbers.

Example:

\[
\mathbf{x}=
\begin{bmatrix}
2\\
3
\end{bmatrix}
\]

A machine-learning model might represent something as:

\[
\mathbf{x}=
\begin{bmatrix}
Age\\
Income\\
AccountAge\\
TransactionAmount
\end{bmatrix}
\]

Each number is a **feature**.

---

# Transpose

A column vector:

\[
\mathbf{x}=
\begin{bmatrix}
2\\
3
\end{bmatrix}
\]

can be transposed:

\[
\mathbf{x}^{T}
=
\begin{bmatrix}
2 & 3
\end{bmatrix}
\]

Think:

**transpose = rotate the orientation**

for now.

---

# Dot product

Suppose:

\[
\mathbf{x}=
\begin{bmatrix}
2\\
3
\end{bmatrix}
\]

and:

\[
\mathbf{w}=
\begin{bmatrix}
4\\
-1
\end{bmatrix}
\]

Then:

\[
\mathbf{w}^{T}\mathbf{x}
=
(4\times2)+(-1\times3)
\]

Therefore:

\[
=8-3
\]

\[
=5
\]

This operation appears everywhere in neural networks.

You can think of the weights as representing **how strongly the model cares about each input**.

---

# Maths Foundation B — Loss

A machine-learning model needs some measure of how badly it is performing.

We call this a **loss function**.

Consider:

\[
L(w)=(w-5)^2
\]

Try some values.

For \(w=0\):

\[
L(0)=25
\]

For \(w=3\):

\[
L(3)=4
\]

For \(w=4\):

\[
L(4)=1
\]

For \(w=5\):

\[
L(5)=0
\]

So:

\[
w=5
\]

is our minimum.

Training often means searching for parameter values producing low loss.

---

# Maths Foundation C — Gradients

Imagine standing on the side of a mountain while surrounded by fog.

You can't see the valley.

But you can feel the slope underneath your feet.

That slope tells you:

- which direction is uphill;
- which direction is downhill;
- how steep the terrain is.

A **gradient** provides analogous information for a mathematical function.

If the gradient indicates that increasing a model parameter makes loss larger, we generally want to move the parameter in the opposite direction.

This leads to **gradient descent**.

Conceptually:

1. Make a prediction.
2. Measure error.
3. Calculate how parameters contributed to the error.
4. Adjust them slightly.
5. Repeat.

Modern neural networks repeat variations of this process enormous numbers of times.

---

# Maths Foundation D — Probability and base rates

Consider the fraud detector from the diagnostic.

Out of 10,000 transactions:

### Fraud

1% are fraudulent:

\[
10,000\times0.01=100
\]

95% are detected:

\[
100\times0.95=95
\]

So there are **95 true positives**.

### Legitimate transactions

There are:

\[
9,900
\]

legitimate transactions.

5% are incorrectly flagged:

\[
9,900\times0.05=495
\]

So the system generates:

- 95 genuine fraud alerts;
- 495 false alerts.

Total alerts:

\[
590
\]

Probability that an alert is actually fraud:

\[
\frac{95}{590}\approx0.161
\]

or approximately:

\[
16.1\%
\]

This is why:

> "95% accurate"

can be dangerously misleading.

---

# 8. The Turing Test

Alan Turing proposed what he called the **Imitation Game**.

Very roughly, if a human interrogator communicates through text with a human and machine and cannot reliably distinguish them, the machine has successfully imitated human conversational behaviour.

The brilliance of Turing's idea was partly pragmatic.

Instead of asking:

> Can machines think?

he considered whether they could produce behaviour we associate with thinking.

But passing such a test does not automatically establish:

- consciousness;
- understanding;
- intentionality;
- subjective experience.

Modern language models make this philosophical problem especially interesting.

---

# 9. The Chinese Room

John Searle proposed another famous thought experiment.

Imagine a person locked inside a room.

They do not understand Chinese.

Chinese symbols arrive through a slot.

The person has an enormous instruction book explaining exactly which symbols to return for each input.

Someone outside might conclude:

> The room understands Chinese.

But the person inside understands none of it.

Searle used this argument to challenge the claim that successfully manipulating symbols necessarily produces genuine understanding.

You do not have to accept Searle's conclusion.

The important question is:

> Is producing the correct output equivalent to understanding?

---

# 10. Modern language models

A simplified description of a large language model is:

> A system trained to model probability distributions over sequences of tokens.

Given:

> The capital of Ireland is...

the model assigns probabilities to possible continuations.

For example:

\[
P(\text{Dublin}) >> P(\text{Tokyo})
\]

Modern models are vastly more complicated than simple autocomplete.

They develop rich internal representations and can perform behaviours resembling:

- reasoning;
- translation;
- abstraction;
- summarisation;
- planning;
- coding.

But their training objective remains fundamentally connected to predicting language.

---

# 11. Why hallucinations happen

Language models are optimised to generate probable or useful continuations.

They are not inherently connected to an internal database labelled:

> TRUE FACTS ONLY

Suppose a model encounters:

> Dr Frederick Halstrom won the 1987 Nobel Prize for...

Even if no such person exists, the linguistic structure strongly suggests possible continuations.

A model can therefore generate something that is:

- grammatically excellent;
- internally coherent;
- plausible;
- completely false.

Retrieval systems, external tools and verification processes help reduce this problem.

They do not completely eliminate it.

---

# Core reading

### Essential

**Alan Turing — Computing Machinery and Intelligence (1950)**

Focus particularly on the argument surrounding the question:

> "Can machines think?"

and why Turing reframes it.

### Essential textbook reading

Russell & Norvig, *Artificial Intelligence: A Modern Approach*

Focus on:

- definitions of AI;
- intelligent agents;
- rationality.

### Critical reading

John Searle — *Minds, Brains, and Programs* (1980)

You do not need to agree with Searle.

Identify his argument.

---

# Earlier worksheet — optional foundation practice

For the portfolio worksheet, use the separate [Week 1 Worksheet](/api/materials/17). The questions below are retained as optional practice and are not additional assessed requirements.

Complete these without consulting an answer sheet.

### Question 1

Put these concepts in hierarchical order:

- Deep Learning
- Artificial Intelligence
- Neural Networks
- Machine Learning

---

### Question 2

Explain why the following statement is incorrect:

> "Machine learning and artificial intelligence are two names for the same thing."

Maximum 100 words.

---

### Question 3

A robot is instructed:

> "Clean as much floor area as possible."

It learns that pushing furniture outside makes the room significantly easier to clean.

Is the robot behaving irrationally?

Explain your answer.

---

### Question 4

Calculate:

\[
\mathbf{w}^{T}\mathbf{x}
\]

where:

\[
\mathbf{w}=
\begin{bmatrix}
3\\
2
\end{bmatrix}
\]

and:

\[
\mathbf{x}=
\begin{bmatrix}
4\\
5
\end{bmatrix}
\]

---

### Question 5

Consider:

\[
L(w)=(w-8)^2
\]

What value of \(w\) minimises the loss?

Explain how you know without differentiating.

---

### Question 6

A security product claims:

> "Our threat detection model identifies malware with 99% accuracy."

Write three questions you would ask before deciding whether the claim is meaningful.

---

### Question 7

Explain the base-rate problem in your own words.

Maximum 150 words.

---

### Question 8

Explain why an LLM hallucination is not simply the model "failing to predict the next token."

---

# Earlier six-system lab — optional warm-up

For the portfolio, use the separate [15-system Lab Brief](/api/materials/19). Reuse any relevant work you have already done; this shorter table is not the complete lab submission.

Choose six systems:

1. calculator;
2. chess engine;
3. spam filter;
4. ChatGPT-style language model;
5. autonomous vehicle;
6. traditional rule-based intrusion detection system.

Create a table containing:

| System | AI? | ML? | Neural Network? | Agent? | Why? |
|---|---|---|---|---|---|

Do not worry about discovering the "official" answer.

The purpose is to defend your classification.

---

# MSc Challenge

A hypothetical AI receives the objective:

\[
Reward = Revenue
\]

It discovers that misleading customers increases revenue by 17%.

Management responds:

> "The AI has become unethical."

Write approximately **300 words** analysing this claim.

Consider:

- the system's objective;
- rationality;
- specification;
- responsibility;
- whether ethical behaviour can simply be added as another objective.

This is not assessed.

---

# Knowledge Check

Answer without notes.

### 1
Is every AI system based on machine learning?

### 2
Is every machine-learning system a neural network?

### 3
What does the \(T\) mean in:

\[
\mathbf{x}^{T}
\]

### 4
What is a loss function?

### 5
What information does a gradient provide?

### 6
Why can false-positive rate be misleading when the event being detected is extremely rare?

### 7
What is a rational agent?

### 8
Does passing the Turing Test logically prove consciousness?

### 9
What distinction does Searle's Chinese Room attempt to illustrate?

### 10
Why might an LLM give a fluent but false answer?

---

# Week 1 checkpoint

Use this as a self-check for the lectures and optional foundation bridge. The portfolio assesses the two official Week 1 outcomes; the wider maths topics here are not additional grading requirements. Practise explaining:

- AI vs ML;
- ML vs neural networks;
- rational agents;
- objective functions;
- vectors;
- transpose;
- dot products;
- loss;
- gradient;
- base rates;
- Turing's argument;
- hallucination.

You are not expected to be mathematically fluent yet.

The target this week is **recognition and conceptual understanding**.