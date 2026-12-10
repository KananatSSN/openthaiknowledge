"""ข้อ 14 — a + b = 10000 and 0.07a + 0.11b = 940 give a = 4000, b = 6000 (option 3).

The answer is (A, B) for total T, rates and dividend D. ``check`` tries amounts in steps of 100."""

from fractions import Fraction

PARAMS = {'T': 10000, 'ra': '0.07', 'rb': '0.11', 'D': 940}
ANSWER = (4000, 6000)
VARIANTS = [{'D': 900}, {'T': 20000, 'D': 1600}, {'ra': '0.05', 'rb': '0.08', 'D': 650}]


def solve(T=10000, ra='0.07', rb='0.11', D=940):
    ra_, rb_ = Fraction(ra), Fraction(rb)
    b = (D - ra_ * T) / (rb_ - ra_)
    a = T - b
    return (int(a), int(b)) if b.denominator == 1 else (float(a), float(b))


def check(T=10000, ra='0.07', rb='0.11', D=940):
    for a in range(0, T + 1, 100):
        b = T - a
        if abs(float(Fraction(ra)) * a + float(Fraction(rb)) * b - D) < 1e-9:
            return (a, b)
    return None
