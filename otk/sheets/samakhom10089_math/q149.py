"""ข้อ 149 — tan t + cot t = 2/sin 2t: 2/sin 18° − 2/sin 54° = 4.

``check`` evaluates the four terms; a is the first angle, with 27° kept."""
from math import radians, sin, tan

PARAMS = {'a': 9}
ANSWER = 4
VARIANTS = [{'a': 15}]


def solve(a=9):
    return 2 / sin(radians(2 * a)) - 2 / sin(radians(54))


def check(a=9):
    p, q = tan(radians(a)), tan(radians(27))
    return p - q - 1 / q + 1 / p
