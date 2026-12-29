"""ข้อ 7 — 210 = 2 · 3 · 5 · 7 has 2⁴ divisors.

``check`` tries every number."""
PARAMS = {'n': 210}
ANSWER = 16
VARIANTS = [{'n': 180}, {'n': 30}]


def solve(n=210):
    out, d = 1, 2
    while n > 1:
        k = 0
        while n % d == 0:
            n, k = n // d, k + 1
        out, d = out * (k + 1), d + 1
    return out


def check(n=210):
    return sum(n % k == 0 for k in range(1, n + 1))
