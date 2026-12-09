"""ข้อ 10 — 81 baht is 45% of the cost, so the cost is 180 and a 25% profit means selling at 225 baht.

The answer is the price. ``check`` searches the cost in whole baht.
"""

PARAMS = {"paid": 81, "pct": 45, "profit": 25}
ANSWER = 225.0
VARIANTS = [{"paid": 90}, {"pct": 60, "paid": 120}, {"profit": 40}]
TOL = 1e-9


def solve(paid=81, pct=45, profit=25):
    return paid * 100 / pct * (1 + profit / 100)


def check(paid=81, pct=45, profit=25):
    cost = next(c for c in range(1, 10 ** 6) if c * pct == paid * 100)
    return cost * (100 + profit) / 100
