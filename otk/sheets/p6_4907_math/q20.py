"""ข้อ 20 — 1.2 × 2 × 3 = 7.2 m³ at 500 baht is 3600 baht (option 2).

The answer is the cost for sizes width cm, length m, thickness cm. The item asks for the number sentence; the answer records its value. ``check`` works in cm³."""

from fractions import Fraction

PARAMS = {'w_cm': 120, 'ln_m': 2, 't_cm': 300, 'rate': 500}
ANSWER = 3600
VARIANTS = [{'rate': 450}, {'t_cm': 50}, {'w_cm': 20, 'ln_m': 4, 't_cm': 10, 'rate': 1200}]
TOL = 1e-9
NOTE = 'The thickness 300 cm is printed as is.'


def solve(w_cm=120, ln_m=2, t_cm=300, rate=500):
    v = Fraction(w_cm, 100) * ln_m * Fraction(t_cm, 100) * rate
    return int(v) if v.denominator == 1 else float(v)


def check(w_cm=120, ln_m=2, t_cm=300, rate=500):
    return w_cm * (100 * ln_m) * t_cm / 1000000 * rate
