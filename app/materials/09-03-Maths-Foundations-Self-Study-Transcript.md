# Maths foundations

## Companion lecture transcript

Semester 1, Week 1 · Self-study edition · Curriculum v1.0.0

This is a written lecture script, not a transcript of a recorded event. Read it alongside the matching slide numbers. The same narration is in the PowerPoint speaker notes. Examples are teaching material, not an assessment answer key.

## Slide 1 — Maths foundations

This tutorial is a bridge into mathematical language. You are not expected to become fluent in all these topics during Week 1. The official maths focus is sets and classification boundaries. The supplied pack also introduces vectors, loss, gradients and probability to prepare you for later work.

We will treat a symbol as a compact way of saying something you can first understand in ordinary language. When an expression looks unfamiliar, ask what each quantity represents and what operation connects it to the others.

The suggested 40 minutes includes pauses and following the examples by hand. If you need longer, use that as information about where a targeted bridge activity would help. It is not evidence that you should skip the broader curriculum.

The numerical examples here come from the pack's teaching sections, with additional explanation. They remain separate from the worksheet questions. Read slowly enough to understand why each operation is appropriate, rather than only checking the final number.

*Sources: PACK, CUR.*

## Slide 2 — Sets make a boundary explicit

A set is a collection of objects. For classification, we often describe the collection by a membership criterion. In the example, set A contains books in English and set B contains books published after 2000.

The intersection, written A intersection B, contains books satisfying both conditions. The union, written A union B, contains books satisfying at least one. A book can belong to the union without belonging to the intersection.

Why does this matter in an AI course? A definition often functions as a membership rule. If people use different criteria, they may classify the same system differently without disagreeing about its observable features. The disagreement may concern the boundary rather than the facts.

It also helps us reason about overlapping categories. Two labels need not be opposites or successive levels in a hierarchy. They may describe different properties whose sets overlap.

Pause and say the book example aloud without symbols. Then explain how you would determine whether one particular book belongs to the intersection. The important habit is to identify the criterion before making a classification, not to memorise the shape of the notation.

*Sources: CUR.*

## Slide 3 — Vectors preserve order and meaning

A scalar is a single number. A vector groups numbers in a specified order. Here x has two coordinates, 2 and 3. We use the superscript T to indicate that the displayed row of numbers represents a column vector. The next slide explains that operation.

The practical point is that a vector is more than a bag of values. If one coordinate means temperature and another means moisture, swapping them changes the representation. A model trained on one ordering cannot safely interpret another without an appropriate transformation.

Units and scaling also matter. A temperature in one unit and an income measured in thousands have different numerical scales. The representation should record those choices. Otherwise, a computation can be arithmetically correct while referring to the wrong quantities.

Vectors are useful because many calculations can operate on the ordered collection as a whole. That makes notation compact. It does not mean every coordinate has an obvious human interpretation; some learned representations are more abstract.

Before moving on, identify the first and second coordinate in this example and say what additional information you would need to interpret them as real measurements.

*Sources: PACK, LIN.*

## Slide 4 — Transpose changes orientation

The transpose symbol is a superscript T. It names an operation, not an exponent. For a column vector, transpose produces the corresponding row vector. For a matrix, it swaps row and column positions, reflecting entries across the main diagonal.

Our x has two rows and one column, so its shape is 2 by 1. After transposing, x transpose has one row and two columns. The values 2 and 3 have not changed. Their arrangement has.

Why care about the arrangement? Matrix multiplication has compatibility rules. The inner dimensions must agree. A 1 by 2 row multiplied by a 2 by 1 column is compatible because both inner dimensions are 2. The result has the outer dimensions, 1 by 1.

That gives us a quick way to catch mistakes before calculating. If the shapes do not fit the intended operation, an expression may be invalid or may describe a different result from the one you wanted.

The pack's informal rotation intuition can help with a simple vector, but the general definition is swapping row and column indices. Keep that more precise definition as you move to matrices later in the course.

*Sources: PACK, LIN.*

## Slide 5 — A dot product, one step at a time

We now use the pack's worked teaching example. The weight vector w contains 4 and minus 1. The input vector x contains 2 and 3. Both are columns. Transposing w lets us multiply a row by a column to obtain one number.

