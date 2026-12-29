"""ข้อ 22 — a right-angled triangle with equal legs has area h², h being the distance from C to the line.

``check`` finds the foot of C and steps h along the line both ways."""
from math import sqrt

PARAMS = {'m': 2, 'c': (-2, 1)}
ANSWER = 5
VARIANTS = [{'c': (-3, 4)}, {'m': 3, 'c': (-1, 7)}]


def solve(m=2, c=(-2, 1)):
    return (m * c[0] - c[1]) ** 2 / (m * m + 1)


def check(m=2, c=(-2, 1)):
    s = (c[0] + m * c[1]) / (m * m + 1)             # foot (s, ms)

    def dot(t):
        a, b = (s + t, m * (s + t)), (s - t, m * (s - t))
        return (a[0] - c[0]) * (b[0] - c[0]) + (a[1] - c[1]) * (b[1] - c[1])
    lo, hi = 0.0, 100.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if dot(t) > 0 else (lo, t)
    legs = sqrt((s + lo - c[0]) ** 2 + (m * (s + lo) - c[1]) ** 2)
    return round(legs * legs / 2, 9)
