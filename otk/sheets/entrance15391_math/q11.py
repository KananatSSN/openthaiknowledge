"""ข้อ 11 — The chord through the focus is twice the focus–directrix distance: radius 6, and 1 + 9 − 36 = −26.

``check`` finds A and B from equal distances."""
PARAMS = {'d': -5}                              # directrix x = d
ANSWER = -26
VARIANTS = [{'d': -3}]


def solve(d=-5):
    return 1 + 9 - (1 - d) ** 2


def check(d=-5):
    ys = [y / 4 for y in range(-200, 201) if ((y / 4 - 3) ** 2) == (1 - d) ** 2]
    a, b = min(ys), max(ys)
    return 1 * 1 + a * b                        # (x − 1)² + (y − a)(y − b) = 0
