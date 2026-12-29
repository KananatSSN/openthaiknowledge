"""ข้อ 48 — A: √(log₃(x² + x + 1)) > 1, so x < −2 or x > 1; B: x² − 3x + 2 ≤ 0, so [1, 2]; the intersection is (1, 2].

The printed key leaves out 2, which is in both sets. ``check`` tests a fine grid."""
from math import log, sqrt

PARAMS = {'c': 2}
ANSWER = '(1, 2]'
VARIANTS = [{'c': 3}]


def solve(c=2):
    return f'(1, {c}]'


def check(c=2):
    inside = []
    for k in range(-1000, 1001):
        x = k / 100
        L = log(x * x + x + 1) / log(3)
        if L >= 0 and 2 * L + 4 * sqrt(L) > 6 + 1e-9 and (c + 2) * k * 100 >= k * k + 100 * k + 10000 * c:
            inside.append(k)
    assert inside == list(range(inside[0], inside[-1] + 1))
    # the lower end itself is missing, the upper end is present
    return f'({(inside[0] - 1) // 100}, {inside[-1] // 100}]'
