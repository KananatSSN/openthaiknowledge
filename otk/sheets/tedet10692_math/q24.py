"""ข้อ 24 — p = 6, a = 11, q = 3 and b = 9.

``check`` tries all numbers; s is the sum 20."""
from itertools import permutations

PARAMS = {'s': 20}
ANSWER = 2
VARIANTS = [{'s': 19}]


def solve(s=20):
    # all twelve numbers add up to 78, and the seven lines give 4s + b − a
    return 4 * s - sum(range(1, 13))


def check(s=20):
    out = set()
    left = [v for v in range(1, 13) if v not in (5, 8)]
    for p, a, q in permutations(left, 3):
        b = s - 5 - p
        if p + a + q == s and b == s - 8 - q:
            rest = [v for v in left if v not in (p, a, q, b, s - 5 - a, s - 8 - a)]
            if len(rest) == 4 and any(p + r + t == s == q + v + w for r, t, v, w in permutations(rest)):
                out.add(a - b)
    return out.pop() if len(out) == 1 else None

