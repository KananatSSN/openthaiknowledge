"""ข้อ 18 — w is at 120° and w + 1 at 60°, both of size 1; the powers agree when 60°·n is a whole turn: n = 6.

``t`` is the imaginary part √3/2; the real part −½ makes |w + 1| = |w|. ``check`` multiplies the powers."""
import math
from fractions import Fraction

PARAMS = {'t': math.sqrt(3) / 2}
ANSWER = 6
VARIANTS = [{'t': 0.5}, {'t': math.sqrt(3) / 6}, {'t': (math.sqrt(2) + 1) / 2}]


def solve(t):
    turn = Fraction((180 - 2 * math.degrees(math.atan(2 * t))) / 360).limit_denominator(1000)
    return turn.denominator


def check(t):
    w = complex(-0.5, t)
    p, q = 1, 1
    for n in range(1, 1000):
        p, q = p * (w + 1), q * w
        if abs(p - q) < 1e-9 * abs(q):
            return n
    return None
