"""ข้อ 1.11 — the largest equal box is ห.ร.ม.(108, 90, 126) = 18: 6, 5 and 7 boxes selling for 1080 + 800 + 980 = 2860, a profit of 660.

The answer is the profit. ``check`` tries box sizes."""

PARAMS = {'cost': 2200, 'n': (108, 90, 126), 'p': (180, 160, 140)}
ANSWER = 660
VARIANTS = [{'cost': 2000}, {'p': (200, 160, 140)}, {'n': (72, 90, 126)}]


def solve(cost=2200, n=(108, 90, 126), p=(180, 160, 140)):
    import math
    g = math.gcd(*n)
    return sum(x // g * q for x, q in zip(n, p)) - cost


def check(cost=2200, n=(108, 90, 126), p=(180, 160, 140)):
    g = max(d for d in range(1, min(n) + 1) if all(x % d == 0 for x in n))
    return sum(q for x, q in zip(n, p) for _ in range(x // g)) - cost
