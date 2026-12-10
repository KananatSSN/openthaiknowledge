"""ข้อ 1 — a * b = (a − b)a/b: 5 * 2 = 7.5, 6 * 3 = 6, 7 * 4 = 21/4 and 8 * 5 = 24/5; only 6 * 3 is whole (option 2).

The answer is the option. ``check`` divides with remainders."""

from fractions import Fraction

PARAMS = {'pairs': ((5, 2), (6, 3), (7, 4), (8, 5))}
ANSWER = 2
VARIANTS = [{'pairs': ((5, 2), (6, 4), (8, 4))}, {'pairs': ((9, 3), (7, 2))}, {'pairs': ((10, 5), (3, 2), (5, 3))}]


def solve(pairs=((5, 2), (6, 3), (7, 4), (8, 5))):
    sts = [(Fraction((a - b) * a, b)).denominator == 1 for a, b in pairs]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(pairs=((5, 2), (6, 3), (7, 4), (8, 5))):
    sts = [((a - b) * a) % b == 0 for a, b in pairs]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
