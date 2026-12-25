"""ข้อ 21 — 1 − r⁵ = 275/243 gives r = −2/3 and a₁ = 405; the new series has ratio r/2, so its sum is 405/(4/3) = 303.75.

``five`` and ``whole`` are the two given sums, ``div`` the 2 of 1/2ⁿ⁻¹. ``check`` bisects for r and adds 400 terms."""
from fractions import Fraction

PARAMS = {'five': 275, 'whole': 243, 'div': 2}
ANSWER = Fraction(1215, 4)
VARIANTS = [{'five': 211}, {'five': 31, 'whole': 32}, {'five': 33, 'whole': 32, 'div': 3}]


def solve(five, whole, div):
    q = 1 - Fraction(five, whole)
    root = lambda n: round(n ** 0.2)
    r = Fraction(root(abs(q.numerator)), root(q.denominator)) * (1 if q > 0 else -1)
    if r ** 5 != q:
        return None
    return whole * (1 - r) / (1 - r / div)


def check(five, whole, div):
    first5 = lambda r: sum(whole * (1 - r) * r ** k for k in range(5))
    lo, hi = -0.99, 0.99                                 # falls as r grows
    for _ in range(100):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if first5(r) > five else (lo, r)
    return sum(whole * (1 - lo) * lo ** k / div ** k for k in range(400))
