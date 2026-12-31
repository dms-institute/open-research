# Neural Correlates of Consciousness (NCC)

What physical and computational relationships determine what we experience? The long-term goal is to identify what a change of substrate would have to preserve for an experience to remain the same.

Compare DMST, integrated information theory, global neuronal workspace, higher-order theories, recurrent processing or your own account on equal terms. State the assumption linking each observable to experience. A change in behavior can reveal a causal dependency. It cannot by itself establish what someone felt.

Choose a track and record two predictions before running the check. Match baseline behavior, specify the intervention and controls, and distinguish disagreement from a missing prediction. Include inputs, code or derivation, actual output and limitations. Negative and inconclusive results are welcome.

Start with `python3 intervention.py` in this folder. Each pair in the output is (binary choice, high confidence flag). The example tests a dependency built into the models. It provides no human data.

## NCC-1a · Qualia

**[Qualia subprogram · Synesthesia, dreams and meditation](qualia/)** — Sixteen tasks explore how experience changes across states. [Compare meditative emptiness, NDE void reports and visual experiences during breathwork](qualia/#meditation-the-void-and-breathwork).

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

## Free will and agency

You realize you’re dreaming. You decide to open a red door, reach for the handle and find it locked. Did you lose the ability to choose, or only the ability to get the outcome you wanted?

Test three capacities separately: choosing in response to reasons, revising an intention and recognizing an action as your own. The tests can distinguish mechanisms of agency. They leave open whether someone could choose differently under exactly identical conditions.

### NCC-7a · Does recognizing a dream change how you choose?

CPB-064 · CPB-084

In paired dream accounts or a simulation, keep the options fixed and vary a reason to choose one door over another. Compare choices before and after the dreamer recognizes the dream. One model predicts greater sensitivity to reasons after recognition. Another predicts only greater confidence in the choice.

**Check** · Score recognition, stated intention, attempted action, outcome and confidence separately. Compare the effect of changing the reason across states. Include transitions with no reported change in lucidity. Mark missing intentions as unknown. A before-and-after difference alone cannot establish that lucidity caused it.

### NCC-7b · Can reflection change a decision already in progress?

CPB-064

Build two agents with identical initial choices. Give both a late warning that the chosen route is blocked. In one agent the monitor can revise the plan. In the other it can only describe the plan.

**Check** · Cut the monitor’s feedback path while preserving its readout. Compare rerouting rates with and without the warning, then restore the path. Check that both agents still detect the warning and can use either route. Explain what would link the feedback mechanism to conscious reflection.

### NCC-7c · When does an action feel like mine?

CPB-065

Compare an account that attributes authorship from the initial intention with one that uses the match between expected and observed consequences. In synthetic trials, vary whether an action was self-selected and whether its outcome matched the prediction independently.

**Check** · Predict authorship ratings in all four conditions before examining any data. Include a self-chosen action that fails and an imposed action that succeeds. Report actual control and felt authorship separately.

## Resources

[Consciousness Phenomena Benchmark](https://git.dmsinstitute.org/DMSI/dmst-wm/src/branch/main/scripts/consciousness) · [Submission guide](../../CONTRIBUTING.md) · [Results](../../results/ncc/)

Use FEL to check deductions from explicit premises where possible. Keep empirical evidence separate from proofs. Record the model version and links to the underlying world model claims.
