"""ข้อ 30 — the bottom is cos(36° − 18°)/cos 18° = 1, and cos 36° − cos 72° = ½.

cos 72° is taken ``k`` times. ``check`` evaluates the printed expression."""
import math

PARAMS = {'k': 1}
ANSWER = 0.5
VARIANTS = [{'k': 0}, {'k': 2}, {'k': -1}]


def solve(k):
    r = math.sqrt(5)
    return (r + 1) / 4 - k * (r - 1) / 4


def check(k):
    t = math.radians
    return (math.cos(t(36)) - k * math.cos(t(72))) / (math.sin(t(36)) * math.tan(t(18)) + math.cos(t(36)))
