"""ข้อ 5 — |u − v| = 25, so |w| = 5 against (3, −4): w = (−3, 4), and −150 − 71 + 46 = −175.

``check`` tries whole-number vectors w; k is the 5 in 1/5."""
from math import hypot

PARAMS = {'k': 5}
ANSWER = -175
VARIANTS = [{'k': 2.5}]


def solve(k=5):
    t = -(25 / k) / 5
    w = (3 * t, -4 * t)
    return -150 + (5 * w[0] - 14 * w[1]) + (-2 * w[0] + 10 * w[1])


def check(k=5):
    u, v, found = (-2, 10), (5, -14), []
    for x in range(-40, 41):
        for y in range(-40, 41):
            s = (u[0] + v[0], u[1] + v[1])
            if x * s[1] == y * s[0] and x * s[0] + y * s[1] < 0 and abs(hypot(x, y) * k - hypot(u[0] - v[0], u[1] - v[1])) < 1e-9:
                found.append(u[0] * v[0] + u[1] * v[1] + v[0] * x + v[1] * y + u[0] * x + u[1] * y)
    assert len(found) == 1
    return found[0]
