"""ข้อ 23 — f = −x³ + x² + x + 1, so f′ = −(3x + 1)(x − 1) and the low point is x = −1/3.

``check`` tries whole a, b and c and compares values near the point."""
from fractions import Fraction as F

PARAMS = {'f0': 1, 'top': 2, 'bend': -4}
ANSWER = F(-1, 3)
VARIANTS = [{'f0': 2}, {'top': 3, 'bend': -6}]


def solve(f0=1, top=2, bend=-4):
    # f = top + bend/2 · t² + a t³ with t = x − 1
    a = -(f0 - top - F(bend, 2))
    return 1 - F(bend, 1) / (3 * a)


def check(f0=1, top=2, bend=-4):
    out = set()
    for a in range(-9, 10):
        for b in range(-20, 21):
            c = -3 * a - 2 * b
            if a + b + c + f0 == top and 6 * a + 2 * b == bend:
                def f(x, a=a, b=b, c=c):
                    return a * x ** 3 + b * x * x + c * x + f0
                e = F(1, 1000)
                out |= {F(k, 12) for k in range(-120, 121) if f(F(k, 12) - e) > f(F(k, 12)) < f(F(k, 12) + e)}
    v, = out
    return v
