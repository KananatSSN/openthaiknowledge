"""ข้อ 30 — (x³ − 2x²)/(3x + 1) = x²(x − 2)/(3x + 1) < 0 on (−1/3, 0) ∪ (0, 2); the positive numbers outside are [2, ∞), which meets
[1, 3] in [2, 3]: (a + b)² = 25.

The answer is (a + b)². ``solve`` reads the sign chart; ``check`` scans exact rationals in [1, hi]."""

from fractions import Fraction

PARAMS = {'root': 2, 'hi': 3}
ANSWER = 25
VARIANTS = [{'hi': 5}, {'root': 3, 'hi': 4}, {'root': Fraction(3, 2)}]


def solve(root=2, hi=3):
    a = max(1, root)
    v = (a + hi) ** 2
    return int(v) if v == int(v) else float(v)


def check(root=2, hi=3):
    xs = [1 + Fraction(k, 60) * (hi - 1) for k in range(61)]
    out = [x for x in xs if not (x * x * (x - root) / (3 * x + 1) < 0)]
    v = (min(out) + max(out)) ** 2
    return int(v) if v.denominator == 1 else float(v)
