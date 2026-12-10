"""ข้อ 13 — with $50 and one of each item at most, the cheapest four (5 + 8 + 10 + 12 = 35) fit and five do not (55) (option 4).

The answer is the most items, one of each, that the budget buys. ``check`` tries every subset."""

PARAMS = {'budget': 50, 'prices': [25, 10, 5, 8, 12, 20]}
ANSWER = 4
VARIANTS = [{'budget': 55}, {'budget': 34}, {'prices': [25, 10, 15, 8, 12, 20]}]


def solve(budget=50, prices=[25, 10, 5, 8, 12, 20]):
    t, k = 0, 0
    for p in sorted(prices):
        if t + p > budget:
            break
        t, k = t + p, k + 1
    return k


def check(budget=50, prices=[25, 10, 5, 8, 12, 20]):
    from itertools import combinations
    return max(r for r in range(len(prices) + 1) for c in combinations(prices, r) if sum(c) <= budget)
