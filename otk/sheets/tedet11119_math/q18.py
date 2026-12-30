"""ข้อ 18 — 93 × 39.

``check`` takes the product apart; p is the product."""
PARAMS = {'p': 3627}
ANSWER = 12
VARIANTS = [{'p': 2268}]


def solve(p=3627):
    return next(a + b for a in range(1, 10) for b in range(1, a) if (10 * a + b) * (10 * b + a) == p)


def check(p=3627):
    for x in range(12, 99):
        if p % x == 0 and p // x < x and str(p // x) == str(x)[::-1]:
            return sum(map(int, str(x)))
    return None

