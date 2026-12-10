"""ข้อ 8 — 30 baht a bar, so 270 baht buys 9 bars.

The answer is the bars. ``check`` buys bar by bar."""

PARAMS = {'n': 6, 'price': 180, 'money': 270}
ANSWER = 9
VARIANTS = [{'money': 360}, {'price': 120}, {'n': 4, 'price': 100, 'money': 175}]


def solve(n=6, price=180, money=270):
    return money * n // price


def check(n=6, price=180, money=270):
    k = 0
    while (k + 1) * price <= money * n:
        k += 1
    return k
