"""ข้อ 81 — (4/3)πR³ − 4πR² = ((4R − 12)/3)πR².

The answer is the difference at the sample R. ``check`` adds up slices and rings of the sphere."""
import math

PARAMS = {'R': 5}
ANSWER = 200 * math.pi / 3
VARIANTS = [{'R': 6}, {'R': 4}, {'R': 10}]
TOL = 1e-3


def solve(R=5):
    return (4 * R - 12) / 3 * math.pi * R * R


def check(R=5):
    n = 20_000
    ts = [math.pi * (i + 0.5) / n for i in range(n)]
    volume = sum(math.pi * (R * math.sin(t)) ** 2 * R * math.sin(t) for t in ts) * math.pi / n
    surface = sum(2 * math.pi * R * math.sin(t) * R for t in ts) * math.pi / n
    return volume - surface
