"""ข้อ 20 — 13.5 hours make 117 seconds: 7:28:03.

``check`` goes back half an hour at a time; h is the number of half hours."""
from fractions import Fraction

PARAMS = {'h': 27}
ANSWER = 38
VARIANTS = [{'h': 21}]


def solve(h=27):
    late = Fraction(26, 3) * Fraction(h, 2)
    shown = (18 * 3600 + 1800 * h) % 86400 - late
    return shown // 3600 + shown % 3600 // 60 + shown % 60


def check(h=27):
    clock = 18 * 3600 * 3
    for _ in range(h):
        clock = (clock + 1800 * 3 - 13) % (86400 * 3)
    assert clock % 3 == 0
    seconds = clock // 3
    return seconds // 3600 + seconds // 60 % 60 + seconds % 60

