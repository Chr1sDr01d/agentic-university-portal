# What counts as AI?

## Companion lecture transcript

Semester 1, Week 1 · Self-study edition · Curriculum v1.0.0

This is a written lecture script, not a transcript of a recorded event. Read it alongside the matching slide numbers. The same narration is in the PowerPoint speaker notes. Examples are teaching material, not an assessment answer key.

## Slide 1 — What counts as AI?

Welcome to Week 1. The question in our title looks simple, but it contains several different questions. Are we asking whether a machine behaves intelligently, whether its internal processes resemble human thought, or whether it has experiences and understanding? Those questions require different kinds of evidence.

Our aim is to make those distinctions useful. By the end, you should be able to defend a definition rather than merely repeat one, and explain what symbolic, statistical, discriminative and generative mean. We will build those ideas in stages and use small examples to test them.

Read this transcript alongside the numbered slides. When you reach a pause, try explaining the idea aloud before continuing. The suggested 70 minutes includes reading, thinking and revisiting difficult points. It is not a claim that this script contains 70 minutes of continuous speech. You do not need to solve the student pack's assessed work while following the lecture.

*Sources: PACK, CUR.*

## Slide 2 — Your starting definition

Before we introduce textbook categories, write your own definition. Avoid searching for the right phrase. We want to expose your current assumptions so that you can examine them.

Suppose someone says a system is intelligent because it performs a task better than they can. That is a statement about comparative performance. It does not yet explain what feature of the task matters. Speed, memory, adaptation and reasoning are different capabilities. A definition based on surprise also changes when a technology becomes familiar.

Try making your criterion more specific. You might require reliable performance when the input changes in a meaningful way, for example. That still needs clarification: which changes count, and how much reliability is enough? This is exactly the work an operational definition requires.

Pause here and write one sentence. Under it, write a possible observation that would make you reconsider. Keep both lines. We will return to them later. This is a private formative exercise, so an imperfect first attempt is useful evidence for your own learning, not a reason to search for a model answer.

*Sources: PACK, CUR.*

## Slide 3 — What you should be able to explain

There are two official outcomes for this week. The first is to defend an operational definition of AI. Defend does not mean insist that your definition is the only possible one. It means state a criterion, apply it consistently and acknowledge what it leaves unresolved.

The second is to distinguish four terms that appear throughout the course: symbolic, statistical, discriminative and generative. A common mistake is to arrange all four along a single line, as though each were a more advanced version of the previous one. They describe different aspects of a system.

The rest of the pack introduces rational agents, philosophical arguments and some mathematical language. Those ideas support the two outcomes. They do not silently introduce additional assessment requirements. You will meet many of them again in later weeks with more formal detail.

As you study, aim for explanations that include a reason. If you can only name a category, ask yourself what observation or design feature would justify that name. That extra step turns vocabulary recognition into understanding.

*Sources: CUR.*

## Slide 4 — An operational definition

Operational means that a concept has an application procedure. If two people apply your definition, they should at least understand why they disagree. A phrase such as “acts intelligently” does not help much unless we explain what intelligence looks like in the task.

The supplied pack starts with a broad working idea: AI concerns systems that perform tasks associated with human intelligence. This is a useful orientation, but it leaves the boundary open. Human association alone does not tell us which mechanisms or levels of competence are necessary.

Consider the toy criterion on the slide: a system adapts after feedback. This is deliberately incomplete. A very simple adjustment procedure could satisfy it. If your intention was to require something richer, you now have a reason to refine the criterion. Perhaps you care about transfer between situations or the kind of information the system uses. Each refinement brings assumptions.

The point is not to adopt this toy definition. It is to see the method: propose a criterion, look for a counterexample and revise or defend the boundary. That method will help you construct your own argument without relying on a supposedly official list of intelligent objects.

*Sources: PACK.*

## Slide 5 — Four approaches to intelligence

Russell and Norvig organise approaches around two distinctions. One asks whether the target is thought or action. The other asks whether the standard is human behaviour or an ideal of rationality.

Thinking humanly connects AI with the study of cognition. We would need evidence about how people actually process information. Acting humanly focuses on behaviour, which is why the Turing Test belongs naturally in that part of the table.

Thinking rationally emphasises valid reasoning. If the premises and inference rules are appropriate, conclusions should follow correctly. Acting rationally focuses on selecting actions relative to a goal and the available evidence. It can include uncertainty and consequences as well as logical inference.

These approaches overlap, but they are not interchangeable. People can make systematic mistakes, so human resemblance does not guarantee rational performance. Conversely, a method might choose effective actions through a process quite unlike human thought.

When reading an AI claim, ask which cell the author is using. Evidence for good task performance cannot automatically establish a claim about human-like internal processes. That mismatch between claim and evidence will be a recurring theme in the course.

