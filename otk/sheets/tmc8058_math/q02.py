"""ข้อ 2 — From the inside: xyz = 4³ = 64, xy = 2⁴ = 16, x = 2³ = 8, so y = 2, z = 4 and the sum is 14.

``check`` searches powers of 2 with logarithms; b is the base 4 inside the first condition."""
from math import log

PARAMS = {'b': 4}
ANSWER = 14
VARIANTS = [{'b': 8}]


def solve(b=4):
    x, xy, xyz = 2 ** 3, 2 ** 4, b ** 3
    return x + xy // x + xyz // xy


def check(b=4):
    found = []
    for i in range(1, 12):
        for j in range(-5, 12):
            for k in range(-5, 12):
                p, q = i + j + k, i + j              # log₂(xyz), log₂(xy)
                if p <= 0 or q <= 0:
                    continue
                first = log(p * log(2) / log(b)) / log(3) if p * log(2) / log(b) > 0 else 0
                if abs(first - 1) < 1e-9 and abs(log(q) / log(4) - 1) < 1e-9 and abs(log(i) / log(3) - 1) < 1e-9:
                    found.append(2 ** i + 2 ** j + 2 ** k)
    assert len(found) == 1
    return found[0]
