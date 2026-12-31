"""Does holding more ideas at once help, if thinking time stays fixed?

A toy solver reaches a target number from a start number with four allowed moves.
CAPACITY is how many partial solutions it keeps after each step ("working memory").
BUDGET is how many moves it may try in total ("thinking time").
This is a model of search. It contains no human data.

    python3 capacity.py [seed]
"""
import random
import sys

MOVES = (lambda x: x + 3, lambda x: x * 2, lambda x: x - 5, lambda x: x * 3)
CAPACITIES = (1, 2, 4, 8, 16, 32)
BUDGETS = (40, 80, 160, 320, 1280)


def make_tasks(seed, count=400, steps=8):
    """Every target is built from its start with allowed moves, so all are solvable."""
    rng = random.Random(seed)
    tasks = []
    while len(tasks) < count:
        start = value = rng.randint(1, 20)
        for _ in range(steps):
            value = rng.choice(MOVES)(value)
        if value != start:
            tasks.append((start, value))
    return tasks


def solve(start, target, capacity, budget, max_steps=12):
    held, seen, used = [start], {start}, 0
    for _ in range(max_steps):
        found = []
        for value in held:
            for move in MOVES:
                if used == budget:
                    return False
                used += 1
                new = move(value)
                if new == target:
                    return True
                if new not in seen:
                    seen.add(new)
                    found.append(new)
        held = sorted(found, key=lambda v: (abs(v - target), v))[:capacity]
    return False


def solved(tasks, capacity, budget):
    return sum(solve(a, b, capacity, budget) for a, b in tasks)


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    tasks = make_tasks(seed)
    print(f"seed {seed}: solved out of {len(tasks)}")
    print("capacity " + "".join(f"{'budget ' + str(b):>13}" for b in BUDGETS))
    for capacity in CAPACITIES:
        print(f"{capacity:8} " + "".join(f"{solved(tasks, capacity, b):13}" for b in BUDGETS))
