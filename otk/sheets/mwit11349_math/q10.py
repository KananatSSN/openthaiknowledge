"""ข้อ 10 — syrup : sugar : lime = 5 : 3 : 1.5 with 300 cups of syrup: scale 60, total 60·9.5 = 570 cups.

The answer is the total. ``check`` adds the three amounts.
"""

PARAMS = {"ratio": (5, 3, 1.5), "first": 300}
ANSWER = 570.0
VARIANTS = [{"first": 100}, {"ratio": (2, 1, 1)}, {"ratio": (4, 2.5, 0.5), "first": 80}]
TOL = 1e-9


def solve(ratio=(5, 3, 1.5), first=300):
    return first * sum(ratio) / ratio[0]


def check(ratio=(5, 3, 1.5), first=300):
    k = first / ratio[0]
    return sum(k * r for r in ratio)
