# Aging and biological pattern decoding

[Research program](https://dmsinstitute.org/research/aging/) · [Submit a result](../../CONTRIBUTING.md) · [Results](../../results/aging/)

When tissue repair declines, can we tell whether the tissue has lost information about its previous organization or lost the capacity to use that information? Start with a synthetic example. No biological samples or special software are needed.

## AGE-1a · Separate memory loss from repair failure

Run `python3 projects/aging/starter.py` from the repository root. Each target is a binary grid. One model loses bits during storage. The other retains the target but flips the same bits during reconstruction. The endpoint alone cannot tell the models apart.

**Check** Reproduce equal reconstruction scores and different memory scores. Add a third case where both stages fail independently. Show what happens when two errors cancel at a site. Report results across at least three seeds and give a counterexample to the claim that poor decoding always proves memory loss.

## AGE-1b · Is the retained information used?

Add a model that retains a readable pattern but reconstructs from a separate cue. Swap stored states between matched pairs and leave the cue fixed.

**Check** Report the change in reconstruction accuracy for both a model that reads memory and one that ignores it. Include identical-state swaps as a negative control. Never pass the target to the reconstruction function.

## AGE-2a · Test anatomical memory across growth cycles

Model a branching structure, disturb one site, then remove all transient branches. Regrow it from a declared persistent state. Compare a geometry-only model with one retaining a local signal. The [historical antler study](https://doi.org/10.1002/jez.1401590302) motivates the question. It does not establish a general mechanism.

**Check** Keep disturbance coordinates exclusively in the scorer after shedding. On unseen shapes, report location error, persistence over cycles and false branches in undisturbed controls. Repeat with the persistent state erased.

## AGE-2b · Test a bioelectric explanation against local damage

Build a synthetic comparison with separate variables for initial injury, tissue condition, electric field and subsequent repair. Compare cases where the field affects repair and where tissue condition affects both. The [human wound study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3228273/) motivates this distinction.

**Check** Hold out entire simulated individuals. Compare prediction errors with and without the field. Give an example where prediction improves even though the field has no causal effect. Distinguish extracellular field strength in V/m from membrane voltage in V.

These tests measure properties of models. They cannot establish a cause of human aging or the efficacy of a treatment.
