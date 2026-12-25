"""ข้อ 8 — B is A doubled, and doubling changes neither coefficient: both sentences are false.

B = ``m``·A + ``shift``. The answer is ((1), (2)). ``check`` works the coefficients out."""
import math
from fractions import Fraction

PARAMS = {'m': 2, 'shift': 0}
ANSWER = (False, False)
VARIANTS = [{'shift': 10}, {'m': 3}, {'m': 1, 'shift': 5}]


def solve(m, shift):
    return shift > 0, shift > 0


def check(m, shift):
    A = [10 * k for k in range(10)]
    B = [m * a + shift for a in A]
    spread = lambda X: Fraction(max(X) - min(X), max(X) + min(X))
    mean = lambda X: sum(X) / len(X)
    vary = lambda X: math.sqrt(sum((x - mean(X)) ** 2 for x in X) / 9) / mean(X)
    return spread(A) > spread(B), vary(A) > vary(B) + 1e-9