*Sources: PACK, AIMA.*

## Slide 6 — Algorithms, automation and learning

The words algorithm, automation and machine learning often get mixed together because one application may involve all three. Separating them helps us avoid judging a system by its interface.

Imagine a community event receives registrations. A program sorts names alphabetically. We have specified a procedure, and the computer can perform it automatically. Now imagine another component estimates likely attendance using previous registration records. That component may fit a model from data. It still uses algorithms, and it can also run automatically, but its predictive relationship comes from a learning process.

Notice that “automatic” does not tell us which of those mechanisms is present. It tells us something about human intervention in the workflow. Similarly, saying that a system uses an algorithm is too broad to establish that it belongs to a particular AI category.

This distinction prevents a common shortcut: treating every useful or autonomous-looking piece of software as evidence of learning. Ask how the behaviour is produced. Did someone specify the transformation directly? Did a training process estimate parameters? Do explicit reasoning rules operate over represented knowledge? Those are questions about mechanisms rather than marketing labels.

*Sources: PACK.*

## Slide 7 — AI includes more than learning

The pack uses a useful introductory containment picture: AI includes machine learning, machine learning includes neural-network methods, and deep learning develops networks with multiple layers. The value of this picture is that it prevents us from equating the whole field with its currently prominent techniques.

Search and logical inference can solve important problems without learning parameters from examples. A planning method may explore possible action sequences using a model of consequences. A knowledge-based system may derive conclusions from explicit statements and rules. These are central parts of the course, not historical footnotes.

We also need to be careful about generative AI. Generative describes a modelling task or capability, not a requirement to use a deep network. Some generative models are much simpler. Conversely, a deep network can perform a discriminative task such as assigning a label.

The important habit is to ask one question at a time. Is the system learning from data? What model family does it use? What task does that model perform? Keeping those questions separate gives you a more informative description than placing everything into a single chain of fashionable terms.

*Sources: PACK.*

## Slide 8 — Symbolic and statistical methods

Consider arranging seating for a community event. One piece of knowledge might be a strict rule: two particular guests cannot sit at the same table. A symbolic representation can express that relation directly. A search procedure could then explore arrangements that satisfy the constraints.

Another piece of information is uncertain: will each registered guest actually attend? A statistical model might estimate attendance probabilities from historical records. Those estimates do not replace the seating rule. They provide a different kind of information.

A complete system can combine them. It might use statistical estimates to plan capacity while using explicit constraints to ensure acceptable arrangements. This is why symbolic and statistical should not be treated as mutually exclusive labels for every application.

Each approach has limitations. Explicit rules can omit relevant conditions or encode incorrect assumptions. Statistical estimates can fail when training records do not represent the situation of interest. Neither label guarantees transparency, accuracy or intelligence.

A good explanation identifies the represented knowledge, the operation performed on it and the evidence behind it. “It uses rules” and “it uses data” are starting points. The next question is how those rules or data affect the actual decision.

*Sources: PACK.*

## Slide 9 — Discriminative and generative models

Imagine a collection of leaf images. In one task, we show a model an image and ask for the species label. A discriminative model learns how the input relates to the target label. It might estimate the probability of each label given the image, or learn a decision boundary directly.

In another task, we want a model of what leaf images look like so that we can generate new examples. That is a generative modelling task. The model represents a distribution over data, and sampling from that distribution produces examples.

This distinction is more precise than saying “one classifies and the other creates.” A generative model can help with classification, and some models generate data conditional on an instruction or label. The fact that a model receives an input therefore does not settle the question. We need to examine the training objective and the distribution it represents.

The illustration simplifies both workflows. It is a conceptual diagram, not the architecture of a particular product. Try explaining why the same model family could support different tasks. That will help you keep modelling objective separate from whether a method uses neural networks, explicit symbols or some combination.

*Sources: CUR.*

## Slide 10 — Three questions about one system

We can now combine the vocabulary without confusing it. Suppose a model uses learned parameters to generate leaf images. Statistical tells us something about the mechanism. Generative tells us about the modelling task. Specialised in leaf images tells us about the scope of its demonstrated capability.

None of these labels logically supplies the others. A statistical method need not generate data. A generative method need not have broad competence. A symbolic component may sit inside a larger system that also uses learned models.

This is similar to describing a vehicle by its engine, its purpose and the terrain it can handle. Those descriptions are related, but one does not substitute for the others. The analogy is useful only for separating axes, not as an explanation of computation.

When you encounter a claim such as “this is a neural system, therefore it understands,” notice the jump. A fact about implementation has been used to assert a fact about mental properties. Additional argument and evidence would be needed.

