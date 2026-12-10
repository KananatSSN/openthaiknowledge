"""ข้อ 1.3 — the father's 9 buckets and Kim's 6 half buckets (12 buckets) fill half the 40.2 L jar: a bucket holds 1 L 675 mL.

The answer is the bucket in millilitres. ``check`` tries bucket sizes."""

from fractions import Fraction

PARAMS = {'jar': 40200, 'full': 9, 'half': 6}
ANSWER = 1675
VARIANTS = [{'jar': 48000}, {'full': 6, 'jar': 36000}, {'half': 10, 'jar': 49000}]
NOTE = "Read as the father's and Kim's water together filling half the jar."


def solve(jar=40200, full=9, half=6):
    v = Fraction(jar, 2) / (full + Fraction(half, 2))
    return int(v) if v.denominator == 1 else float(v)


def check(jar=40200, full=9, half=6):
    return next((b for b in range(1, 10 ** 5) if 2 * (full * b + half * b // 2) == jar and half * b % 2 == 0), None)
