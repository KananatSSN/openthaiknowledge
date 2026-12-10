"""ข้อ 38 — 40(2n + 2) = 9n(n + 2) for consecutive even n, n + 2 gives 9n² − 62n − 80 = 0, so n = 8: 8 and 10 (option 1).

The answer is the pair for multipliers p = 40 and q = 9. ``check`` tries even n."""

PARAMS = {'p': 40, 'q': 9}
ANSWER = (8, 10)
VARIANTS = [{'p': 12, 'q': 5}, {'p': 24, 'q': 7}, {'p': 60, 'q': 11}]
NOTE = 'Variants keep an even whole-number solution.'


def solve(p=40, q=9):
    import math
    # q n^2 + (2q - 2p) n - 2p = 0
    A, B, C = q, 2 * q - 2 * p, -2 * p
    n = (-B + math.sqrt(B * B - 4 * A * C)) / (2 * A)
    n = int(round(n))
    assert q * n * (n + 2) == p * (2 * n + 2)
    return (n, n + 2)


def check(p=40, q=9):
    for n in range(2, 10000, 2):
        if p * (n + n + 2) == q * n * (n + 2):
            return (n, n + 2)
    return None
