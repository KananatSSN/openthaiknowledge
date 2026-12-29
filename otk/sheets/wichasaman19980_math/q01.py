"""ข้อ 1 — 0.8ⁿ first falls below 0.4 at n = 5 (0.8⁴ = 0.4096), so the year is 2564 + 5 = 2569.

``check`` lowers the price year by year in exact integers."""
import math

PARAMS = {'price': 1_000_000, 'pct': 20, 'limit': 400_000, 'year': 2564}
ANSWER = 2569
VARIANTS = [{'pct': 10}, {'limit': 250_000}, {'price': 900_000, 'pct': 15, 'limit': 300_000}]


def solve(price=1_000_000, pct=20, limit=400_000, year=2564):
    return year + math.floor(math.log(limit / price) / math.log(1 - pct / 100)) + 1


def check(price=1_000_000, pct=20, limit=400_000, year=2564):
    n = 0
    while price * (100 - pct) ** n >= limit * 100 ** n:
        n += 1
    return year + n
