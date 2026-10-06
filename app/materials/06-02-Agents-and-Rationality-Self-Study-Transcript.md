# Agents and rationality

## Companion lecture transcript

Semester 1, Week 1 · Self-study edition · Curriculum v1.0.0

This is a written lecture script, not a transcript of a recorded event. Read it alongside the matching slide numbers. The same narration is in the PowerPoint speaker notes. Examples are teaching material, not an assessment answer key.

## Slide 1 — Agents and rationality

In Lecture 1, acting rationally was one possible approach to AI. This lecture turns that phrase into something we can analyse. We will ask what an agent observes, which actions it can take and how success is measured.

Our recurring example is a greenhouse controller. It is deliberately modest. We can understand the relation between a temperature reading and an action without assuming a human-like mind or a complicated language model. We will use that example to expose the structure of decision-making, not to supply a classification answer for the independent lab.

Keep a distinction in mind throughout: the quality of a decision is not identical to the quality of the result that happens to occur. Uncertainty separates those two things. The suggested 50 minutes includes reading, pauses and explaining the examples to yourself. By the end, you should be able to say what information and objective a judgment of rationality depends on.

*Sources: PACK, CUR.*

## Slide 2 — A good decision can turn out badly

Imagine you decide to carry an umbrella after seeing evidence that rain is likely. It stays dry. You have experienced an inconvenient outcome: you carried something you did not use. Does that prove the original decision was irrational? No. We need to know what information was available and how you valued the possible consequences.

Now reverse the story. Someone ignores strong evidence of rain and happens to remain dry. That lucky result does not demonstrate a sound decision process. Over many comparable situations, we would expect the quality of the process to matter, but any single outcome can be affected by uncertainty.

This is the distinction between judging a decision before the event and interpreting it afterwards. Later evidence can reveal that a probability estimate was poor, but simply seeing which outcome occurred does not mean that outcome was predictable with certainty.

Pause and describe one everyday decision with this structure. Identify the information available at the time, two possible outcomes and the consequences that mattered. You do not need numerical probabilities yet. We are establishing the logic before adding notation.

*Sources: PACK, CUR.*

## Slide 3 — The agent feedback loop

Follow the loop in the diagram. The greenhouse has a physical state, including temperature and other conditions. A sensor supplies a reading. The controller uses that observation to select an action, such as opening a vent. The action affects the environment, which influences the next observation.

The distinction between state and observation matters. A reading might be noisy, delayed or limited to one location. The controller does not automatically know everything happening in the greenhouse just because it receives a number.

The loop also shows why action and prediction are connected. To choose well, a controller needs some basis for anticipating how a vent setting will affect future conditions. That basis might be a simple fixed rule, an explicit model or a learned relationship. The general agent description does not determine which mechanism is used.

Finally, we have chosen an analytical boundary. We could study the controller alone or a larger arrangement including sensing and actuation. Be explicit about that boundary when describing an agent. The diagram is a simplified teaching model, not an engineering specification for an actual greenhouse.

*Sources: PACK, AIMA.*

## Slide 4 — Observation, action and consequence

The table separates three elements that are easy to collapse in ordinary conversation. A temperature reading is an observation. Opening a vent is an action. A later change in temperature is a consequence. Each link can be uncertain.

A sensor may accurately report the air temperature while failing to tell us something else that matters, such as root moisture. A controller might select the intended vent action, yet outside conditions could produce a different temperature change from the one expected. These are different kinds of limitation.

This is why “the sensor works” is not a complete evaluation of the agent. We also need to examine the decision rule, the available actions and the model of environmental response. If an action takes time to have an effect, repeatedly reacting to an old measurement may introduce another problem.

We are previewing concepts that Week 2 will formalise more fully. For now, practise naming the information, the action and the result separately. This makes it much easier to explain where a failure occurs instead of treating the whole system as a single mysterious intelligent box.

*Sources: PACK.*

## Slide 5 — Rational action is conditional

