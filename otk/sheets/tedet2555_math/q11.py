"""ข้อ 11 — 2¹⁸ · 5¹¹ = 128 · 10¹¹.

``check`` writes out the number; n is the power 15."""
PARAMS = {'n': 15}
ANSWER = 11
VARIANTS = [{'n': 12}]


def solve(n=15):
    x, s = 2 ** (n + 3 - 11), 0
    while x:
        x, r = divmod(x, 10)
        s += r
    return s


def check(n=15):
    return sum(map(int, str(2 ** n * 5 ** 11 * 8)))

