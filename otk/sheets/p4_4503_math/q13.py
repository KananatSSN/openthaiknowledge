"""ข้อ 13 — (75,000 − 24,950) ÷ 5 = 10,010 baht each (option 1).

The answer is each child's share. ``check`` deals the money out in rounds."""

PARAMS = {'have': 75000, 'cost': 24950, 'k': 5}
ANSWER = 10010
VARIANTS = [{'cost': 24990}, {'have': 85000}, {'have': 60000, 'cost': 18000, 'k': 6}]


def solve(have=75000, cost=24950, k=5):
    q, r = divmod(have - cost, k)
    return q if r == 0 else (have - cost) / k


def check(have=75000, cost=24950, k=5):
    rest, each = have - cost, 0
    while rest >= k:
        rest -= k
        each += 1
    return each
