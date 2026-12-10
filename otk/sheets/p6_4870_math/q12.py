"""ข้อ 12 — (22/7)·21² = 1386 m² (option 1).

The answer is πr². ``check`` counts grid squares inside the circle and rescales π."""

from fractions import Fraction

PARAMS = {'r': 21, 'pi': '22/7'}
ANSWER = 1386
VARIANTS = [{'r': 14}, {'r': 7}, {'r': 35}]
TOL = 1e-3
NOTE = 'The paper gives no π here; the key uses 22/7.'


def solve(r=21, pi='22/7'):
    v = Fraction(pi) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=21, pi='22/7'):
    import math
    N = 2000
    h = 2 * r / N
    cnt = sum(1 for i in range(N) for j in range(N) if (-r + (i + 0.5) * h) ** 2 + (-r + (j + 0.5) * h) ** 2 < r * r)
    return cnt * h * h * float(Fraction(pi)) / math.pi
