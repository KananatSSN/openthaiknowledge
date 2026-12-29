"""ข้อ 19 — √(65² − 63²) = √256 = 16 cm.

``check`` tries whole heights."""
import math

PARAMS = {'base': 63, 'hyp': 65}
ANSWER = 16
VARIANTS = [{'base': 60, 'hyp': 61}, {'base': 24, 'hyp': 25}, {'base': 15, 'hyp': 17}]


def solve(base=63, hyp=65):
    return math.sqrt((hyp - base) * (hyp + base))


def check(base=63, hyp=65):
    return next(h for h in range(1, hyp) if h * h + base * base == hyp * hyp)
