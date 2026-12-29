"""ข้อ 25 — (z − 3i)(z⁴ + 4) = 0: the roots have the absolute values 3 and √2.

``check`` finds the five roots by iteration."""
from math import sqrt

PARAMS = {'c': 4}                               # z⁵ − 3iz⁴ + cz − 3ci
ANSWER = '1'
VARIANTS = [{'c': 1}]
_O = ((sqrt(2), 3 / 2, 3, 5, 11), (0, 1, sqrt(3), 2, 4), (1 / 2, sqrt(5), 5 / 2, 6, 10), (sqrt(3) / 2, 5 / 3, 7, 8, 9))


def _pick(m):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(any(abs(x - y) < 1e-6 for y in o) for x in m)) or 'ไม่มี'


def solve(c=4):
    return _pick([3, c ** 0.25])


def check(c=4):
    z = [(0.4 + 0.9j) ** k for k in range(5)]   # Durand–Kerner
    for _ in range(300):
        for i in range(5):
            d = 1
            for j in range(5):
                if j != i:
                    d *= z[i] - z[j]
            w = z[i]
            z[i] = w - (w ** 5 - 3j * w ** 4 + c * w - 3j * c) / d
    return _pick([abs(w) for w in z])
