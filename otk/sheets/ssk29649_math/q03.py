"""ข้อ 1.3 — 239/21 − 22/7 − 15/7 = 128/21 rai remain; only 8/3 + 24/7 = 128/21 among the choices (option 1).

The answer is the option whose two parts add to the remainder. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'total': (239, 21), 'used': ((22, 7), (15, 7)), 'opts': (((8, 3), (24, 7)), ((34, 7), (48, 7)), ((47, 21), (26, 21)), ((37, 7), (80, 7)))}
ANSWER = 1
VARIANTS = [{'total': (293, 21)}, {'used': ((22, 7), (8, 7))}, {'total': (162, 21)}]
NOTE = 'Variants change the land so a different option (or none, 0) fits.'


def solve(total=(239, 21), used=((22, 7), (15, 7)), opts=(((8, 3), (24, 7)), ((34, 7), (48, 7)), ((47, 21), (26, 21)), ((37, 7), (80, 7)))):
    rest = Fraction(*total) - sum(Fraction(*u) for u in used)
    ok = [i + 1 for i, (p, q) in enumerate(opts) if Fraction(*p) + Fraction(*q) == rest]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(total=(239, 21), used=((22, 7), (15, 7)), opts=(((8, 3), (24, 7)), ((34, 7), (48, 7)), ((47, 21), (26, 21)), ((37, 7), (80, 7)))):
    rest = total[0] / total[1] - sum(u[0] / u[1] for u in used)
    ok = [i + 1 for i, (p, q) in enumerate(opts) if abs(p[0] / p[1] + q[0] / q[1] - rest) < 1e-9]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
