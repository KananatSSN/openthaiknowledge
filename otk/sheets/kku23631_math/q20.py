"""ข้อ 20 — 2 − 18/x² ≤ 0 means x² ≤ 9, x ≠ 0: U = {±1, ±2, ±3}. "∀x(x² ≥ 1) ∧ ∃x(x² − x − 6 = 0)" holds (x = 3 or −2); the
others fail (√(x²) = x fails at −1; x² = 0 and x < 2x fail; ∃x(x = 0) fails). Option 4.

The answer is the true option. ``solve`` reasons on U's description; ``check`` evaluates every statement over U built by brute force.
"""

import math

PARAMS = {"k": 18}
ANSWER = 4
VARIANTS = [{"k": 8}, {"k": 32}, {"k": 50}]


def solve(k=18):
    r = math.isqrt(k // 2)                        # U = {x ≠ 0 : |x| ≤ r}
    opts = {1: r >= 1 and False, 2: False, 3: False, 4: r >= 2}       # 4 needs −2 (or 3) in U
    hits = [o for o, v in opts.items() if v]
    return hits[0] if len(hits) == 1 else None


def check(k=18):
    U = [x for x in range(-100, 101) if x != 0 and 2 * x * x - k <= 0]
    E = lambda f: any(f(x) for x in U)
    A = lambda f: all(f(x) for x in U)
    opts = {1: E(lambda x: abs(x) == -x) and A(lambda x: math.isqrt(x * x) == x),
            2: E(lambda x: x * x == 0) or A(lambda x: x < 2 * x),
            3: (not A(lambda x: abs(x) > 0)) or E(lambda x: x == 0),
            4: A(lambda x: x * x >= 1) and E(lambda x: x * x - x - 6 == 0)}
    hits = [o for o, v in opts.items() if v]
    return hits[0] if len(hits) == 1 else None
