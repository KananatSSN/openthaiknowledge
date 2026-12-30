"""ข้อ 22 — The level rises slowly, fast and slowly again: wide, narrow, wide. The answer is the option number.

``check`` compares the widths with the slopes; o lists the widths from below."""
from fractions import Fraction

PARAMS = {'o': ((1, 2, 1), (3, 2, 1), (1, 2, 3), (3, 1, 3), (2, 3, 1))}
ANSWER = 4
VARIANTS = [{'o': ((1, 2, 1), (3, 1, 3), (1, 2, 3), (3, 2, 1), (2, 3, 1))}]


def solve(o=((1, 2, 1), (3, 2, 1), (1, 2, 3), (3, 1, 3), (2, 3, 1))):
    p = ((0, 0), (6, 4), (8, 8), (14, 12))
    wide = [Fraction(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])]
    rank = tuple(sorted(set(wide)).index(v) for v in wide)
    return next(k for k, v in enumerate(o, 1) if tuple(sorted(set(v)).index(x) for x in v) == rank)


def check(o=((1, 2, 1), (3, 2, 1), (1, 2, 3), (3, 1, 3), (2, 3, 1))):
    rise = (4 / 6, 4 / 2, 4 / 6)                 # level per time
    ok = [k for k, v in enumerate(o, 1) if all((v[i] < v[j]) == (rise[i] > rise[j]) for i in range(3) for j in range(3))]
    return ok[0] if len(ok) == 1 else None

