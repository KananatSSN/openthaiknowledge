"""ข้อ 38 — cost 100 with a 20% profit sells at 120, which is the label less 20%: the label is 150 baht.

The answer is the label price. ``check`` searches whole-baht labels."""

PARAMS = {'cost': 100, 'off': 20, 'profit': 20}
ANSWER = 150.0
VARIANTS = [{'off': 25}, {'profit': 60}, {'cost': 80}]
TOL = 1e-9


def solve(cost=100, off=20, profit=20):
    return cost * (1 + profit / 100) / (1 - off / 100)


def check(cost=100, off=20, profit=20):
    return float(next(p for p in range(1, 10 ** 6) if p * (100 - off) == cost * (100 + profit)))
