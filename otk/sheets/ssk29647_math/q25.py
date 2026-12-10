"""ข้อ 1.25 — angles do not depend on arm length, equal areas or perimeters do not make congruent figures (a 3-4-5 triangle and a
2-6 right triangle both have area 6; a 1 × 3 and a 2 × 2 rectangle both have perimeter 8), and segments are congruent exactly when they
are equally long: statement 4.

The answer is the true statement. ``check`` searches small figures for counterexamples."""

from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 4
VARIANTS = [{'n': 8}, {'n': 10}, {'n': 5}]
NOTE = 'Statement 1 fails because an angle is fixed by its opening, not by its arms.'


def solve(n=6):
    sts = [False, Fraction(3 * 4, 2) == Fraction(2 * 6, 2) and (3, 4) != (2, 6), 2 * (1 + 3) == 2 * (2 + 2) and (1, 3) != (2, 2), True]
    sts[1] = not sts[1]
    sts[2] = not sts[2]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=6):
    from itertools import product
    rights = [(a, b) for a, b in product(range(1, n + 1), repeat=2) if a <= b]
    area_unique = all(not (a * b == c * d and (a, b) != (c, d)) for (a, b) in rights for (c, d) in rights)
    rects = rights
    perim_unique = all(not (a + b == c + d and (a, b) != (c, d)) for (a, b) in rects for (c, d) in rects)
    sts = [False, area_unique, perim_unique, True]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
