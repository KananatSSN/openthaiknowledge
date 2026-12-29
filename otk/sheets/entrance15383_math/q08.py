"""ข้อ 8 — 26,000/1.30 = 20,000, which is 2,000 more.

``check`` finds the pay of 2538 that buys the same."""
PARAMS = {'cpi': 130}
ANSWER = 2000
VARIANTS = [{'cpi': 125}, {'cpi': 104}]


def solve(cpi=130):
    return 26000 * 100 / cpi - 18000


def check(cpi=130):
    return next(p for p in range(0, 30000) if p * cpi == 26000 * 100) - 18000
