"""ข้อ 19 — The line passes through the centre (1, −2), so the chord is 10 and P, Q are 15 from the centre: (10, 10) and (−8, −14).

``check`` finds the crossing points and steps out by the length of the chord."""
from math import sqrt

PARAMS = {'f': -20}
ANSWER = '3'
VARIANTS = [{'f': -95}]
_O = (((-14, -22), (16, 18)), ((-10, -50 / 3), (12, 38 / 3)), ((-8, -14), (10, 10)), ((-6, -34 / 3), (8, 22 / 3)))


def _pick(p, q):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all(abs(s - t) < 1e-9 for s, t in zip(a + b, p + q))) or '5'


def solve(f=-20):
    r = 3 * sqrt(5 - f)
    return _pick((1 - 0.6 * r, -2 - 0.8 * r), (1 + 0.6 * r, -2 + 0.8 * r))


def check(f=-20):
    def y(x):
        return (4 * x - 10) / 3
    a, b, c = 1 + 16 / 9, -2 - 80 / 9 + 16 / 3, 100 / 9 - 40 / 3 + f
    d = sqrt(b * b - 4 * a * c)
    s, t = (-b - d) / (2 * a), (-b + d) / (2 * a)
    p, q = 2 * s - t, 2 * t - s
    return _pick((p, y(p)), (q, y(q)))
