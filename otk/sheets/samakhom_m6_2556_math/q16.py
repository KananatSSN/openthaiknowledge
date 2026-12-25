"""ข้อ 16 — the mean is half-way between the least and the greatest: 91 − 11 = 80.

``mean`` and ``least`` are the 51 and 11. ``check`` builds sequences of several lengths."""
from fractions import Fraction

PARAMS = {'mean': 51, 'least': 11}
ANSWER = 80
VARIANTS = [{'mean': 20}, {'least': -9}, {'mean': 7, 'least': 2}]


def solve(mean, least):
    return 2 * (mean - least)


def check(mean, least):
    out = set()
    for n in range(2, 9):
        d = next(d for d in (Fraction(k, 840) for k in range(1, 200000)) if least + (n - 1) * d / 2 >= mean)
        data = [least + k * d for k in range(n)]
        assert sum(data) == mean * n
        out.add(max(data) - min(data))
    return out.pop() if len(out) == 1 else None
