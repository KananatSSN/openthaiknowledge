"""ข้อ 36 — d/80 = T − 15 and d/60 = T − 5 give d = 2400 m and T = 45 minutes; at 50 m/min the walk takes 48 minutes: 3 minutes late.

The answer is minutes early (negative: late). ``check`` tries every distance."""

from fractions import Fraction

PARAMS = {'v1': 80, 'e1': 15, 'v2': 60, 'e2': 5, 'v3': 50}
ANSWER = -3
VARIANTS = [{'v3': 40}, {'v3': 75}, {'e2': 10}]


def solve(v1=80, e1=15, v2=60, e2=5, v3=50):
    d = Fraction(e1 - e2) / (Fraction(1, v2) - Fraction(1, v1))
    T = d / v1 + e1
    v = T - d / v3
    return int(v) if v.denominator == 1 else float(v)


def check(v1=80, e1=15, v2=60, e2=5, v3=50):
    for d in range(1, 100000):
        T1, T2 = Fraction(d, v1) + e1, Fraction(d, v2) + e2
        if T1 == T2:
            v = T1 - Fraction(d, v3)
            return int(v) if v.denominator == 1 else float(v)
    return None
