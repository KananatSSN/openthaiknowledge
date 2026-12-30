"""ข้อ 12 — 4 m, 10 s and three round trips of 8 m.

``check`` drives second by second along the graph; t is the 30 s."""
from fractions import Fraction

PARAMS = {'t': 30}
ANSWER = 38
VARIANTS = [{'t': 45}]


def solve(t=30):
    return 4 + 10 + Fraction(8 * t, 10)


def check(t=30):
    place = lambda s: Fraction(4 * min(s % 10, 10 - s % 10), 5)
    far = max(place(s) for s in range(60))
    round_trip = next(s for s in range(1, 60) if place(s) == 0)
    return far + round_trip + sum(abs(place(s + 1) - place(s)) for s in range(t))

