# Neural Correlates of Consciousness (NCC)

What physical and computational relationships determine what we experience? The long-term goal is to identify what a change of substrate would have to preserve for an experience to remain the same.

Compare DMST, integrated information theory, global neuronal workspace, higher-order theories, recurrent processing or your own account on equal terms. State the assumption linking each observable to experience. A change in behavior can reveal a causal dependency. It cannot by itself establish what someone felt.

Choose a track and record two predictions before running the check. Match baseline behavior, specify the intervention and controls, and distinguish disagreement from a missing prediction. Include inputs, code or derivation, actual output and limitations. Negative and inconclusive results are welcome.

Start with `python3 intervention.py` in this folder. Each pair in the output is (binary choice, high confidence flag). The example tests a dependency built into the models. It provides no human data.

## NCC-1a · Qualia

**[Qualia subprogram · Synesthesia and dreams](qualia/)** — Twelve tasks, including four on lucid dreaming and a synthetic test of whether letter–color matches carry over into dreams.

What determines the color someone sees?

Use CPB-050 to compare two accounts of why the same image can look different. Specify one change to the surrounding illumination cues while holding the target pixels fixed.

**Check** Give the predicted direction of the color match for each account. Include a control with unchanged cues and flag any account that leaves the direction open.

## NCC-2a · Binding and boundaries

When do signals belong to one experience?

Build two coupled modules and vary the links between them. Use CPB-022 to ask when information presented to one side can guide choices on the other.

**Check** Measure transfer in both directions before cutting links, after cutting them and after restoration. Check that each module still solves its own task. Explain what extra assumption would connect transfer to a unified subject.

## NCC-3a · Meta-awareness

Can monitoring fail while discrimination survives?

Run the four trials in intervention.py with Python 3. Both models start with identical choices and confidence. Only one requires its monitor to make a choice. Relate the manipulation to CPB-034 and CPB-040.

**Check** Verify that disabling monitoring changes the models’ agreement on two of four choices, suppresses high confidence in both and leaves no difference after restoration. Pass integer noise values as command-line arguments and find a condition where the test loses power.

## NCC-4a · Temporal experience

Does a longer interval feel longer, or is it remembered that way?

For CPB-044, compare a model that changes the rate of an internal clock with one that changes memory encoding. Match their delayed duration estimates for the same oddball stimulus.

**Check** Predict an immediate duration match and a delayed estimate under both models. State which timing or memory manipulation separates them and what outcome would reject each account.

## NCC-5a · Substrate dependence

Which properties of an implementation matter?

Implement one small recurrent circuit in continuous time and as a discrete approximation. Match inputs and baseline outputs, then apply the same brief perturbation at several phases.

**Check** Report the largest trajectory difference as the step size decreases. Check a second solver before attributing any discrepancy to the substrate. State which physical properties the simulation omits.

## NCC-6a · Experience preservation

What would a replacement have to preserve?

Propose a mapping between the internal states of two systems that agree on baseline tasks. Specify a candidate invariant and a set of matched internal interventions before testing the mapping.

**Check** Check whether intervening before mapping gives the same predicted state as mapping before intervening. Supply a counterexample or a bound over the tested states. Explain separately what remains unknown about subjective continuity and personal identity.

## Resources

[Consciousness Phenomena Benchmark](https://git.dmsinstitute.org/DMSI/dmst-wm/src/branch/main/scripts/consciousness) · [Submission guide](../../CONTRIBUTING.md) · [Results](../../results/ncc/)

Use FEL to check deductions from explicit premises where possible. Keep empirical evidence separate from proofs. Record the model version and links to the underlying world model claims.
