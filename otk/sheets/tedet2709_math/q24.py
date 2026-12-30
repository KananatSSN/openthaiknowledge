"""ข้อ 24 — 12 ÷ (A − 1) is whole for A − 1 = 1, 2, 3, 4, 6, 12.

``check`` tries every A; n is the 24."""
PARAMS = {'n': 24}
ANSWER = 34
VARIANTS = [{'n': 20}]


def solve(n=24):
    half = n // 2
    return sum(d + 1 for d in range(1, half + 1) if half % d == 0)


def check(n=24):
    return sum(a for a in range(2, n + 2) if n % (2 * a - 2) == 0)

