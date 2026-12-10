"""ข้อ 16 — three rounds of 2·3.14·100 = 628 wa need 1884 wa (option 4).

The answer is the wire for radius r and k rounds. ``check`` adds round by round."""

from fractions import Fraction

PARAMS = {'r': 100, 'k': 3, 'pi': '3.14'}
ANSWER = 1884
VARIANTS = [{'k': 4}, {'r': 50}, {'r': 35, 'k': 2}]
TOL = 1e-9


def solve(r=100, k=3, pi='3.14'):
    v = 2 * Fraction(pi) * r * k
    return int(v) if v.denominator == 1 else float(v)


def check(r=100, k=3, pi='3.14'):
    return sum(2 * float(Fraction(pi)) * r for _ in range(k))