A rational agent selects an action expected to perform best according to a stated measure, given what it knows and what it can do. The word expected carries much of the meaning. We evaluate consequences under uncertainty rather than assuming that the future is already known.

Several ingredients therefore belong in the explanation. The performance measure says what counts as success. Observations and prior knowledge supply evidence. The available actions determine the choices. Constraints can rule out choices or limit how much computation is possible.

A poor result can arise even when the agent makes a sensible choice from its information. It can also arise because the information or environmental model is inadequate. These possibilities should be investigated rather than inferred from a score alone.

Rationality also does not imply that the chosen objective is socially desirable. An agent might optimise an incomplete measure effectively. The next slides separate the quality of optimisation from the quality of specification.

Try restating the definition without technical terms. You should still mention uncertainty, an objective and available information. If one of those disappears, you may have simplified away an essential part of the idea.

*Sources: PACK, AIMA.*

## Slide 6 — What does the measure reward?

A performance measure makes success explicit enough to compare outcomes. That is useful, but it also forces choices about what matters. In our greenhouse example, suppose the score rewards staying close to a target air temperature. That is measurable. It is also narrower than the full goal of maintaining suitable conditions for plants.

The controller could use excessive energy while achieving a stable temperature. Other conditions might be absent from the score. This does not mean temperature is a useless proxy. It means that the proxy and the intended purpose need to be examined separately.

The pack's delivery example makes a similar point about rewarding speed. Here we focus on the general reasoning rather than completing the pack's worksheet or challenge. Ask who benefits from the chosen measure, which consequences it excludes and over what time period it evaluates success.

This is a design question as well as a mathematical one. Better optimisation of a proxy cannot by itself justify the proxy. A precise score can still express an incomplete account of what people wanted.

*Sources: PACK.*

## Slide 7 — Expected utility

Expected utility is a way of comparing actions when consequences are uncertain. For each possible outcome, we multiply its utility by its probability. Then we add those products. The result is a probability-weighted average of value under the stated assumptions.

The slide gives a hypothetical two-outcome example. One outcome has probability 0.8 and utility 10. The other has probability 0.2 and utility minus 10. The weighted sum is 8 minus 2, giving an expected utility of 6. No outcome in this example has utility 6. The number summarises the uncertain prospect; it is not a prediction that exactly 6 will occur.

To compare actions, we would perform the calculation for each using a consistent utility scale and an appropriate model. Those ingredients need justification. Where did the probabilities come from? What do the utility values represent? Are important outcomes missing?

This is a preview of later decision theory, not an additional Week 1 assessment requirement. The key distinction is conceptual: probability expresses uncertainty, while utility expresses preference. Mixing them up obscures what a decision rule is actually doing.

*Sources: PACK, AIMA.*

## Slide 8 — Trade-offs and hard constraints

Suppose a greenhouse controller balances temperature stability against energy use. We might combine both terms in a weighted objective. This permits compensation: enough improvement in one term can outweigh deterioration in another, depending on the weights.

A hard constraint has a different role. If a setting exceeds an operating limit, we declare it unavailable or infeasible. It is excluded from the choices, rather than simply receiving a worse score. This expresses a different commitment.

Neither formulation removes the need for judgment. A weighted sum requires meaningful scales and justified weights. Adding a temperature quantity directly to an energy quantity without defining a conversion or preference scale is not automatically meaningful. A constraint also needs a defensible threshold and a plan for cases where the available actions cannot satisfy every requirement.

The broader lesson is that writing a mathematical expression does not settle a design debate. It makes the choices visible. When you inspect an objective, ask which concerns can compensate for which others, and which actions the formulation excludes entirely. Those questions reveal assumptions that a single performance number can hide.

*Sources: PACK.*

## Slide 9 — Specification and alignment

The pack introduces a thought experiment in which a powerful system maximises paperclip production. Its purpose is to draw attention to a gap: a short objective can omit much of what people take for granted about acceptable behaviour.

