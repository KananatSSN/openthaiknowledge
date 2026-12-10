"""ข้อ 24 — sets cost 48 (orange), 60 (watermelon) and 24 (longan); the least equal spend is ค.ร.น. 240: 5 + 4 + 10 = 19 stamps.

The answer is the stamps. Each drink is (price, bottles per stamp). ``check`` raises the spend until every drink divides it."""

PARAMS = {'drinks': ((16, 3), (20, 3), (12, 2))}
ANSWER = 19
VARIANTS = [{'drinks': ((16, 3), (20, 3))}, {'drinks': ((15, 4), (20, 3), (12, 2))}, {'drinks': ((10, 2), (25, 2), (12, 2))}]


def solve(drinks=((16, 3), (20, 3), (12, 2))):
    import math
    sets = [p * k for p, k in drinks]
    L = math.lcm(*sets)
    return sum(L // s for s in sets)


def check(drinks=((16, 3), (20, 3), (12, 2))):
    sets = [p * k for p, k in drinks]
    spend = max(sets)
    while any(spend % s for s in sets):
        spend += 1
    return sum(spend // s for s in sets)
