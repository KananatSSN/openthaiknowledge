"""ข้อ 16 — tan A = (3 + 2√3) − (2 + 2√3) = 1, and tan B, tan C are the roots √3 and 2 + √3 of t² − (2 + 2√3)t + 3 + 2√3 = 0. C = 75° = 5π/12.

``t`` is the claimed tan C and ``part`` the claimed C/π. The answer is (ก, ข). ``check`` finds B by bisection with B + C = 135°."""
import math
from fractions import Fraction

PARAMS = {'t': 2 + math.sqrt(3), 'part': Fraction(5, 12)}
ANSWER = (True, True)
VARIANTS = [{'t': math.sqrt(3)}, {'part': Fraction(1, 3)}, {'t': 3, 'part': Fraction(3, 8)}]


def solve(t, part):
    p, q = 2 + 2 * math.sqrt(3), 3 + 2 * math.sqrt(3)
    c = (p + math.sqrt(p * p - 4 * q)) / 2
    return abs(t - c) < 1e-9, abs(math.atan(c) / math.pi - part) < 1e-9


def check(t, part):
    want = 2 + 2 * math.sqrt(3)
    lo, hi = math.radians(45.001), math.radians(67.5)     # the sum falls as B comes closer to C
    for _ in range(200):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if math.tan(b) + math.tan(math.radians(135) - b) > want else (lo, b)
    c = math.radians(135) - lo
    assert abs(math.tan(lo) * math.tan(c) - 3 - 2 * math.sqrt(3)) < 1e-6
    return abs(t - math.tan(c)) < 1e-6, abs(c / math.pi - part) < 1e-6
