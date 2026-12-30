"""ข้อ 2 — π(7² − 5²) = 24π, about 75.

``check`` adds thin rings; w is the width of 2 cm."""
from math import pi

PARAMS = {'w': 2}
ANSWER = 75
VARIANTS = [{'w': 3}]


def solve(w=2):
    return round(pi * ((5 + w) ** 2 - 25))


def check(w=2):
    n = 5000
    return round(sum(2 * pi * (5 + w * (k + 0.5) / n) * w / n for k in range(n)))