Take corresponding entries. Four times two gives eight. Minus one times three gives minus three. Adding those products gives five. The negative sign matters because the second coordinate reduces the sum rather than increasing it.

In a simple model, this can be interpreted as a weighted combination of inputs. But be cautious about saying that a coefficient measures how much a model cares about a feature. Its size depends on the feature's scale and the rest of the model. A large coefficient is not automatically evidence of causal importance.

The transferable method is pairing, multiplying and adding. The dimension check explains why the result is a scalar. This example already appears in the teaching section of the pack. Your separate worksheet uses its own values, so work through that independently when its assessment status and permitted help are clear.

*Sources: PACK, LIN.*

## Slide 6 — Loss assigns a cost to mismatch

A loss function assigns a numerical cost to some form of mismatch. In a learning problem, the mismatch might compare predictions with target values. The teaching function here is simpler: L of w equals the square of w minus five.

At w equals zero, the difference is minus five and the square is twenty-five. At three, the square of minus two is four. At four, the square of minus one is one. At five, the difference and the loss are both zero. These are the values already supplied in the pack.

The example helps us see what it means to search for a parameter with low loss. It does not describe a complete training problem, because we have not specified data, a prediction rule or an evaluation procedure.

In a real learning task, reducing loss on the training examples is only part of the objective. We also care about performance on relevant new cases. A model can fit familiar data while failing elsewhere. Keep that distinction in mind now; later weeks will make it more precise through evaluation and generalisation.

*Sources: PACK, NUM.*

## Slide 7 — Gradients describe local change

Imagine being on a hillside in fog. You can sense the nearby slope without seeing the whole landscape. That is the useful part of the pack's gradient analogy: local information can guide a small move even when the global structure is unknown.

For one parameter, a derivative describes the local rate of change. With several parameters, the gradient collects the corresponding partial derivatives. Moving against the gradient can reduce a differentiable loss if the step is suitably chosen.

Read the diagram from left to right. On the left side of the valley, the curve slopes downward as w increases. A move to the right can therefore reduce loss. The picture is schematic rather than a measured graph or a calculation of exact training steps.

A large step can overshoot. A zero gradient can occur at a point that is not a global minimum. Real optimisation problems can have much more complicated shapes than this simple valley.

For Week 1, aim to explain what information the slope provides and why step size matters. You will learn the calculation and assumptions more fully when calculus and optimisation become the central topic.

*Sources: PACK, NUM.*

## Slide 8 — The condition changes the population

Conditional probability asks about a proportion within a specified group. The phrase given tells us which group we are considering. That is why reversing the condition usually changes the question.

P of flagged given fraud asks: among fraudulent transactions, what proportion does the detector flag? P of fraud given flagged asks: among flagged transactions, what proportion is actually fraudulent? Those groups can have very different sizes.

It helps to translate the notation into counts before using a formula. Draw a table with actual status on one axis and the detector's output on the other. Then identify the denominator for the question you want to answer.

The next slide reuses the pack's hypothetical fraud data. No number is a claim about the performance of a real product. We use the example because it makes the population shift visible.

Before you continue, point to the words that determine the denominator in each expression on the slide. If you can state the relevant group in plain English, you have already avoided one of the most common probability mistakes.

*Sources: PACK, PROB.*

## Slide 9 — The base rate changes the counts

Start with the base rate: one percent of ten thousand transactions gives one hundred fraud cases. That leaves nine thousand nine hundred legitimate cases. The groups are very different in size.

The detector flags ninety-five percent of the fraud cases, producing ninety-five true alerts and leaving five fraud cases unflagged. It also flags five percent of the legitimate cases. Five percent of nine thousand nine hundred is four hundred ninety-five. Those are false alerts.

Adding the flagged groups gives five hundred ninety alerts in total. The unflagged groups contain five fraud cases and nine thousand four hundred five legitimate cases. Check that the table totals still add to ten thousand.

This is the base-rate effect in counts. A small error rate applied to a large population can produce more cases than a high detection rate applied to a rare population. Nothing mysterious has happened; the denominators differ.

We can now answer the practical alert question by using the flagged column as the population. Do not return to the full set of transactions for that denominator, because the question already tells us that an alert occurred.

*Sources: PACK, PROB.*

## Slide 10 — What does a positive alert mean?

