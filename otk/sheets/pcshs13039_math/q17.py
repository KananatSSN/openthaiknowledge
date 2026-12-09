"""ข้อ 2.2 — 0.mn̅ + 0.nm̅ = 11(m + n)/99 = (m + n)/9 = 7/9, so m + n = 7 and the largest mn is 3·4 = 12.

The answer is the largest product. ``check`` adds the repeating decimals as fractions for every pair of digits."""

from fractions import Fraction

PARAMS = {'t': 7}
ANSWER = 12
VARIANTS = [{'t': 5}, {'t': 8}, {'t': 4}]


def solve(t=7):
    return max(m * (t - m) for m in range(0, t + 1) if t - m <= 9)


def check(t=7):
    best = None
    for m in range(10):
        for n in range(10):
            if Fraction(10 * m + n, 99) + Fraction(10 * n + m, 99) == Fraction(t, 9):
                best = max(best or 0, m * n)
    return best
