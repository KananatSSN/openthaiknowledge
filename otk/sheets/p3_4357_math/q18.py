"""ข้อ 18 — (2,167 + 500) ÷ 3 = 889 baht a doll (option 1).

The answer is (cost + profit) ÷ k. ``check`` tries prices."""

PARAMS = {'cost': 2167, 'profit': 500, 'k': 3}
ANSWER = 889
VARIANTS = [{'profit': 800}, {'k': 1}, {'cost': 1150, 'profit': 250, 'k': 4}]


def solve(cost=2167, profit=500, k=3):
    q, r = divmod(cost + profit, k)
    return q if r == 0 else None


def check(cost=2167, profit=500, k=3):
    for p in range(1, cost + profit + 1):
        if p * k == cost + profit:
            return p
    return None
