"""ข้อ 30 — 8 dots belong to A, 5 to B and 9 to C, so A : B : C = 12 : 6 : 9; 12 − 7 and 6 − 4 can have 10.

``check`` tests the sizes of the groups; n is the 30."""
from fractions import Fraction

PARAMS = {'n': 30}
ANSWER = 7
VARIANTS = [{'n': 40}]


def solve(n=30):
    b = max(b for b in range(2, n, 2) if Fraction(9 * b, 2) < n)
    return 2 * b - 7 + b - 4


def check(n=30):
    p = ((10, 10), (11, 10), (11, 12), (12, 13), (13, 11), (13, 12), (13, 18), (14, 13), (14, 14), (14, 15), (14, 16), (15, 13), (15, 15), (15, 17), (15, 18),
         (16, 14), (16, 16), (16, 18), (17, 12), (17, 16), (17, 17), (18, 19))
    A, B, C = sum(x > y for x, y in p), sum(x == y for x, y in p), sum(x < y for x, y in p)
    best = None
    for b in range(B, n):
        a, c = 2 * b, Fraction(3 * b, 2)
        if a >= A and c >= C and c.denominator == 1 and a + b + c < n:
            # one pupil at least on every other dot
            best = max(best or 0, a - (A - 1) + b - (B - 1))
    return best
