"""ข้อ 34 — f = x⁷ + 3x⁶ + 5x⁵ + 7x⁴ + 7x³ + 5x² + 3x + 1, so f″ = 42x⁵ + 90x⁴ + 100x³ + 84x² + 42x + 10.

``check`` takes second differences of f and tests the options."""
from fractions import Fraction as F

PARAMS = {'times': 2}                           # how often f is differentiated
ANSWER = '2'
VARIANTS = [{'times': 1}]


def _poly(times):
    p = [1]
    for q in ([1, 1],) * 3 + ([1, 0, 1],) * 2:
        p = [sum(p[i] * q[k - i] for i in range(len(p)) if 0 <= k - i < len(q)) for k in range(len(p) + len(q) - 1)]
    for _ in range(times):
        p = [k * c for k, c in enumerate(p)][1:]
    return p


_O = (lambda x: 12 * x * (x + 1) ** 2 * (x * x + 1), lambda x: 42 * x ** 5 + 90 * x ** 4 + 100 * x ** 3 + 84 * x * x + 42 * x + 10,
      lambda x: 7 * x ** 5 + 18 * x ** 4 + 25 * x ** 3 + 28 * x * x + 21 * x + 10,
      lambda x: 2 * (x + 1) ** 2 * (x * x + 1) * (3 * x + 1) + 4 * x * (x + 1) * (3 * x * x + 2 * x + 5),
      lambda x: 6 * (x + 1) ** 2 * (x * x + 1) + 4 * x * (x + 1) ** 3 + 6 * (x + 1) * (x * x + 1) ** 2 + 12 * x * (x + 1) ** 2 * (x * x + 1))


def solve(times=2):
    p = _poly(times)
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if all(o(x) == sum(c * x ** k for k, c in enumerate(p)) for x in range(-4, 5))) or 'ไม่มี'


def check(times=2):
    def f(x):
        return (x + 1) ** 3 * (x * x + 1) ** 2
    h, good = F(1, 10 ** 6), []
    for i, o in enumerate(_O, 1):
        d = [(f(x + h) - 2 * f(x) + f(x - h)) / h ** 2 if times == 2 else (f(x + h) - f(x - h)) / (2 * h) for x in (0, 1, 2)]
        if all(abs(a - o(x)) < F(1, 1000) for a, x in zip(d, (0, 1, 2))):
            good.append(str(i))
    return ', '.join(good) or 'ไม่มี'
