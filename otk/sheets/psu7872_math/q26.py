"""ข้อ 26 — with B = b: A = 2b, C = 2b − 10, D = (2b − 10)/4; 10A + 20B + 50C + 100D = 190b − 750 = 1340 gives b = 11 and 22 + 11 + 12 +
3 = 48 items.

The answer is the total count. ``check`` tries every b."""

from fractions import Fraction

PARAMS = {'prices': (10, 20, 50, 100), 'total': 1340}
ANSWER = 48
VARIANTS = [{'total': 1910}, {'total': 2860}, {'prices': (5, 20, 50, 100), 'total': 1120}]


def solve(prices=(10, 20, 50, 100), total=1340):
    pa, pb, pc, pd = prices
    # A = 2b, C = 2b − 10, D = (2b − 10)/4
    b = Fraction(total + 10 * pc + Fraction(10, 4) * pd, 2 * pa + pb + 2 * pc + Fraction(2, 4) * pd)
    A, C = 2 * b, 2 * b - 10
    D = C / 4
    n = A + b + C + D
    return int(n) if n.denominator == 1 else None


def check(prices=(10, 20, 50, 100), total=1340):
    pa, pb, pc, pd = prices
    for b in range(0, 1000):
        A, C = 2 * b, 2 * b - 10
        if C < 0 or C % 4:
            continue
        D = C // 4
        if pa * A + pb * b + pc * C + pd * D == total:
            return A + b + C + D
    return None