Pause and describe an invented system using these three questions. Keep it separate from the systems in your independent lab. The aim is to practise a clear descriptive method before applying it to assessed material.

*Sources: CUR, PACK.*

## Slide 11 — Narrow capability, AGI and strong AI

Narrow AI refers to competence within a limited task or domain. The boundaries need to be stated: a system might perform many variations of one task while struggling with a small change outside that range. Breadth is an empirical question about where capability transfers.

AGI is commonly used for a proposed form of broad, transferable cognitive competence. The definition and measurement criteria are contested. In this lecture we use the term to distinguish a scope claim from success on one task. We are not declaring that a particular current system meets it.

Strong AI has another important meaning in philosophical discussions, especially Searle's. It concerns whether an appropriately programmed computer literally has understanding or other mental states. Weak AI can instead describe computation as a useful tool for modelling cognition without making that assertion.

Some writers use strong AI loosely as a synonym for AGI. That creates confusion because broad competence and consciousness are not the same proposition. You can discuss one without having settled the other.

When you read these terms, check the author's definition before arguing about the conclusion. Much apparent disagreement comes from using one phrase for different claims.

*Sources: CUR, SEA.*

## Slide 12 — A history of changing approaches

This brief history is a map, not a complete chronology. In 1950, Turing published a discussion of machine intelligence that used an imitation game to make the question more concrete. The 1955 Dartmouth proposal planned a summer project in 1956 and used artificial intelligence to name a research programme.

Neither moment created all the underlying ideas. Logic, probability, computation, control and the study of cognition supplied important foundations. Later periods saw changing emphases, including knowledge-based expert systems, statistical learning and deep neural networks.

It is tempting to tell this as a replacement story: an old approach failed, so a new one took over. That is too simple. Different methods solve different parts of a problem, and techniques continue to coexist. A learned model can feed information to a search procedure. A statistical prediction can operate inside an explicit decision process.

For your purposes, the historical lesson is methodological. Claims about intelligence have always depended on what could be demonstrated and what researchers expected those demonstrations to imply. Keep the distinction between a research ambition and an observed result clear. We will use the same distinction when reading modern claims.

*Sources: TUR, DAR, AIMA.*

## Slide 13 — AI winters and the evidence gap

The term AI winter refers to periods when confidence and support contracted after expectations were not met. Historical accounts differ in where they place the boundaries, so we should avoid treating the field as a perfectly regular cycle.

For this course, the important issue is the gap between demonstration and generalisation. A system can perform well in a carefully chosen setting without meeting a much broader promise. Data availability, computing resources, representation choices and the structure of the problem all matter.

Imagine an event-planning model evaluated only on registrations from events similar to its training records. That result may support a useful but limited claim. It does not by itself show that the model works for a different population or a different type of event. This hypothetical example illustrates the logic of the evidence gap, not a historical incident.

A responsible claim identifies the conditions under which it holds. It also says what remains untested. The lesson is not to dismiss ambitious research. It is to keep ambition separate from evidence so that useful progress does not become an unjustified statement of universal competence.

*Sources: CUR, AIMA.*

## Slide 14 — The Turing Test

Turing's imitation game replaces an extremely broad question about whether machines can think with a more concrete situation involving communication. In the simplified version used here, an interrogator exchanges text and attempts to distinguish a human from a machine.

This is useful because we can describe behaviour and a test procedure. But the conclusion must remain proportional to the observation. Success tells us something about the machine's conversational performance under those conditions. It does not logically settle every question about intelligence.

Consider the difference between recognising that an answer is convincing and establishing that the system has subjective experience. Those are different evidential tasks. A conversational test may be relevant to a philosophical argument, but it does not make the argument unnecessary.

The simplified classroom version also leaves out details of Turing's original discussion. Read the primary text to see how he frames the problem and considers objections.

Pause here: state one conclusion that the test could reasonably support and one stronger conclusion that would need additional premises. The aim is to practise disciplined inference, rather than to decide the entire philosophy of mind in one slide.

*Sources: PACK, TUR.*

## Slide 15 — The Chinese Room

Imagine a person who does not understand Chinese receives Chinese symbols and follows an instruction book to produce appropriate responses. From outside, the exchange may appear competent. Searle asks whether manipulating symbols in this way is sufficient for understanding.

The force of the example comes from separating the outward performance from the mental state attributed to the person inside. However, that does not end the discussion. A systems reply argues that the relevant candidate for understanding may be the complete arrangement, including the instructions and their operation, rather than the person considered alone.

We should therefore present the Chinese Room as a philosophical argument with contested premises. It is not an experiment that directly observes whether a computational system has a mind. Accepting or rejecting the conclusion requires examining what counts as understanding and what the scenario establishes.

