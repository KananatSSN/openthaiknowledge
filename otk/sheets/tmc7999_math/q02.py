"""ข้อ 2 — The middle number is 25⁶⁴/5 = 5¹²⁷, so the largest is 5¹²⁷ + 2.

``check`` finds the largest number by halving; e is the exponent 64."""
PARAMS = {'e': 64}
ANSWER = 5 ** 127 + 2
VARIANTS = [{'e': 3}]


def solve(e=64):
    return 5 ** (2 * e - 1) + 2


def check(e=64):
    lo, hi = 0, 25 ** e
    while hi - lo > 1:
        n = (lo + hi) // 2
        lo, hi = (n, hi) if sum(range(n - 4, n + 1)) <= 25 ** e else (lo, n)
    assert sum(range(lo - 4, lo + 1)) == 25 ** e
    return lo

