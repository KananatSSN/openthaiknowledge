"""ข้อ 7 — x = cis(±π/6), so the value is 2 cos(2538π/6) = 2 cos 423π = −2.

``check`` runs the recurrence s(k + 1) = √3·s(k) − s(k − 1) in the form p + q√3; n is the power."""
from math import cos, pi, sqrt

PARAMS = {'n': 2538}
ANSWER = -2
VARIANTS = [{'n': 2537}]


def solve(n=2538):
    return 2 * cos((n % 12) * pi / 6)


def check(n=2538):
    before, now = (2, 0), (0, 1)
    for _ in range(n - 1):
        before, now = now, (3 * now[1] - before[0], now[0] - before[1])
    return now[0] + now[1] * sqrt(3)
