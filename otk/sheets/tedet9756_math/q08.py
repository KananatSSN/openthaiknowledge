"""ข้อ 8 — Half the radius needs an eighth of the weight.

``check`` evaluates the formula at a depth; w is the 152 kg."""
from fractions import Fraction

PARAMS = {'w': 152}
ANSWER = 19
VARIANTS = [{'w': 216}]


def solve(w=152):
    return Fraction(w, 8)


def check(w=152):
    R = lambda weight, depth: 1.7 * (weight / (depth + 10)) ** (1 / 3)
    out = {p for d in (5, 40) for p in range(1, w) if abs(R(w, d) - 2 * R(p, d)) < 1e-9}
    return out.pop() if len(out) == 1 else None

