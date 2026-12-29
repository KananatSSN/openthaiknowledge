"""ข้อ 38 — x = 2: 9 = √(4a + 89), a = −2. x = 1: 4 = 7 − 1 − b, b = 2. x = 3: 16 = 11 + 5 holds: one value of each.

``check`` searches a grid of a and b."""
from math import sqrt

PARAMS = {'c': 19}                              # the constant under the root
ANSWER = '4'
VARIANTS = [{'c': 20}]


def solve(c=19):
    a = (81 - 8 - 62 - c) / 4
    b = sqrt(1 + a + 31 + c) - 1 - 4
    return '4' if abs(sqrt(27 + 9 * a + 93 + c) + 3 + b - 16) < 1e-9 else '5'


def check(c=19):
    found = []
    for a in (k / 4 for k in range(-60, 61)):
        for b in (k / 4 for k in range(-60, 61)):
            q = [x ** 3 + a * x * x + 31 * x + c for x in (1, 2, 3)]
            if min(q) >= 0 and all(abs((x + 1) ** 2 - sqrt(v) - (x + b) * (x - 2)) < 1e-9 for x, v in zip((1, 2, 3), q)):
                found.append((a, b))
    if not found:
        return '5'
    bs = sorted({b for a, b in found})
    if len({a for a, b in found}) != 1:
        return None
    return {1: '4', 3: '3'}.get(len(bs)) or ('1' if bs[0] < 0 < bs[1] else '2')
