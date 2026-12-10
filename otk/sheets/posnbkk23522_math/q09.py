"""ข้อ 9 — junior students 16050 (5/8 of 25680), junior boys 5850 (39/107); 14% of them, 819, passed; 76/135 of 2025 is 1140, so 321
senior girls passed.

The answer is the count. ``check`` follows the shares step by step in floats."""

from fractions import Fraction

PARAMS = {'total': 25680, 'passed': 2025, 'pct': 14, 'prob': (76, 135)}
ANSWER = 321
VARIANTS = [{'pct': 10}, {'prob': (4, 9)}, {'pct': 12, 'prob': (2, 3)}]
TOL = 1e-9


def solve(total=25680, passed=2025, pct=14, prob=(76, 135)):
    junior = Fraction(total * 5, 8)
    boys = junior * 39 / 107
    jb = boys * pct / 100
    v = passed * Fraction(*prob) - jb
    return int(v) if v.denominator == 1 else float(v)


def check(total=25680, passed=2025, pct=14, prob=(76, 135)):
    junior = total * 5 / 8
    jg_parts, jb_parts = 68, 39
    boys = junior / (jg_parts + jb_parts) * jb_parts
    v = passed * prob[0] / prob[1] - boys * pct / 100
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
