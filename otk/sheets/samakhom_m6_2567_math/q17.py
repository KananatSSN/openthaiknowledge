"""ข้อ 17 — the cone stands on its tip, so f(t) = 9(t/7.2)^(1/3); the integral is 10·∫f = 10·(3/4)·9·7.2 = 486.

``r``, ``h`` and ``time`` are printed. ``check`` takes the area under the inverse function away from the rectangle."""
from fractions import Fraction

PARAMS = {'r': 3.5, 'h': 9, 'time': Fraction(36, 5)}
ANSWER = 486
VARIANTS = [{'h': 12}, {'time': 5}, {'r': 2, 'h': 10, 'time': 6}]


def solve(r, h, time):
    return 10 * Fraction(3, 4) * h * time


def check(r, h, time):
    volume = lambda y: (r * y / h) ** 2 * y / 3           # without π
    at = lambda y: volume(y) / volume(h) * float(time)    # when the water is y high
    n, step = 100, h / 100
    under = sum((at(k * step) + 4 * at((k + 0.5) * step) + at((k + 1) * step)) * step / 6 for k in range(n))
    return 10 * (h * float(time) - under)
