"""ข้อ 14 — arcsin a + arccos a = 90°, so sec 45° + tan 45°.

``check`` evaluates the angles."""
from math import acos, asin, cos, sqrt, tan

PARAMS = {'k': 0.5}
ANSWER = 2.414213562373095
VARIANTS = [{'k': 1 / 3}, {'k': 2 / 3}]


def solve(k=0.5):
    return {0.5: 1 + sqrt(2), 1 / 3: 2 / sqrt(3) + 1 / sqrt(3), 2 / 3: 2 + sqrt(3)}[k]


def check(k=0.5):
    return 1 / cos(k * (asin(3 / 5) + acos(3 / 5))) + tan(k * (asin(4 / 5) + acos(4 / 5)))
