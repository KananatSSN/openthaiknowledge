"""ข้อ 1 — −9 − 6 = −15, times −1.

``check`` works from the inside with repeated steps; k is the 6."""
PARAMS = {'k': 6}
ANSWER = 15
VARIANTS = [{'k': 9}]


def solve(k=6):
    return (3 * ((-2) ** 3 - (-5)) - k) * (-1) ** 3


def check(k=6):
    v = 1
    for _ in range(3):
        v *= -2
    v += 5
    v = v + v + v - k
    for _ in range(3):
        v = -v
    return v

