"""ข้อ 9 — with q = (k + 1)/(k + 2) < 1 the right side is q^(x − 2), so q^(x²(x − 2)) ≤ q^(x − 2) means x²(x − 2) ≥ x − 2, i.e.
(x − 2)(x − 1)(x + 1) ≥ 0: [−1, 1] ∪ [2, ∞) (option 1).

The answer is the option. ``solve`` factors; ``check`` evaluates both sides on a grid and tests each option's set.
"""

from fractions import Fraction

PARAMS = {"k": 1}
ANSWER = 1
VARIANTS = [{"k": 3}, {"k": Fraction(1, 2)}, {"k": 10}]

_OPTIONS = {1: ((-1, 1), (2, None)), 2: ((None, -1), (1, 2)), 3: ((-2, -1), (1, None)), 4: ((None, -2), (-1, 1))}


def _inside(x, opt):
    return any((lo is None or x >= lo) and (hi is None or x <= hi) for lo, hi in _OPTIONS[opt])


def solve(k=1):
    roots = (-1, 1, 2)                            # (x − 2)(x² − 1) ≥ 0 since the base is below 1
    want = ((roots[0], roots[1]), (roots[2], None))
    hits = [o for o, s in _OPTIONS.items() if s == want]
    return hits[0] if hits else None


def check(k=1):
    q = Fraction(k + 1) / (k + 2)
    q2 = Fraction(k * k + 2 * k + 1) / (k * k + 4 * k + 4)
    xs = [Fraction(n, 4) for n in range(-16, 17)]
    ok = {x for x in xs if float(q) ** float(x * x * (x - 2)) <= float(q2) ** float(x / 2 - 1) * (1 + 1e-12)}
    hits = [o for o in _OPTIONS if all((x in ok) == _inside(x, o) for x in xs)]
    return hits[0] if len(hits) == 1 else None
