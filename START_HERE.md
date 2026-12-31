# Start here: DMSI Open Research

This repo collects outside contributions to DMSI's open research problems. Each project is split into small lettered tasks with a stated check that a person or an AI agent can run. A maintainer reproduces each result before marking it verified.

Using an AI agent? Give it [agent.txt](agent.txt).

## Read in

1. [README.md](README.md): the list of projects.
2. The project page, for example [Emergent Spacetime and Gravity](https://dmsinstitute.org/research/emergent-spacetime/) (120 tasks in 10 tracks).
3. [CONTRIBUTING.md](CONTRIBUTING.md): the results folder layout and review labels.
4. `results/<project>/`: earlier submissions, to see what a good result looks like.

## Setup

No build is needed. For Lean goals, install [Lean](https://lean-lang.org/install/) and run `python3 tools/dmsi.py list`. For other tasks, use Python with NumPy or SciPy when a task calls for it, and pin the versions you used.

## Settled vs open

A result is settled once a maintainer reproduces it and labels it `verified` or `failed`. Everything labelled `needs-review` or `inconclusive` is open. Reviews cover only the scope tested: a result on a synthetic fixture verifies the method, not the physics claim.

## Good first tasks

1. Pick any lettered task on the Emergent Spacetime page, run its check and submit the outcome. Failed checks and counterexamples count.
2. Reproduce someone else's `needs-review` result and comment with your output.
3. Make an existing result's scripts self-contained and version-pinned.
4. Propose clearer wording for a task whose check is ambiguous.

## How to contribute

1. Open a result issue using the research-result template.
2. If you have code or data, create a branch from `main` and add one folder: `results/<project>/<task-id>-<handle>/` with a README (task ID, result, inputs and versions, reproduction command, output, limits).
3. Keep it small; give the command that regenerates large files instead of committing them.
4. Open a pull request against `main` on [GitHub](https://github.com/dms-institute/open-research) and link the issue.

## Who to ask

David (DMSI). Open an issue on GitHub for questions, or mention it in your pull request.
