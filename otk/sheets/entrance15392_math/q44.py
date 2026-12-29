"""ข้อ 44 — With u = 3^√(…): 3u + 9/u = 28 gives u = 9, so x² + x − 2 = 4, x = 2 or −3.

``check`` finds the sign changes and bisects."""
from math import sqrt

PARAMS = {'c': 2}                               # √(x² + x − c)
ANSWER = 5
VARIANTS = [{'c': 8}]


def solve(c=2):
    return sqrt(1 + 4 * (c + 4))


def check(c=2):
    def g(x):
        t = sqrt(max(0, x * x + x - c))
        return 3 ** (1 + t) + 9 * 3 ** -t - 28
    r = []
    for k in range(-300, 300):
        a, b = (k + 0.5) / 30, (k + 1.5) / 30
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
            r.append(a)
    return max(r) - min(r)
