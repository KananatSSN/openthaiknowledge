"""ข้อ 22 — sin β = cos α, so the products are sc, s², c², cs with s = sin α < c = cos α: three different values.

``check`` counts the values for several α; total is the sum 90°."""
from math import cos, radians, sin

PARAMS = {'total': 90}
ANSWER = 3
VARIANTS = [{'total': 80}]


def solve(total=90):
    return 3 if total == 90 else 4


def check(total=90):
    most = 0
    for a in range(1, total // 2):
        p, q = radians(a), radians(total - a)
        most = max(most, len({round(f(p) * g(q), 9) for f in (sin, cos) for g in (sin, cos)}))
    return most
