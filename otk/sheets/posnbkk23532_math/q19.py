"""ข้อ 19 — p(4) = p(−4) makes p(x) = ax² + c with 16a + c = 4; p(5) = 9a + 4 > 0 gives a > −4/9, so p(1) = 4 − 15a < 32/3 and the largest
integer value is 10.

The answer is the largest integer p(1) for p(±u) = w and p(v) > 0 (u = 4, w = 4, v = 5). ``check`` scans a."""

from fractions import Fraction

PARAMS = {'u': 4, 'w': 4, 'v': 5}
ANSWER = 10
VARIANTS = [{'w': 7}, {'v': 6}, {'u': 3, 'w': 2, 'v': 4}]
NOTE = "The paper repeats 'ค่ามากที่สุดที่เป็นไปได้'; it asks for the largest integer value of p(1)."


def solve(u=4, w=4, v=5):
    import math
    # p(1) = w - (u^2 - 1) a with a > -w/(v^2 - u^2)
    sup = w + Fraction(u * u - 1) * Fraction(w, v * v - u * u)
    return math.ceil(sup) - 1


def check(u=4, w=4, v=5):
    best = None
    N = 200000
    for i in range(N):
        a = -10 + 20 * i / N
        c = w - u * u * a
        if a != 0 and a * v * v + c > 0:
            p1 = a + c
            k = int(p1 // 1)
            best = k if best is None else max(best, k)
    return best
