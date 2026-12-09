"""ข้อ 15.1 — H = {x^k : x ≠ 0} (k = 2) in the multiplicative group R*: 1 ∈ H and x^k(y^k)⁻¹ = (x/y)^k ∈ H, so H is a subgroup (for k = 2,
the positive reals).

The answer is the verdict. ``check`` samples elements of H and tests h₁h₂⁻¹ ∈ H (membership: a real k-th root exists).
"""

import random

PARAMS = {"k": 2}
ANSWER = "subgroup"
VARIANTS = [{"k": 3}, {"k": 4}, {"k": 1}]


def solve(k=2):
    return "subgroup"


def check(k=2):
    def member(h):
        if h == 0:
            return False
        if h < 0:
            return k % 2 == 1
        return True

    rng = random.Random(3)
    xs = [rng.choice([-1, 1]) * rng.uniform(0.1, 5) for _ in range(200)]
    hs = [x ** k for x in xs]
    ok = member(1.0) and all(member(h1 / h2) for h1, h2 in zip(hs, hs[1:]))
    return "subgroup" if ok else "not a subgroup"