The connection to the previous slide is straightforward: behaviour is evidence, but the interpretation of that evidence can require additional assumptions. Your task as a reader is to identify the precise claim and the step where the conclusion goes beyond what is directly observed. You do not need to adopt Searle's position to explain it accurately.

*Sources: PACK, SEA.*

## Slide 16 — Fluent language and factual evidence

A simplified language model assigns probabilities to sequences of tokens. Tokens are units of representation used by the model; they are not always whole words. Learning to predict text can support useful language capabilities, but a likely continuation and a verified factual statement are different things.

Suppose a question contains an invented award or event. Its grammatical form may strongly suggest how an answer should continue. A fluent completion can accept the premise and elaborate on it, even when the premise is false. That is why a factual error is not simply equivalent to failing at the statistical prediction task.

This description is deliberately incomplete as an account of a deployed assistant. Later training, retrieval, prompts and tools can change behaviour. They can help the system obtain evidence and check claims. Their presence still does not make every generated sentence correct.

For study, treat fluency as a property of expression. Evaluate a factual claim using an appropriate source and inspect whether the source actually supports it. The same habit applies when you use these lectures: distinguish conceptual explanation, a hypothetical example and a reported empirical finding.

*Sources: PACK.*

## Slide 17 — A definition you can defend

Return to the sentence you wrote near the beginning. You now have more precise distinctions available. You may want to keep the definition, narrow it or replace it. The important thing is to explain the reason for your choice.

Look for hidden substitutions. Did you use learning as a synonym for intelligence? Did successful output become a claim about understanding without an argument? Did you infer broad competence from a bounded example? Each of those moves might be defensible in a larger argument, but none should pass unnoticed.

Now create an independent boundary case of your own. Explain how the criterion applies and what information would be missing. This exercise is separate from the systems listed in the student pack's investigation. Do not fill in that investigation by copying a lecture example.

Finally, describe a hypothetical system using the separate axes of mechanism, modelling task and scope. If you can do that in ordinary language, the vocabulary is becoming useful. If you cannot, return to the leaf and event-planning examples before moving on. A specific uncertainty is more useful than memorising a definition you cannot apply.

*Sources: CUR.*

## Slide 18 — Reading with a purpose

Use the readings to deepen the questions we have raised, rather than trying to collect quotations that sound authoritative. In AIMA's introduction, compare the different approaches to defining AI. In the history section, notice how methods and expectations change over time.

For Turing, focus on why he reframes the question and what the proposed game is intended to accomplish. For Searle, identify the exact claim about understanding and the assumptions behind the thought experiment. You can explain an argument accurately while disagreeing with it.

A useful reading note is short: state the central claim in your own words, give one reason offered in support and record a limitation or question. Keep enough bibliographic detail to find the passage again. Do not invent page references you have not checked.

The next lecture develops rational action, one of the approaches introduced here. It will show why objectives, uncertainty and available information matter. Keep your current definition nearby, because the agent perspective may give you a reason to refine it again.

*Sources: AIMA, TUR, SEA.*

## Sources and access notes

### PACK

CURRICULUM: Student Pack.md, Week 1-Sem1, supplied local lecture content. Teaching material, not a frozen assessment contract.

### CUR

CURRICULUM: programme.json v1.0.0, S1-W01. LO1: Defend an operational definition of AI. LO2: Distinguish symbolic, statistical, discriminative and generative systems.

### AIMA

EXTERNAL-RESEARCH: Russell and Norvig, Artificial Intelligence: A Modern Approach, 4th ed. Publisher/author contents verified 2026-10-05, https://aima.cs.berkeley.edu/contents.html . Sections 1.1, 1.3, 2.1–2.2. Contents inspected; full textbook not accessed in this session. Explanations draw on the supplied pack.

### SEA

EXTERNAL-RESEARCH: John Searle (1980), Minds, brains, and programs, Behavioral and Brain Sciences 3(3), 417–424. https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/abs/minds-brains-and-programs/DC644B47A4299C637C89772FACC2706A . Publisher abstract/record accessed 2026-10-05; not full text. Chinese Room summary follows supplied pack. Philosophical argument, not empirical proof.

### TUR

EXTERNAL-RESEARCH: Alan Turing (1950), Computing Machinery and Intelligence, Mind 59(236), 433–460. DOI 10.1093/mind/LIX.236.433. https://academic.oup.com/mind/article/LIX/236/433/986238 . Publisher record accessed 2026-10-05. Reading focus: opening imitation-game argument. Explanation follows supplied pack, not a claim of full-text review.

### DAR

EXTERNAL-RESEARCH: McCarthy, Minsky, Rochester and Shannon (1955), A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence. Author archive, https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html . Proposal text accessed 2026-10-05. Primary historical document, not peer-reviewed experimental evidence.
