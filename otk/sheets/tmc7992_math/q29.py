"""ข้อ 29 — sin β = cos α and cos β = sin α leave sin α cos α, sin²α and cos²α: three numbers.

``check`` counts the values for many angles; total is α + β."""
from math import cos, radians, sin

PARAMS = {'total': 90}
ANSWER = 3
VARIANTS = [{'total': 80}]


def solve(total=90):
    return 3 if total == 90 else 4


def check(total=90):
    best = 0
    for k in range(1, 4 * total // 2):
        a, b = radians(k / 4), radians(total - k / 4)
        best = max(best, len({round(p, 10) for p in (sin(a) * sin(b), sin(a) * cos(b), cos(a) * sin(b), cos(a) * cos(b))}))
    return best
