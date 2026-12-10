"""ข้อ 25 — 3 marbles for 20 baht, so 9 marbles cost 60 baht.

The answer is (n ÷ per) × price. ``check`` buys a set at a time."""

PARAMS = {'per': 3, 'price': 20, 'n': 9}
ANSWER = 60
VARIANTS = [{'n': 12}, {'price': 25}, {'per': 4, 'price': 15, 'n': 20}]


def solve(per=3, price=20, n=9):
    q, r = divmod(n, per)
    return q * price if r == 0 else None


def check(per=3, price=20, n=9):
    got, cost = 0, 0
    while got < n:
        got += per
        cost += price
    return cost if got == n else None
