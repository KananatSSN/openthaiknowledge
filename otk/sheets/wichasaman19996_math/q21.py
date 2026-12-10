"""ข้อ 21 — f = px² and g = q(x − 1)² + 4 meet at the ends of [0, 1]: g(0) = 0 gives q = −4 and f(1) = g(1)
gives p = 4, so f(−1) + g(−1) = 4 + (−16 + 4) = −8.

The answer is f(x0) + g(x0) when f ≤ g exactly on [r1, r2] and g has vertex (h, k). ``solve`` uses Cramer's
rule on the two touching conditions; ``check`` substitutes, and confirms f ≤ g only on the interval."""

from fractions import Fraction

PARAMS = {'h': 1, 'k': 4, 'r1': 0, 'r2': 1, 'x0': -1}
ANSWER = -8
VARIANTS = [{'x0': 2}, {'h': 2, 'k': 4, 'r2': 2}, {'h': 3, 'k': 9, 'r2': 3, 'x0': 5}]


def solve(h=1, k=4, r1=0, r2=1, x0=-1):
    # p·r² − q·(r − h)² = k at r = r1 and r = r2.
    a11, a12, a21, a22 = r1 * r1, -(r1 - h) ** 2, r2 * r2, -(r2 - h) ** 2
    det = a11 * a22 - a12 * a21
    p, q = Fraction(k * a22 - a12 * k, det), Fraction(a11 * k - k * a21, det)
    return p * x0 * x0 + q * (x0 - h) ** 2 + k


def check(h=1, k=4, r1=0, r2=1, x0=-1):
    # p = (q(r1 − h)² + k)/r1², or from r2 if r1 = 0; equate the two expressions for p.
    if r1 == 0:
        q = Fraction(-k, (r1 - h) ** 2)
        p = (q * (r2 - h) ** 2 + k) / Fraction(r2 * r2)
    else:
        q = Fraction(k * (r2 * r2 - r1 * r1), (r1 - h) ** 2 * r2 * r2 - (r2 - h) ** 2 * r1 * r1)
        p = (q * (r1 - h) ** 2 + k) / Fraction(r1 * r1)
    f = lambda x: p * x * x
    g = lambda x: q * (x - h) ** 2 + k
    for i in range(-40, 41):
        x = Fraction(i, 4)
        assert (f(x) <= g(x)) == (r1 <= x <= r2), x
    return f(x0) + g(x0)
