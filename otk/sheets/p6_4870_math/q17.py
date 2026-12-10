"""ข้อ 17 — 628 ÷ 3.14 = 200 cm (option 4).

The answer is the diameter for circumference C. ``check`` tries diameters."""

from fractions import Fraction

PARAMS = {'C': 628, 'pi': '3.14'}
ANSWER = 200
VARIANTS = [{'C': 314}, {'C': 942}, {'C': 157}]
NOTE = 'The paper gives no π here; the key uses 3.14.'


def solve(C=628, pi='3.14'):
    v = Fraction(C) / Fraction(pi)
    return int(v) if v.denominator == 1 else float(v)


def check(C=628, pi='3.14'):
    for d in range(1, 100000):
        if abs(float(Fraction(pi)) * d - C) < 1e-9:
            return d
    return C / float(Fraction(pi))
