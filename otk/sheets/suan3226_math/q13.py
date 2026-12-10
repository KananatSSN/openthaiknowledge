"""ข้อ 13 — 24 : 9 = 8 : 3 (option 4).

The answer is the equal ratio. ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'r': (24, 9), 'opts': ((48, 27), (33, 18), (18, 3), (8, 3))}
ANSWER = 4
VARIANTS = [{'r': (16, 9)}, {'r': (11, 6)}, {'r': (6, 1)}]


def solve(r=(24, 9), opts=((48, 27), (33, 18), (18, 3), (8, 3))):
    sts = [Fraction(*o) == Fraction(*r) for o in opts]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(r=(24, 9), opts=((48, 27), (33, 18), (18, 3), (8, 3))):
    sts = [o[0] * r[1] == o[1] * r[0] for o in opts]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
