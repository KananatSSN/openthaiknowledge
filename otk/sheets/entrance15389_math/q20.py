"""ข้อ 20 — log₃ x · (1 − ½ + ¼ − …) = (2/3) log₃ x < 1, so x < 3^(3/2).

``check`` adds many terms for sample numbers."""
from fractions import Fraction as F
from math import log

PARAMS = {'rhs': F(1)}
ANSWER = '3'
VARIANTS = [{'rhs': F(1, 3)}]


def solve(rhs=F(1)):
    return {F(1, 2): '1', F(3, 2): '3'}[rhs * F(3, 2)]


def check(rhs=F(1)):
    xs = [k / 10 for k in range(1, 200)]
    ok = {x for x in xs if sum((-1) ** n * log(x) / (2 ** n * log(3)) for n in range(50)) < rhs}
    said = (lambda x: x < 3 ** 0.5, lambda x: x > 3 ** 0.5, lambda x: x < 3 ** 1.5, lambda x: x > 3 ** 1.5)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {x for x in xs if s(x)} == ok)
