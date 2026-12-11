"""ข้อ 14 — P(2, 2) is 4 units right of the centre (−2, 2) on a horizontal axis, so r = 4. PF₁ + PF₂ = 12 means the
major semi-axis is 6 > r, so it is vertical with s = 6, c² = 36 − 16 = 20 and F₁F₂ = 2c = 4√5.

The answer is F₁F₂. ``check`` places the foci and measures PF₁ + PF₂ to confirm the sum."""

import math

PARAMS = {'h': -2, 'k': 2, 'px': 2, 'total': 12}
ANSWER = 4 * math.sqrt(5)
VARIANTS = [{'total': 10}, {'px': 1, 'total': 14}, {'h': 0, 'k': -1, 'px': 3, 'total': 8}]


def solve(h=-2, k=2, px=2, total=12):
    r, a = abs(px - h), total / 2
    assert a > r
    return 2 * math.sqrt(a * a - r * r)


def check(h=-2, k=2, px=2, total=12):
    r = abs(px - h)
    s = total / 2                                    # the vertical semi-axis
    c = math.sqrt(s * s - r * r)
    f1, f2 = (h, k - c), (h, k + c)
    assert abs((px - h) ** 2 / r ** 2 - 1) < 1e-12
    assert abs(math.dist((px, k), f1) + math.dist((px, k), f2) - total) < 1e-9
    return math.dist(f1, f2)
