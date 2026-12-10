"""ข้อ 10 — the units digit is a third of the tens digit and the digits add to 8: 62 (option 2).

The answer is the two-digit number whose units digit is tens/k and whose digit sum is s. ``check`` tries every two-digit number."""

from fractions import Fraction

PARAMS = {'k': 3, 's': 8}
ANSWER = 62
VARIANTS = [{'s': 4}, {'k': 2, 's': 6}, {'k': 4, 's': 5}]


def solve(k=3, s=8):
    v = Fraction(s * k, k + 1)
    t = int(v)
    return 10 * t + t // k if v.denominator == 1 and t % k == 0 else None


def check(k=3, s=8):
    hits = [n for n in range(10, 100) if (n // 10) == k * (n % 10) and n // 10 + n % 10 == s]
    return hits[0] if len(hits) == 1 else None
