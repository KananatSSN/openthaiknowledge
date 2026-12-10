"""ข้อ 12 — AB ∥ CD with BE across them gives 2a + a = 90 at E, so a = 30; then ∠BAE = ∠DAE = 30°, ∠ADE = 120°, ∠ADC = 60° and the
reflex angle is 300°.

The answer is the reflex angle ADC. The figure is read as the transcript describes it. ``check`` sums the triangles' angles."""

from fractions import Fraction

PARAMS = {'k': 2, 'aeb': 90}
ANSWER = 300
VARIANTS = [{'aeb': 105}, {'k': 3}, {'k': 1, 'aeb': 80}]
NOTE = 'Read as ∠ABE (= 2a) and ∠AED (= a) sharing the right angle at E across the parallels.'


def solve(k=2, aeb=90):
    a = Fraction(aeb, k + 1)
    bae = 180 - aeb - k * a
    ade = 180 - a - bae
    v = 360 - (180 - ade)
    return int(v) if v.denominator == 1 else float(v)


def check(k=2, aeb=90):
    for i in range(1, 1800):
        a = i / 10
        if abs(k * a + a - aeb) < 1e-9:
            bae = 180 - aeb - k * a
            ade = 180 - bae - a
            v = 180 + ade
            return int(round(v)) if abs(v - round(v)) < 1e-9 else v
    return None