We are now conditioning on the fact that the detector flagged a transaction. That means our relevant population is the five hundred ninety alerts. Ninety-five of those are fraud, so the proportion is ninety-five divided by five hundred ninety, approximately sixteen point one percent.

This is often called precision or positive predictive value in the specified setting. It does not contradict the ninety-five percent detection rate. That rate conditions on actual fraud, while precision conditions on an alert.

There is a useful detail in this particular toy example. Overall accuracy is the proportion of all correct classifications: ninety-five true positives plus nine thousand four hundred five true negatives, divided by ten thousand. It happens to equal ninety-five percent too. That numerical coincidence does not make accuracy and sensitivity the same measure.

A bare percentage therefore needs a definition and a population. When the event rate changes, the interpretation of an alert can change even if the conditional detection and false-positive rates remain fixed. Before trusting a metric, ask what is in its numerator, what is in its denominator and which setting produced it.

*Sources: PACK, PROB.*

## Slide 11 — Explain before calculating

Take a few minutes to answer the questions aloud. Your explanation can be short, but it should connect the notation to a meaning. For a vector, discuss the order and interpretation of coordinates. For the dot product, connect the pairing-and-summing operation to a scalar result.

For the gradient, describe local change rather than claiming it reveals the entire loss surface. For conditional probability, identify the group introduced by the condition before you decide on a denominator.

If one answer is unclear, return to its specific teaching example. This is usually more effective than rereading the whole tutorial without a question in mind. You can also explain the example using ordinary words first, then reconnect the notation.

These prompts are formative. Viewing the deck does not show that you have mastered the concepts, and the transcript cannot observe your answers. Keep a note of where your explanation breaks down. That gives a later tutoring session something concrete to diagnose while preserving your independent work on the worksheet.

*Sources: PACK, CUR.*

## Slide 12 — A foundation for later weeks

This tutorial introduces language you will see repeatedly. You do not need to turn it into a separate intensive mathematics course during Week 1. Instead, make sure you can recognise each object and describe why it appears in an AI explanation.

Sets connect directly to the week's classification theme. Vectors give us a compact way to represent ordered quantities. Transpose and dimensions help us check operations. Loss and gradients begin the story of parameter adjustment. Conditional probability explains why a detector's output needs to be interpreted against the right population.

For reference, the author-hosted Deep Learning textbook has useful introductory sections. Use sections 2.1 and 2.2 for notation and vector operations, the relevant parts of chapter 3 for conditional probability, and section 4.3 for gradient-based optimisation. These are targeted references, not a request to read three complete chapters now.

Return to the student pack with a list of specific uncertainties. Complete independent exercises only within the declared assessment contract and help rules. If a concept is still unclear, ask for a prerequisite explanation or separate practice activity. The aim is steady understanding that supports the full course, rather than a rushed appearance of fluency.

*Sources: LIN, NUM, PROB, CUR.*

## Sources and access notes

### PACK

CURRICULUM: Student Pack.md, Week 1-Sem1, supplied local lecture content. Teaching material, not a frozen assessment contract.

### CUR

CURRICULUM: programme.json v1.0.0, S1-W01. LO1: Defend an operational definition of AI. LO2: Distinguish symbolic, statistical, discriminative and generative systems.

### LIN

EXTERNAL-RESEARCH: Goodfellow, Bengio and Courville (2016), Deep Learning, chapter 2, sections 2.1–2.2. https://www.deeplearningbook.org/contents/linear_algebra.html . Author-hosted textbook chapter accessed 2026-10-05. Supports notation and dot products. Numerical examples are from the pack.

### NUM

EXTERNAL-RESEARCH: Goodfellow, Bengio and Courville (2016), Deep Learning, chapter 4, section 4.3. https://www.deeplearningbook.org/contents/numerical.html . Author-hosted textbook chapter accessed 2026-10-05. Supports derivative/gradient intuition. Toy loss comes from the pack.

### PROB

EXTERNAL-RESEARCH: Goodfellow, Bengio and Courville (2016), Deep Learning, chapter 3, conditional probability and Bayes rule. https://www.deeplearningbook.org/contents/prob.html . Author-hosted textbook chapter accessed 2026-10-05. Counts are hypothetical teaching data from the pack, not measured detector performance.
