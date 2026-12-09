"""ข้อ 14 — bought 30% off the label, resold at 25% above cost: 0.7 × 1.25 = 0.875 of the label, 12.5% below it (option 4).

The answer is the percentage below the label. ``check`` uses a label of 10,000 satang.
"""

PARAMS = {"off": 30, "up": 25}
ANSWER = 12.5
VARIANTS = [{"off": 20}, {"up": 40}, {"off": 50, "up": 50}]
TOL = 1e-9


def solve(off=30, up=25):
    return (1 - (1 - off / 100) * (1 + up / 100)) * 100


def check(off=30, up=25):
    label = 10000
    cost = label * (100 - off) // 100
    sale = cost * (100 + up) / 100
    return (label - sale) * 100 / label
