"""ข้อ 3 — sin 2 > 0 and cos 5 > 0; 6 is in the fourth quadrant, so tan 6 and sin 6 are negative: two.

``check`` evaluates them; a is the number 6."""
from math import cos, pi, sin, tan

PARAMS = {'a': 6}
ANSWER = 2
VARIANTS = [{'a': 4}]


def solve(a=6):
    quarter = int(a // (pi / 2))
    return 2 + (quarter % 2 == 0) + (quarter < 2)


def check(a=6):
    return sum(v > 0 for v in (sin(2), cos(5), tan(a), sin(a)))
