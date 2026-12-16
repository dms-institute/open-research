# Contributing

## Submitting a result

Open a [result issue](https://github.com/dms-institute/open-research/issues/new?template=research-result.yml) for every submission, including failed checks. No GitHub account? Email contact@dmsinstitute.org using the plain-text template linked from the project page.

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