Treat the example carefully. It is not a measured prediction about a named deployed model. Its conclusion depends on assumptions about the system's capabilities, available actions and the way the objective controls behaviour. Those assumptions belong in the argument.

The useful connection to our greenhouse is more modest. A target represents only what the formulation actually includes. If energy, equipment limits or other conditions matter, they do not automatically enter the objective because the designer had them in mind.

Alignment is a broader research topic than this introductory observation. Here we are identifying one foundational issue: making the represented purpose correspond to the intended one. We are not claiming that adding a term to a reward function settles every ethical or engineering problem. A clear account of the specification is a necessary part of the analysis, not the whole solution.

*Sources: PACK.*

## Slide 10 — Evaluating an agent

Evaluation begins with a claim. What do we think the agent can do, under which conditions, and according to which measure? A score detached from those details can be difficult to interpret.

For the greenhouse, we might ask whether a controller remains effective when the outside temperature pattern changes. We would need a clear comparison and records of what happened. If several conditions change together, attributing the difference to one cause becomes harder.

This is an illustration of experimental reasoning, not an instruction to run a new assessed experiment now. It connects the agent discussion to the broader course emphasis on evidence. A high score may coexist with a poor sensor, an omitted consequence or a fragile assumption. We need enough information to distinguish those possibilities.

Also separate an observation from an execution claim. A supplied output is not evidence that you ran an experiment yourself. When later work asks for empirical results, record the conditions and actual outputs. For this lecture, the immediate task is simpler: explain why a performance number needs context before it can support a general claim.

*Sources: PACK.*

## Slide 11 — Explain the decision

This is a chance to connect the concepts without borrowing a completed answer. Choose an everyday decision separate from the student pack's assessment scenarios. It should involve at least two possible outcomes and some uncertainty.

First state the evidence available before the choice. Then describe the available actions and the consequences you care about. You do not need numbers unless they genuinely help. Finally, propose a simple performance measure and name something it leaves out.

Listen to your own explanation. Did you introduce information that became available only afterwards? Did you treat a lucky outcome as proof of a good process? Did the performance measure quietly change halfway through? Those are useful points to correct.

If the explanation feels abstract, use the umbrella decision as a scaffold: forecast evidence, carry or leave the umbrella, rain or no rain, and different costs of inconvenience. Then return to your own example. The purpose is to make the reasoning structure clear, not to memorise the wording on this slide.

*Sources: CUR.*

## Slide 12 — What rationality does and does not settle

We can now return to the acting-rationally approach from Lecture 1. It provides a useful framework: identify an environment, observations, actions and a performance measure, then examine how the agent chooses under uncertainty.

That framework does not settle every question we might care about. A rational choice can have an unfortunate result. An objective can leave out an important concern. The agent description also does not by itself tell us whether a system learns, resembles human thought or has understanding.

Use these limits to refine your own definition of AI. You might regard rational action as central while requiring further qualifications. You might prefer another approach. In either case, make the assumption explicit and say what evidence would bear on it.

The recommended reading is AIMA's discussion of agents, environments and rationality. Week 2 will develop the formal agent framework more deeply. Next, the maths foundation tutorial introduces notation that will help you read later explanations. It is a bridge, so work slowly where needed and distinguish recognition of an idea from mastery of a calculation.

*Sources: AIMA, CUR.*

## Sources and access notes

### PACK

CURRICULUM: Student Pack.md, Week 1-Sem1, supplied local lecture content. Teaching material, not a frozen assessment contract.

### CUR

CURRICULUM: programme.json v1.0.0, S1-W01. LO1: Defend an operational definition of AI. LO2: Distinguish symbolic, statistical, discriminative and generative systems.

### AIMA

EXTERNAL-RESEARCH: Russell and Norvig, Artificial Intelligence: A Modern Approach, 4th ed. Publisher/author contents verified 2026-10-05, https://aima.cs.berkeley.edu/contents.html . Sections 1.1, 1.3, 2.1–2.2. Contents inspected; full textbook not accessed in this session. Explanations draw on the supplied pack.
