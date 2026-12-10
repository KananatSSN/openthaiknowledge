"""ข้อ 12 — doughnuts are 30% of 7600 baht = 2280 baht for 120 pieces, 19 baht each (option 3).

The answer is the price. ``check`` searches whole-baht prices.
"""

PARAMS = {"pct": 30, "total": 7600, "n": 120}
ANSWER = 19
VARIANTS = [{"n": 76}, {"pct": 35, "total": 6000, "n": 100}, {"total": 4000, "n": 60}]


def solve(pct=30, total=7600, n=120):
    v = total * pct / 100 / n
    return int(v) if v == int(v) else v


def check(pct=30, total=7600, n=120):
    hits = [p for p in range(1, total + 1) if 100 * p * n == pct * total]
    return hits[0] if hits else total * pct / 100 / n
