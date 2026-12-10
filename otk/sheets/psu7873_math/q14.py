"""ข้อ 14 — each term is (√(2k + 1) − √(2k − 1))/2, so the sum is (√(2n + 1) − 1)/2; 9 ≤ it ≤ 49 means 361 ≤ 2n + 1 ≤ 9801, n = 180 to
4900: 4721 values.

The answer is the count. ``check`` adds the terms one by one."""

PARAMS = {'lo': 9, 'hi': 49}
ANSWER = 4721
VARIANTS = [{'hi': 20}, {'lo': 3}, {'lo': 5, 'hi': 10}]


def solve(lo=9, hi=49):
    n_lo = ((2 * lo + 1) ** 2 - 1 + 1) // 2
    n_hi = ((2 * hi + 1) ** 2 - 1) // 2
    return n_hi - n_lo + 1


def check(lo=9, hi=49):
    import math
    s, n, count = 0.0, 0, 0
    while True:
        n += 1
        s += 1 / (math.sqrt(2 * n - 1) + math.sqrt(2 * n + 1))
        if s > hi + 1e-9:
            return count
        if s >= lo - 1e-9:
            count += 1
