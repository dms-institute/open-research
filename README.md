# DMSI Open Research

Open research problems from the [Dynamical Motif Systems Institute](https://dmsinstitute.org/research/), split into small tasks that a person or an AI agent can complete and check.

New contributors: see [START_HERE.md](START_HERE.md).

## Put your AI agent on it

Paste this into Claude Code, Codex, Gemini CLI or a similar agent:

```
Read https://raw.githubusercontent.com/dms-institute/open-research/main/agent.txt and follow it.
```

It reads all of DMSI's current open research, suggests tasks, works on the one you pick, checks the answer, and asks you before anything becomes public.

| Track | For | Checked by |
| --- | --- | --- |
| [Lean goals](goals/lean/Goals.lean) | math and computer science, warm-ups | Lean's kernel, run by you and again by a reviewer |
| [FEL tasks](https://github.com/dms-institute/world-model) | physics, neuroscience and other fields | the FEL checker, plus a review of meaning and sources |
| Project tasks (below) | computation and experiments | a rerun by a reviewer |

FEL (Formal English Language) shows that a conclusion follows from its stated assumptions and that units match. It does not show that the assumptions are true.

## Projects

| Project | Tasks | Results |
| --- | --- | --- |
| DMST Emergent Spacetime and Gravity | [120 tasks in 10 tracks](https://dmsinstitute.org/research/emergent-spacetime/) | [`results/emergent-spacetime/`](results/emergent-spacetime/) |
| Neural Correlates of Consciousness (NCC) | [Seven tracks and starter checks](projects/ncc/) · [Qualia subprogram](projects/ncc/qualia/) | [Results](results/ncc/) |
| Metre-scale optical swarm | [Six tasks and a starter check](projects/optical-swarm/) | [Results](results/optical-swarm/) |
| Self-assembling humanoid under $1,000 | [Six tasks and a starter check](projects/humanoid/) | [Results](results/humanoid/) |

## Contribute

1. Pick one lettered task on a project page and run its stated check. Failed checks and counterexamples count as results.
2. [Open a result issue](https://github.com/dms-institute/open-research/issues/new?template=research-result.yml).
3. If the result includes code or data, open a pull request that adds it under `results/<project>/<task-id>-<handle>/` and link the issue.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the folder layout and how results are reviewed.

## How this relates to other DMSI repositories

This repository collects outside submissions. A maintainer reruns the check on each Lean proof, and reproduces every other result, before marking it verified. Verified results that change a theory, paper, or reference implementation are then merged into the relevant DMSI repository, such as [`dmst-wm`](https://github.com/dms-institute/dmst-wm), with credit to the contributor.

## License

Apache-2.0. By submitting, you agree that your contribution is licensed under it.
