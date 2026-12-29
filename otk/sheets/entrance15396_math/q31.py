"""ข้อ 31 — z = 2 + i, 1/z = (2 − i)/5, whose conjugate is (2 + i)/5.

``check`` finds z on the grid of whole numbers and compares the options."""
from math import sqrt

PARAMS = {'n': 5}                               # |z|²
ANSWER = '1'
VARIANTS = [{'n': 17}]


def solve(n=5):
    return '1' if n == 5 else 'ไม่มี'


def check(n=5):
    z = next(complex(a, 1) for a in range(1, 50) if a * a + 1 == n)
    w = (1 / z).conjugate()
    opts = ((2 + 1j) / 5, (2 + 1j) / sqrt(5), (4 + 1j) / 5, (-2 + 1j) / 5)
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if abs(o - w) < 1e-9) or 'ไม่มี'
