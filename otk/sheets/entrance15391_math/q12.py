"""ข้อ 12 — Centre (7, −2), radius 2: (7a − 9)² = 4(a² + 144) gives 5a² − 14a − 55 = 0, a = 5.

``check`` finds the interval where distance − radius changes sign."""
from math import sqrt

PARAMS = {'c': 15}
ANSWER = '2'
VARIANTS = [{'c': 24}]
_O = ((0, 4), (4, 8), (8, 12), (12, 16))


def solve(c=15):
    k = c - 24                                  # 45a² + 14ka + k² − 576 = 0
    a = (-14 * k + sqrt(196 * k * k - 180 * (k * k - 576))) / 90
    return ', '.join(str(i) for i, (u, v) in enumerate(_O, 1) if u < a <= v)


def check(c=15):
    def g(a):
        return abs(7 * a + 12 * -2 + c) / sqrt(a * a + 144) - 2
    return ', '.join(str(i) for i, (u, v) in enumerate(_O, 1)
                     if any(g(u + k / 100) * g(u + (k + 1) / 100) < 0 or g(u + (k + 1) / 100) == 0 for k in range(400)))
