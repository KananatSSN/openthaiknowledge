"""ข้อ 66 — The space diagonal is 2√2·√3 = 2√6.

The edge is k√2. ``check`` applies Pythagoras twice: HF, then BH."""
import math

PARAMS = {'k': 2}
ANSWER = 2 * math.sqrt(6)
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 5}]


def solve(k=2):
    return k * math.sqrt(6)


def check(k=2):
    edge = k * math.sqrt(2)
    hf = math.hypot(edge, edge)
    return math.hypot(hf, edge)
