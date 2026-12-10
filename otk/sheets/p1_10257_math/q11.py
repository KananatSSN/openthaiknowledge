"""ข้อ 11 — 10 limes for 12 baht, so 50 limes cost 60 baht; from 100 baht the change is 40.

The answer is paid − (n ÷ per) × price. ``check`` buys a bag of 10 at a time."""

PARAMS = {'per': 10, 'price': 12, 'n': 50, 'paid': 100}
ANSWER = 40
VARIANTS = [{'n': 30}, {'price': 15}, {'per': 5, 'price': 8, 'n': 40, 'paid': 100}]


def solve(per=10, price=12, n=50, paid=100):
    q, r = divmod(n, per)
    return paid - q * price if r == 0 else None


def check(per=10, price=12, n=50, paid=100):
    got = 0
    while got < n:
        got += per
        paid -= price
    return paid if got == n else None
