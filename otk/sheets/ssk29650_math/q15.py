"""ข้อ 1.15 — 7/16 ≠ 6/16; 11/18 > 9/18 holds (statement 2); 7/17 is not below 2/17; 9/13 = 9/13, so ≠ fails.

The answer is the true statement. ``check`` compares numerators over common denominators."""

from fractions import Fraction

PARAMS = {'d': (16, 18, 17, 13)}
ANSWER = 2
VARIANTS = [{'d': (15, 18, 17, 13)}, {'d': (16, 20, 17, 13)}, {'d': (16, 18, 19, 11)}]
NOTE = 'The denominators do not affect the comparisons; variants only rescale them.'


def solve(d=(16, 18, 17, 13)):
    a, b, c, e = (Fraction(1, x) for x in d)
    sts = [3 * a + 4 * a == 11 * a - 5 * a, 6 * b + 5 * b > 15 * b - 6 * b, 16 * c - 9 * c < 4 * c - 2 * c, 11 * e - 2 * e != 7 * e + 2 * e]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(d=(16, 18, 17, 13)):
    sts = [3 + 4 == 11 - 5, 6 + 5 > 15 - 6, 16 - 9 < 4 - 2, 11 - 2 != 7 + 2]
    sts = [s and x > 0 for s, x in zip(sts, d)]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
