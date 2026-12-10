"""ข้อ 11 — 45 − 28 = 17 oranges out of 45 is ((45 − 28)/45) × 100 = 340/9 ≈ 37.8% (option 1). The answer is the value of that expression. A value that is not a whole number is recorded as (numerator, denominator) in lowest terms. ``check`` searches for the percentage in hundredths of a percent, and otherwise reduces the fraction by the greatest common factor."""

from fractions import Fraction

PARAMS = {'part': 28, 'whole': 45}
ANSWER = (340, 9)
VARIANTS = [{'part': 27}, {'whole': 50}, {'part': 13, 'whole': 21}]


def solve(part=28, whole=45):
    v = Fraction((whole - part) * 100, whole)
    return (v.numerator, v.denominator) if v.denominator != 1 else v.numerator


def check(part=28, whole=45):
    top = (whole - part) * 100
    for k in range(0, 1000001):
        if k * whole == top * 100:
            return k // 100 if k % 100 == 0 else k / 100
    g = max(d for d in range(1, whole + 1) if top % d == 0 and whole % d == 0)
    return (top // g, whole // g) if whole // g != 1 else top // g
