"""ข้อ 3 — with tan θ = √2, tan 2θ = 2√2/(1 − 2) = −2√2, so sec² 2θ = 1 + 8 = 9.

tan²θ = t2; sec²2θ = (1 + t2)²/(1 − t2)². ``check`` evaluates with math.atan and math.cos."""
import math
from fractions import Fraction

PARAMS = {'t2': 2}
ANSWER = 9
TOL = 1e-9
VARIANTS = [{'t2': 3}, {'t2': Fraction(1, 4)}, {'t2': 5}]


def solve(t2=2):
    if t2 == 1:
        return None
    return Fraction((1 + t2) ** 2) / (1 - t2) ** 2


def check(t2=2):
    return 1 / math.cos(2 * math.atan(math.sqrt(t2))) ** 2
