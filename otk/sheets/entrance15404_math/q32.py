"""ข้อ 32 — y²/9 − x²/(−1/a) = 1 with a < 0, so c² = 9 − 1/a. In an ellipse the greater of a, b belongs to the shorter axis, so 1 has the axes changed round.
In 5 a term in x may be missing.

``check`` tests the foci with points of the curves."""
from math import cosh, cos, hypot, sin, sinh, sqrt

PARAMS = {'s': -1}                              # √(9 + s/a) in statement 3; statement 4 has the other sign
ANSWER = '3'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '3' if s == -1 else '4'


def check(s=-1):
    def fits(P, f, g, sign):
        v = [abs(hypot(x - f[0], y - f[1]) + sign * hypot(x - g[0], y - g[1])) for x, y in P]
        return max(v) - min(v) < 1e-9
    one = two = True
    for a, b in ((4, 1), (1, 9)):
        P = [(cos(t) / sqrt(a), sin(t) / sqrt(b)) for t in (0, 0.5, 1.1, 2, 4)]
        c = sqrt(abs(a - b) / (a * b))
        f = (c, 0) if a > b else (0, c)
        one = one and fits(P, f, (-f[0], -f[1]), 1)
        c = sqrt(abs(a * a - b * b)) / (a * b)
        f = (c, 0) if b > a else (0, c)
        two = two and fits(P, f, (-f[0], -f[1]), 1)

    def hyper(sign):
        ok = True
        for a in (-1, -0.2):
            P = [(sinh(t) / sqrt(-a), 3 * cosh(t)) for t in (-2, -0.3, 0, 1, 2.5)]
            if 9 + sign / a <= 0:
                return False
            c = sqrt(9 + sign / a)
            ok = ok and fits(P, (0, c), (0, -c), -1)
        return ok
    five = all(x * x == a * y + c for a, c in ((1, 0),) for x, y in ((k, (k - 1) ** 2) for k in range(3)))     # y = (x − 1)² has the directrix y = −¼
    return ', '.join(str(i) for i, v in enumerate((one, two, hyper(s), hyper(-s), five), 1) if v)
