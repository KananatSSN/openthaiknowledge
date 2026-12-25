"""ข้อ 32 — cases on where the three white marbles go give 38 arrangements with no two neighbours alike.

``counts`` are the numbers of red, green and white. ``solve`` counts by the colour last placed; ``check`` lists every
arrangement."""
from functools import lru_cache
from itertools import permutations

PARAMS = {'counts': (2, 2, 3)}
ANSWER = 38
VARIANTS = [{'counts': (2, 2, 2)}, {'counts': (1, 2, 3)}, {'counts': (1, 1, 3)}]


@lru_cache(maxsize=None)
def ways(left, last):
    if not any(left):
        return 1
    return sum(ways(left[:i] + (c - 1,) + left[i + 1:], i) for i, c in enumerate(left) if c and i != last)


def solve(counts):
    return ways(tuple(counts), -1)


def check(counts):
    rows = set(permutations([i for i, c in enumerate(counts) for _ in range(c)]))
    return sum(all(a != b for a, b in zip(r, r[1:])) for r in rows)
