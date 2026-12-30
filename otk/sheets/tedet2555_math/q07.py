"""ข้อ 7 — (30 + 10) : (25 + 10 + 45). The answer is the option number.

``check`` compares with every option; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ((1, 2), (1, 3), (2, 3), (1, 5), (4, 5))}
ANSWER = 1
VARIANTS = [{'o': ((2, 3), (1, 3), (1, 2), (1, 5), (4, 5))}]


def solve(o=((1, 2), (1, 3), (2, 3), (1, 5), (4, 5))):
    r = Fraction(30 + 10, 25 + 10 + 45)
    return o.index((r.numerator, r.denominator)) + 1


def check(o=((1, 2), (1, 3), (2, 3), (1, 5), (4, 5))):
    history, nature, culture = (15, 30, 35), (25, 10, 45), (10, 10, 20)
    assert [sum(v) for v in zip(history, nature, culture)] == [50, 50, 100]
    ok = [k for k, (a, b) in enumerate(o, 1) if (history[1] + culture[1]) * b == sum(nature) * a]
    return ok[0] if len(ok) == 1 else None

