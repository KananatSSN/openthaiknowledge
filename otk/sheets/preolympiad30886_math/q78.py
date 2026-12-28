"""ข้อ 78 — ∠BCD = 60° (alternate) puts CF at 120° below the line on the left; ∠ECF = 180 − 60 − 65 = 55°.

``check`` measures the angle between the rays."""
import math

PARAMS = {'abc': 60, 'dce': 65}
ANSWER = 55
VARIANTS = [{'abc': 50}, {'dce': 40}, {'abc': 72, 'dce': 58}]


def solve(abc=60, dce=65):
    return 180 - abc - dce


def check(abc=60, dce=65):
    e = (math.cos(math.radians(-dce)), math.sin(math.radians(-dce)))
    b = (math.cos(math.radians(abc)), math.sin(math.radians(abc)))
    return math.degrees(math.acos(-b[0] * e[0] - b[1] * e[1]))   # F is opposite B
