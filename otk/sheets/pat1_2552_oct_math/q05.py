"""ข้อ 5 — the difference is (x + 4)/((x − 1)(x − 2)(x + 1)), so S = (−∞, −4] ∪ (−1, 1) ∪ (2, ∞), which holds (−1, 0.5).

``m`` is the 2 of x + 2. The answer lists the intervals inside S. ``check`` tests the printed inequality at 40ths."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = (2,)
VARIANTS = [{'m': 0}, {'m': 1}, {'m': 3}]
FAR = 60
INTERVALS = ((-FAR, -3), (-1, Fraction(1, 2)), (Fraction(-1, 2), 2), (1, FAR))


def solve(m):
    # the top is x(x + 1) − (x + m)(x − 2) = (3 − m)x + 2m
    cuts = {Fraction(-1), Fraction(1), Fraction(2)} | ({Fraction(2 * m, m - 3)} if m != 3 else set())
    sign = lambda x: ((3 - m) * x + 2 * m) * (x - 1) * (x - 2) * (x + 1)
    out = []
    for i, (a, b) in enumerate(INTERVALS, 1):
        ends = [a, *sorted(c for c in cuts if a < c < b), b]
        if not any(a < c < b for c in (-1, 1, 2)) and all(sign(Fraction(p + q) / 2) > 0 for p, q in zip(ends, ends[1:])):
            out.append(i)
    return tuple(out)


def check(m):
    def holds(x):
        p, q = x * x - 3 * x + 2, x * x - 1
        return p != 0 and q != 0 and x / p >= (x + m) / q
    X = [Fraction(k, 40) for k in range(-40 * FAR, 40 * FAR + 1)]
    return tuple(i for i, (a, b) in enumerate(INTERVALS, 1) if all(holds(x) for x in X if a < x < b))
