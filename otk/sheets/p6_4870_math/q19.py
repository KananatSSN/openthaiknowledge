"""ข้อ 19 — two laps of 3.14·200 = 628 m are 1256 m (option 2).

The answer is the distance for diameter d and k laps. ``check`` adds lap by lap."""

from fractions import Fraction

PARAMS = {'d': 200, 'k': 2, 'pi': '3.14'}
ANSWER = 1256
VARIANTS = [{'k': 3}, {'d': 100}, {'d': 50, 'k': 4}]
TOL = 1e-9


def solve(d=200, k=2, pi='3.14'):
    v = Fraction(pi) * d * k
    return int(v) if v.denominator == 1 else float(v)


def check(d=200, k=2, pi='3.14'):
    return sum(float(Fraction(pi)) * d for _ in range(k))
