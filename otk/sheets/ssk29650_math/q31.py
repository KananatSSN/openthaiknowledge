"""ข้อ 1.31 — at 50 cars an icon the slots hold 350, 275, 225, 250 and 325 cars; 08–10 beats 12–14 by 125 (statement 3).

The answer is the true statement. Half icons are read as halves. ``check`` counts cars."""

from fractions import Fraction

PARAMS = {'icons': (7, 5.5, 4.5, 5, 6.5), 'per': 50}
ANSWER = 3
VARIANTS = [{'icons': (7, 5.5, 4.5, 4, 6.5)}, {'per': 40}, {'icons': (8, 5.5, 4.5, 5, 6.5)}]


def solve(icons=(7, 5.5, 4.5, 5, 6.5), per=50):
    c = [Fraction(i).limit_denominator(2) * per for i in icons]
    sts = [c[3] < c[2], c[2] == 5, c[0] - c[2] == 125, c[1] + c[2] == 10]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(icons=(7, 5.5, 4.5, 5, 6.5), per=50):
    c = [i * per for i in icons]
    sts = [c[3] - c[2] < 0, abs(c[2] - 5) < 1e-9, abs(c[0] - c[2] - 125) < 1e-9, abs(c[1] + c[2] - 10) < 1e-9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
