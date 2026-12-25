"""ข้อ 39 — the mean of y is 8, so 6a + b = 8. The sum of squares: (40 + 4a² + 64)/2 = 21 + 49 gives a = 3, b = −10: 9 + 100 = 109.

``x`` is (mean, s.d.) of set 1 and ``both`` the (mean, variance) of all the data. ``check`` builds data and finds a by
bisection."""
import math

PARAMS = {'x': (6, 2), 'both': (7, 21)}
ANSWER = 109
TOL = 1e-6
VARIANTS = [{'both': (7, 5)}, {'x': (10, 3), 'both': (8, 40)}, {'both': (6, 10)}]


def solve(x, both):
    m, s = x
    my = 2 * both[0] - m
    a2 = (2 * (both[1] + both[0] ** 2) - s * s - m * m - my * my) / (s * s)
    b = my - math.sqrt(a2) * m
    return a2 + b * b


def check(x, both):
    m, s = x
    first = [m + s, m - s]

    def pooled(a):
        b = 2 * both[0] - m - a * m                      # keeps the mean of all the data
        data = first + [a * v + b for v in first]
        avg = sum(data) / 4
        assert abs(avg - both[0]) < 1e-6
        return sum((v - avg) ** 2 for v in data) / 4, b
    lo, hi = 0.0, 100.0
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if pooled(a)[0] < both[1] else (lo, a)
    return lo * lo + pooled(lo)[1] ** 2
