"""Two synthetic failures with indistinguishable final patterns. Standard library only."""

import random


def flip(bits, sites):
    return tuple(value ^ (i in sites) for i, value in enumerate(bits))


def agreement(observed, target):
    return sum(a == b for a, b in zip(observed, target, strict=True)) / len(target)


def compare(seed=0):
    rng = random.Random(seed)
    target = tuple(rng.randrange(2) for _ in range(16 * 16))
    sites = set(rng.sample(range(len(target)), 64))
    cases = {}
    for name, lost, failed in (("storage", sites, set()), ("repair", set(), sites)):
        retained = flip(target, lost)
        output = flip(retained, failed)
        cases[name] = (agreement(retained, target), agreement(output, target))
    return cases


if __name__ == "__main__":
    for case, (memory, repair) in compare().items():
        print(f"{case:8}  retained {memory:.0%}  reconstructed {repair:.0%}")
