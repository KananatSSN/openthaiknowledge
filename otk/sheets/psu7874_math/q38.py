"""ข้อ 38 — Σa₂ₙ = ar/(1 − r²) = 20 and Σaₙ² = a²/(1 − r²) = 25 give a/r = 5/4, then r² = 16/17 and a₂ = ar = 5r²/4 = 20/17:
r + s = 37.

The answer is r + s for a₂ = r/s. ``check`` bisects on r numerically."""

from fractions import Fraction

PARAMS = {'even': 20, 'sq': 25}
ANSWER = 37
VARIANTS = [{'even': 10}, {'sq': 40}, {'even': 12, 'sq': 18}]


def solve(even=20, sq=25):
    k = Fraction(sq, even)                   # a/r
    r2 = Fraction(even) / (k + even)          # k r²/(1 − r²) = even
    v = k * r2
    return v.numerator + v.denominator


def check(even=20, sq=25):
    lo, hi = 1e-9, 1 - 1e-12
    for _ in range(300):
        r = (lo + hi) / 2
        a = even * (1 - r * r) / r
        lo, hi = (r, hi) if a * a / (1 - r * r) > sq else (lo, r)
    r = lo
    a = even * (1 - r * r) / r
    v = Fraction(a * r).limit_denominator(1000)
    return v.numerator + v.denominator
