"""ข้อ 9 — the right cosets of H = ⟨(1 2 3 5)⟩ in S₅: [S₅ : H] = 5!/4 = 30.

The answer is the count. ``check`` builds H and collects the distinct cosets Hg over all of S_n.
"""

import math

from ._grp import closure, compose, cycle, symmetric

PARAMS = {"n": 5, "c": (1, 2, 3, 5)}
ANSWER = 30
VARIANTS = [{"n": 4, "c": (1, 2, 3)}, {"n": 5, "c": (2, 4)}, {"n": 6, "c": (1, 3, 5)}]


def solve(n=5, c=(1, 2, 3, 5)):
    return math.factorial(n) // len(c)


def check(n=5, c=(1, 2, 3, 5)):
    H = closure([cycle(n, *c)], n)
    return len({frozenset(compose(h, g) for h in H) for g in symmetric(n)})
