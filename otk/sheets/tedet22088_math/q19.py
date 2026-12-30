"""ข้อ 19 — 42²/2 − 26²/2.

``check`` takes the band as a parallelogram less a corner triangle; s is the shift."""
PARAMS = {'s': 16}
ANSWER = 544
VARIANTS = [{'s': 12}]


def solve(s=16):
    return (42 ** 2 - (42 - s) ** 2) // 2


def check(s=16):
    # strip between the slanting sides, cut off by the lower side of the upper triangle
    return 42 * s - s * s // 2

