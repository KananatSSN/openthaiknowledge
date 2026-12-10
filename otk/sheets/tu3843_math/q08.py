"""ข้อ 8 — 50a + 10b + 5c = 200 with a, b, c ≥ 1: 27 ways.

The answer is the count. ``solve`` counts b for each a; ``check`` tries every triple."""

PARAMS = {'prices': (50, 10, 5), 'money': 200}
ANSWER = 27
VARIANTS = [{'money': 150}, {'prices': (40, 10, 5)}, {'money': 300}]


def solve(prices=(50, 10, 5), money=200):
    p, q, r = prices
    n = 0
    for a in range(1, money // p + 1):
        rest = money - p * a
        for b in range(1, rest // q + 1):
            if (rest - q * b) > 0 and (rest - q * b) % r == 0:
                n += 1
    return n


def check(prices=(50, 10, 5), money=200):
    p, q, r = prices
    return sum(1 for a in range(1, 50) for b in range(1, 100) for c in range(1, 100) if p * a + q * b + r * c == money)
