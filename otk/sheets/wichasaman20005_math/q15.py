"""ข้อ 15 — x²/8 − y²/2 = 1: (ก) slopes ±1/2, product −1/4 ✓; (ข) |PF₁ − PF₂| = 2a, squared 32 ✓; (ค) on the right
branch |y| < x/2, so y > x/2 never happens ✓; (ง) the distance product is a²b²/(a² + b²) = 16/10 = 8/5 ✓ — all 4.

The claimed values are parameters: s1 (slope product), s2 ((PF₁ − PF₂)²), m (the line y = mx in ค), s4 (distance
product). ``check`` samples points on both branches and measures each quantity."""
import math
from fractions import Fraction

PARAMS = {'a2': 8, 'b2': 2, 's1': Fraction(-1, 4), 's2': 32, 'm': Fraction(1, 2), 's4': Fraction(8, 5)}
ANSWER = 4
VARIANTS = [{'a2': 9, 'b2': 4}, {'s4': 2}, {'a2': 4, 'b2': 1}]


def solve(a2=8, b2=2, s1=Fraction(-1, 4), s2=32, m=Fraction(1, 2), s4=Fraction(8, 5)):
    ok = [Fraction(-b2, a2) == s1, 4 * a2 == s2, m * m >= Fraction(b2, a2),
          Fraction(a2 * b2, a2 + b2) == s4]
    return sum(ok)


def check(a2=8, b2=2, s1=Fraction(-1, 4), s2=32, m=Fraction(1, 2), s4=Fraction(8, 5)):
    a, b = math.sqrt(a2), math.sqrt(b2)
    c = math.sqrt(a2 + b2)
    # asymptotes: directions where x²/a2 − y²/b2 → 0
    k = math.sqrt(b2 / a2)
    t1 = abs(k * -k - s1) < 1e-12
    pts = [(sg * a * math.cosh(t), b * math.sinh(t)) for t in [x / 10 for x in range(-80, 81)] for sg in (1, -1)]
    t2 = all(abs((math.hypot(x - c, y) - math.hypot(x + c, y)) ** 2 - s2) < 1e-6 for x, y in pts)
    t3 = not any(x > 0 and y > float(m) * x for x, y in pts)
    prods = [abs(b * x - a * y) / c * abs(b * x + a * y) / c for x, y in pts]
    t4 = all(abs(p - float(s4)) < 1e-6 for p in prods)
    return sum([t1, t2, t3, t4])
