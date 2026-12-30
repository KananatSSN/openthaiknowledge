"""ข้อ 15 — 204,950 − 169,199 = 35,751 = 102 · 701 ÷ 2.

``check`` adds number after number; r is the result."""
PARAMS = {'r': 169199}
ANSWER = 401
VARIANTS = [{'r': 169600}]


def solve(r=169199):
    take = 100 * (2000 + 2099) // 2 - r
    return next(n for n in range(300, 3000) if (n - 299) * (300 + n) == 2 * take)


def check(r=169199):
    left, n = sum(range(2000, 2100)) - r, 299
    while left > 0:
        n += 1
        left -= n
    return n if left == 0 else None

