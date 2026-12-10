"""ข้อ 15 — twelve turns of a 70 cm wheel cover 12·(22/7)·70 = 2640 cm = 26.4 m (option 2).

The answer is metres for diameter d cm and n turns. ``check`` adds turn by turn."""

from fractions import Fraction

PARAMS = {'d': 70, 'n': 12, 'pi': '22/7'}
ANSWER = 26.4
VARIANTS = [{'n': 20}, {'d': 56}, {'d': 140, 'n': 5}]
TOL = 1e-9
NOTE = 'The paper gives no π here; the key uses 22/7 (3.14 gives 26.376, which rounds to the same option).'


def solve(d=70, n=12, pi='22/7'):
    v = Fraction(pi) * d * n / 100
    return int(v) if v.denominator == 1 else float(v)


def check(d=70, n=12, pi='22/7'):
    return sum(float(Fraction(pi)) * d for _ in range(n)) / 100
