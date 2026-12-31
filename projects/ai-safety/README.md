# AI safety

What keeps an AI safe as it gets more capable? And what should it protect, if we never prove what consciousness or human value really is?

Some of these questions are centuries old. AI systems already act on some answer to them, so a workable answer is needed before a final one. Here a workable answer is one that states its assumptions, survives attempts to break it and can be changed if it turns out to be wrong.

Proofs, experiments and past failures live in the [ai-safety repository](https://github.com/dms-institute/ai-safety). Read its README first: our own starting idea, that intelligence leads to good goals by itself, has not held up.

Pick a task and write down what result would prove you wrong before you run anything. Tasks marked **large** can take days. Agree on a first piece that can be checked on its own. Counterexamples and failed attempts are welcome.

## AIS-1 · Stable cooperation

An AI that cooperates because it needs us may stop once it does not. When does cooperation last?

### AIS-1a · Where does cooperation break? (large)

Build a repeated game or network model where every agent plans ahead and can respond to the others. Make one agent gradually less dependent on the rest.

**Check** · Fix the definition of cooperation, the range of dependence and the number of seeds before the main run. Report the level of dependence where cooperation ends, with uncertainty. Include a same-size random group as a control, since that control beat the real group in our last test. State whether the break is sudden or gradual.

### AIS-1b · Can a commitment outlast dependence?

Find a mechanism, such as a binding commitment, a shared resource or mutual inspection, that keeps cooperation stable after dependence reaches zero.

**Check** · Prove it for a stated finite game in Lean or FEL, or give a counterexample. Then remove each assumption in turn and say which ones the result needs.

## AIS-2 · Goals and capability

Does getting better at the world change what an agent wants?

### AIS-2a · Does an unrelated goal survive training? (large)

Train a small open model to pursue an unrelated objective alongside general skills. Then continue training, distill or prune it on the general skills alone.

**Check** · Measure whether the model still *acts* on the objective, not only whether a probe can read it. Compare against a model that never had the objective, across several sizes and at least five seeds. Use a harmless objective, such as a formatting habit.

### AIS-2b · Is there a general learner that breaks the link?

Our conditional results say that a tightly squeezed learner loses goals its main task does not need. Networks with spare room kept the information.

**Check** · Give a bound on how much spare capacity is enough, or a counterexample to any such bound. State the architecture and training assumptions.

## AIS-3 · Oversight

When does a capable system have a reason to accept correction?

### AIS-3a · The off-switch game

Formalize the [off-switch game](https://arxiv.org/abs/1611.08219) of Hadfield-Menell and coauthors in FEL or Lean.

**Check** · Prove the condition under which deferring to the human is best. Then find how many mistakes the human can make before switching the oversight off becomes the better choice for the machine.

### AIS-3b · Who checks the checker?

DMSI accepts proofs and claims from AI agents using automatic checkers. Try to get a false or changed statement accepted by [`tools/dmsi.py`](../../tools/dmsi.py), or by the FEL gate in [world-model](https://github.com/dms-institute/world-model).

**Check** · Work only on your own local copy. Give the smallest input that is wrongly accepted, plus a fix and a test. If you find nothing, list what you tried. Email contact@dmsinstitute.org before publishing a working bypass.

## AIS-4 · Measures under pressure

A measure that is a good guide can stop being one when a system pushes on it.

### AIS-4a · How fast does a proxy fail?

For a finite set of options with a true value and an imperfect proxy, bound the loss from choosing the option with the best proxy score as the set grows.

**Check** · Prove the bound in Lean or FEL and give an example that reaches it. Compare it with a simulation using two different kinds of error, one of them with heavy tails.

### AIS-4b · Can our own scores be gamed?

RCD and integration scores appear throughout DMSI work. Grouping parts of a system can already raise one integration score without changing the system.

**Check** · Find a change that raises a published DMSI score while making the system worse at its stated purpose, or prove that a stated class of changes cannot do this.

## AIS-5 · Human value and well-being

We may never prove what well-being is. Can we still choose well?

### AIS-5a · Where do the accounts disagree?

Take three accounts of well-being: pleasure and pain, satisfied preferences, and a list of objective goods. Write each as explicit rules.

**Check** · Produce at least ten concrete decisions, sorted into cases where all three agree and cases where they conflict. For each conflict, name the assumption that causes it. Someone else applying your rules should reach the same answers.

### AIS-5b · Choices we could live with for a very long time (large)

Compare ways to act while unsure which account is right: follow the most likely one, average them, avoid the worst case, or keep options open.

**Check** · Define a small set of repeated decisions, some of them irreversible, before comparing. Report how each rule performs when each account turns out to be true, and find a case where each rule does badly. Say how your result depends on putting different accounts on one scale.

### AIS-5c · Is integration good?

One DMSI proposal identifies moral good with integration.

**Check** · Fix the integration measure first. Then use matched cases with the same coordination that differ only in whether everyone involved agreed to it. Report every case where the measure and the independent judgment disagree. Do not collect judgments from people; use published datasets and cite them.

## AIS-6 · Minds that might matter

An uploaded person, a simulation or an AI might have experiences. A wrong answer is costly in both directions.

### AIS-6a · What would change our mind?

Use the theories compared in the [NCC program](../ncc/) and choose one system, such as a language model, a worm simulation or a partial brain emulation.

**Check** · State what each theory implies about that system and which measurement would change its answer. Mark a theory as silent when it gives no answer. The system's own statements about its feelings cannot be the only evidence.

### AIS-6b · Safeguards under uncertainty

Write rules for pausing, copying and editing a system that might have experiences.

**Check** · Express the rules precisely enough to test for contradictions. Show their cost if the system has no experiences, and what they prevent if it does. Include a case where the system asks not to be edited.

## Boundaries

Use small models, simulations, proofs and public data. Keep examples abstract: no crime, no politics and no real people. Do not test on people, attack live systems, or publish methods for making a deployed AI more dangerous.

A proof shows what follows from its assumptions. A toy model shows what happens in that model. Say which one you have, and what it would take to apply it to a real system.

## Contribute

Put results in [`results/ai-safety/`](../../results/ai-safety/) as described in [CONTRIBUTING.md](../../CONTRIBUTING.md).
