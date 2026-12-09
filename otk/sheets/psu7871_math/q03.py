"""ข้อ 3 — both absolute values are of non-negative quantities, so the inequality is 2x² − 9x − 5 < 0: A = (−1/2, 5). ก (A ⊂ [0, 5])
and ง (A ⊂ [−1, 4]) fail; ข ([0, 2] − {1} ⊂ A) and ค ([−1/3, 3] ⊂ A) hold: 2.

The answer is the count of true statements. ``rhs`` = (m, k) for 11x + 7. ``solve`` uses the quadratic's roots; ``check`` tests the
original inequality on a grid of sixhundredths."""

from fractions import Fraction

PARAMS = {'rhs': (11, 7)}
ANSWER = 2
VARIANTS = [{'rhs': (11, 5)}, {'rhs': (8, 3)}, {'rhs': (12, 7)}]


def solve(rhs=(11, 7)):
    import math
    m, k = rhs
    a, b, c = 2, 2 - m, 2 - k                      # 2x² + (2 − m)x + (2 − k) < 0
    d = math.sqrt(b * b - 4 * a * c)
    lo, hi = (-b - d) / (2 * a), (-b + d) / (2 * a)
    inside = lambda s, t: lo < s and t < hi             # closed [s, t] inside the open A
    sts = [lo >= 0 and hi <= 5, inside(0, 2), inside(-1 / 3, 3), lo >= -1 and hi <= 4]
    return sum(sts)


def check(rhs=(11, 7)):
    m, k = rhs
    inA = lambda x: abs(x * x + 1) + abs(x * x + 2 * x + 1) < m * x + k
    grid = [Fraction(i, 600) for i in range(-6000, 6001)]
    A = [x for x in grid if inA(x)]
    sts = [all(0 <= x <= 5 for x in A), all(inA(x) for x in grid if 0 <= x <= 2 and x != 1),
           all(inA(x) for x in grid if Fraction(-1, 3) <= x <= 3), all(-1 <= x <= 4 for x in A)]
    return sum(sts)
