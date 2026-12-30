"""ข้อ 22 — The sine is 1 at t = 4 and −1 at t = 12: the distance is 8.

``check`` tabulates the temperature; k is the 8 in π/8, with the time from 0 to 1.5k."""
from math import pi, sin

PARAMS = {'k': 8}
ANSWER = 8
VARIANTS = [{'k': 6}]


def solve(k=8):
    return k


def check(k=8):
    ts = [j / 16 for j in range(24 * k + 1)]
    return abs(max(ts, key=lambda t: sin(pi * t / k)) - min(ts, key=lambda t: sin(pi * t / k)))
