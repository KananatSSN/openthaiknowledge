"""ข้อ 79 — BC/DE = AB/AD, not BD/AD, so ง is wrong.

D divides AB with AD : AB = ``t``. ``solve`` uses the ratios, ``check`` coordinates."""
import math
from fractions import Fraction

PARAMS = {'t': Fraction(3, 5)}
ANSWER = 'ง'
VARIANTS = [{'t': Fraction(1, 3)}, {'t': Fraction(1, 2)}, {'t': Fraction(4, 5)}]


def solve(t=Fraction(3, 5)):
    bd_ad = (1 - t) / t
    truth = {'ก': True, 'ข': t == t, 'ค': 1 / bd_ad == t / (1 - t), 'ง': 1 / t == bd_ad}
    return ', '.join(k for k, v in truth.items() if not v)


def check(t=Fraction(3, 5)):
    t = float(t)
    A, B, C = (4.0, 7.0), (0.0, 0.0), (6.0, 0.0)
    D, E = [(A[0] + t * (P[0] - A[0]), A[1] + t * (P[1] - A[1])) for P in (B, C)]
    AB, AC, BC, AD, AE, DE = [math.dist(*s) for s in ((A, B), (A, C), (B, C), (A, D), (A, E), (D, E))]
    BD, EC = math.dist(B, D), math.dist(E, C)
    truth = {'ก': math.isclose(AB / AD, AC / AE) and math.isclose(AB / AD, BC / DE),
             'ข': math.isclose(AD / AB, AE / AC), 'ค': math.isclose(AD / BD, AE / EC),
             'ง': math.isclose(BC / DE, BD / AD)}
    return ', '.join(k for k, v in truth.items() if not v)
