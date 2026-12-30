"""ข้อ 18 — 2⁹ · 5 · (3/2)⁷ = 2² · 3⁷ · 5.

``check`` follows the days and factors the number; d is the 7 days."""
PARAMS = {'d': 7}
ANSWER = 5
VARIANTS = [{'d': 5}]


def solve(d=7):
    return d - (9 - d)


def check(d=7):
    n = 2560
    for _ in range(d):
        n = n // 2 * 3
    count = {2: 0, 3: 0}
    for p in count:
        while n % p == 0:
            n //= p
            count[p] += 1
    return count[3] - count[2] if n == 5 else None

