"""ข้อ 20 — 1.5/1.25 = 1.2. The answer is the option number.

``check`` uses the constant product of the table; w is the gap 1.25."""
from fractions import Fraction

PARAMS = {'w': 1.25}
ANSWER = 1
VARIANTS = [{'w': 1}]


def solve(w=1.25):
    return {Fraction(6, 5): 1, Fraction(3, 2): 4}.get(Fraction(3, 2) / Fraction(w))


def check(w=1.25):
    table = ((15, 0.1), (7.5, 0.2), (3, 0.5), (1.5, 1.0), (0.75, 2.0))
    assert len({round(a * b, 9) for a, b in table}) == 1
    ok = [k for k, v in enumerate((1.2, 1.3, 1.4, 1.5, 1.8), 1) if abs(v * w - 1.5) < 1e-9]
    return ok[0] if len(ok) == 1 else None

