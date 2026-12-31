# DMSI Open Research

The one place for open work at the [Dynamical Motif Systems Institute](https://dmsinstitute.org/research/): ideas, tasks and results. Problems are split into small tasks that a person or an AI agent can complete and check. Everything arrives as a pull request, so there are no issues to file.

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

## Research programs

<!-- programs:start -->
| Program | Research question or goal | Contribute |
| --- | --- | --- |
| [Aging and biological pattern decoding](https://dmsinstitute.org/research/aging/) | Can tissues retain information about a healthy shape but lose the ability to rebuild it? | [Tasks](projects/aging/) · [Results](results/aging/) |
| [Consciousness](https://dmsinstitute.org/research/consciousness/) | Compare theories against a common set of reported experiences. | [Explore](https://dmsinstitute.org/research/consciousness/) |
| [Neural correlates of consciousness](https://dmsinstitute.org/research/ncc/) | Test which changes in neural activity predict changes in experience. | [Tasks](projects/ncc/) · [Results](results/ncc/) |
| [Qualia](https://dmsinstitute.org/research/ncc/qualia/) | Study synesthesia, dreams and meditation. | [Tasks](projects/ncc/qualia/) · [Results](results/ncc/) |
| [Cognitive enhancement](projects/cognitive-enhancement) | Can people get much smarter, and by what route? | [Tasks](projects/cognitive-enhancement/) · [Results](results/cognitive-enhancement/) |
| [Mind uploading](https://dmsinstitute.org/research/mind-uploading/) | What would a gradual change of substrate have to preserve? | [Explore](https://dmsinstitute.org/research/mind-uploading/) |
| [Mathematics](https://dmsinstitute.org/research/math/) | Study effective dynamics and tackle open proof goals. | [Explore](https://dmsinstitute.org/research/math/) |
| [Emergent spacetime and gravity](https://dmsinstitute.org/research/emergent-spacetime/) | Can a discrete causal structure recover gravitational physics? | [Tasks](projects/emergent-spacetime/) · [Results](results/emergent-spacetime/) |
| [Dynamical Motif Systems Theory](https://git.dmsinstitute.org/DMSI/dmst-wm) | Investigate stable patterns of relations through models and proofs. | [Explore](https://git.dmsinstitute.org/DMSI/dmst-wm) |
| [Artificial intelligence](https://github.com/dms-institute/geometric-cognition) | Test geometric approaches to reasoning on puzzles. | [Explore](https://github.com/dms-institute/geometric-cognition) |
| [AI safety](https://github.com/dms-institute/ai-safety) | What keeps an AI safe as it gets more capable? | [Tasks](projects/ai-safety/) · [Results](results/ai-safety/) |
| [Optical swarm](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/projects/optical-swarm) | Check the physical limits of networks of miniature optical sensors. | [Tasks](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/projects/optical-swarm/) · [Results](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/results/optical-swarm/) |
| [Self-assembling humanoid](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/projects/humanoid) | Test mechanical and cost assumptions for a robot under $1,000. | [Tasks](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/projects/humanoid/) · [Results](https://git.dmsinstitute.org/DMSI/open-research/src/branch/main/results/humanoid/) |
<!-- programs:end -->

## Contribute

1. Pick one lettered task on a project page and run its stated check. Failed checks and counterexamples count as results.
2. Open a pull request that adds your result under `results/<project>/<task-id>-<handle>/`.

**Have a new idea?** Open a pull request that adds `projects/<name>/README.md` with the question and at least one task that has a check. It can be about any DMSI project, including its software. No GitHub account? Email contact@dmsinstitute.org.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the folder layout and how results are reviewed.

## How this relates to other DMSI repositories

This repository collects outside submissions. A maintainer reruns the check on each Lean proof, and reproduces every other result, before marking it verified. Verified results that change a theory, paper, or reference implementation are then merged into the relevant DMSI repository, such as [`dmst-wm`](https://github.com/dms-institute/dmst-wm), with credit to the contributor.

## License

Apache-2.0. By submitting, you agree that your contribution is licensed under it.
