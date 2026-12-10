"""ข้อ 35 — roots r ≤ s in A with r + s ≤ 10 and rs ≤ 10: (1, 1-9), (2, 2-5), (3, 3): 14 of the 100 pairs (a, b), i.e. 7/50
(option 3). The transcript records 14/50; the count gives 14/100.

The answer is the probability. ``n`` is the size of A. ``solve`` lists root pairs; ``check`` tests every (a, b)."""

PARAMS = {'n': 10}
ANSWER = 7 / 50
VARIANTS = [{'n': 6}, {'n': 12}, {'n': 20}]
TOL = 1e-12


def solve(n=10):
    pairs = {(r + s, r * s) for r in range(1, n + 1) for s in range(r, n + 1) if r + s <= n and r * s <= n}
    return len(pairs) / (n * n)


def check(n=10):
    import math
    good = 0
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            d = a * a - 4 * b
            if d >= 0 and math.isqrt(d) ** 2 == d and (a + math.isqrt(d)) % 2 == 0:
                r1, r2 = (a + math.isqrt(d)) // 2, (a - math.isqrt(d)) // 2
                good += 1 <= r2 and r1 <= n
    return good / (n * n)
