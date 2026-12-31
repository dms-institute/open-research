# Contributing

## Lean proofs

Put one file at `results/lean/<ID>/<your-github-handle>/Proof.lean` with `import Goals` and `theorem solution : DMSI.<ID>`, then run:

```
python3 tools/dmsi.py check results/lean/<ID>/<your-github-handle>/Proof.lean
```

The check compiles the proof in a sandbox (Linux with `bwrap`), replays it through Lean's kernel, and confirms that the statement is unchanged and only Lean's standard axioms are used. Put its output in the pull request. Nothing runs automatically there: a maintainer reruns the check with the goals and checker from `main` before merging. No issue is needed.

To propose a new goal, open an issue with the statement, why it matters and sources.

## Submitting any other result

Open a [result issue](https://github.com/dms-institute/open-research/issues/new?template=research-result.yml) for every submission of this kind, including failed checks. No GitHub account? Email contact@dmsinstitute.org using the plain-text template linked from the project page.

If the result includes code, data, or output, open a pull request that adds one folder:

```
results/<project>/<task-id>-<github-handle>/
  README.md      task ID, result (pass, fail, or inconclusive), inputs and versions, reproduction command, actual output, limits
  ...            scripts, small data files, outputs
```

For example: `results/emergent-spacetime/2.1b-octocat/`.

Keep scripts self-contained. Use Python with NumPy or SciPy when a task calls for them, and pin the versions you used. Avoid committing large generated files; give the command that regenerates them.

## Review

A maintainer reruns the check and labels the issue:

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
