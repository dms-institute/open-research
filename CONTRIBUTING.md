# Contributing

Results, new tasks and new ideas all arrive as pull requests to this repository. It doesn't use issues.

## Lean proofs

Put one file at `results/lean/<ID>/<your-github-handle>/Proof.lean` with `import Goals` and `theorem solution : DMSI.<ID>`, then run:

```
python3 tools/dmsi.py check results/lean/<ID>/<your-github-handle>/Proof.lean
```

The check compiles the proof in a sandbox (Linux with `bwrap`), replays it through Lean's kernel, and confirms that the statement is unchanged and only Lean's standard axioms are used. Put its output in the pull request. Nothing runs automatically there: a maintainer reruns the check with the goals and checker from `main` before merging.

To propose a new goal, open a pull request that adds it to `goals/lean/Goals.lean`, and say why it matters and where it comes from.

## Submitting any other result

Open a pull request for every submission of this kind, including failed checks. No GitHub account? Email the same information to contact@dmsinstitute.org and a maintainer will add it with credit to you. The pull request adds one folder:

```
results/<project>/<task-id>-<github-handle>/
  README.md      task ID, result (pass, fail, or inconclusive), inputs and versions, reproduction command, actual output, limits
  ...            scripts, small data files, outputs
```

For example: `results/emergent-spacetime/2.1b-octocat/`.

Keep scripts self-contained. Use Python with NumPy or SciPy when a task calls for them, and pin the versions you used. Avoid committing large generated files; give the command that regenerates them.

## Proposing an idea or task

Add `projects/<name>/README.md`, or add a task to an existing project page. An early idea is fine. Include:

- the question in one sentence, and why it matters
- at least one task small enough to finish on its own
- a **Check** for each task that could fail
- what is already known, with sources

Work on DMSI's software and hardware projects is proposed here too. Name the repository it belongs to. The code itself goes to that repository as a pull request.

## Review

A maintainer reruns the check and labels the pull request:

- `needs-review`: submitted, not yet reproduced
- `verified`: the check was reproduced and passed
- `failed`: the check was reproduced and failed, which is still a useful result
- `inconclusive`: the check could not be settled as specified

Reviews report only the scope tested. A result on a synthetic fixture verifies the method on that fixture, not the physics claim behind it.

Verified results that change DMSI theory or reference code are merged upstream (for example into `dms-institute/dmst-wm`), with credit to the contributor.

## If you used an AI agent

Say which model you used and include the prompt that mattered. You remain responsible for checking the output.

## Updating the public program directory

Edit `programs.json` in DMSI Git's open-research repository. Each row contains the public title, public URL, research question or goal, and a task folder under `projects/` (or null). Nested tracks share the parent results folder. Include only programs already cleared for public listing.

Run `python3 tools/programs.py` for this README. Maintainers can regenerate all listings in one operation with local checkouts.

```sh
python3 tools/programs.py --profile ../.github --site ../dmsinstitute-site-dev --github-readme ../github-open-research/README.md
python3 tools/programs.py --profile ../.github --site ../dmsinstitute-site-dev --github-readme ../github-open-research/README.md --check
```

Only the marked sections change. Review and publish through each repository's normal process. The generator has no credentials and never pushes or deploys.
