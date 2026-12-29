"""ข้อ 40 — With equal terms the sum in 3 has n − 1 equal parts, so it is (n − 1)/(2√a).

``check`` adds the terms for several sequences."""
from math import sqrt

PARAMS = {'top': 9}                             # aₙ = n up to here in statement 4
ANSWER = '3'
VARIANTS = [{'top': 16}]


def solve(top=9):
    return '3' if 1 - (sqrt(top) - 1) == -1 else '3, 4'


def check(top=9):
    def s(a, d, n):
        return sum(1 / (sqrt(a + (k - 1) * d) + sqrt(a + k * d)) for k in range(1, n))
    A = ((1, 0), (4, 3), (2, 5))
    one = all(abs(s(a, d, n) - (n - 1) / (sqrt(a + (n - 1) * d) + sqrt(a))) < 1e-9 for a, d in A for n in (2, 5, 30))
    two = all(s(a, d, 40000) > 1.9 * s(a, d, 10000) for a, d in A)
    three = all(abs(s(a, 0, n) - 1 / (2 * sqrt(a))) < 1e-9 for a in (1, 4) for n in (2, 5, 30))
    return ', '.join(str(i) for i, v in enumerate((one, two, three, abs(1 - s(1, 1, top) + 1) < 1e-9), 1) if not v)
