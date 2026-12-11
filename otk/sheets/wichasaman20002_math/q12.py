"""ข้อ 12 — 6500 = 235n + n², so n² + 235n − 6500 = 0 and n = 25, in (20, 30).

The answer is the option interval (lo, hi) holding n. ``check`` tries every class size."""

import math

OPTIONS = ((10, 20), (20, 30), (30, 40), (40, 50), (50, 60))
PARAMS = {'money': 6500, 'price': 235}
ANSWER = (20, 30)
VARIANTS = [{'money': 8225, 'price': 200}, {'money': 3975, 'price': 250}, {'money': 8775, 'price': 150}]


def _pick(n):
    hits = [o for o in OPTIONS if o[0] < n < o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(money=6500, price=235):
    d = price * price + 4 * money
    r = math.isqrt(d)
    return _pick((r - price) // 2) if r * r == d else None


def check(money=6500, price=235):
    hits = [n for n in range(1, 1000) if money - price * n == n * n]
    return _pick(hits[0]) if len(hits) == 1 else None
