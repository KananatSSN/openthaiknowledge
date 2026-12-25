"""ข้อ 2 — I(a) = 2a³/3 − 2a is 0 at 0 and √3, negative between and positive after: only choice 4 is true.

``k`` is the 1 in x² − 1. The answer lists the true sentences. ``check`` adds strips for sample values of a."""
import math

PARAMS = {'k': 1}
ANSWER = (4,)
VARIANTS = [{'k': 0}, {'k': 3}, {'k': -1}]


def solve(k):
    # I(a) = 2a(a² − 3k)/3, and I(0) = 0 spoils choice 1
    return tuple(i for i, r in enumerate((False, k <= 0, 3 * k > 4, k > 0), 1) if r)


def check(k):
    def I_(a):                                            # Simpson's rule is exact here
        return (2 * a) / 6 * ((a * a - k) - 4 * k + (a * a - k))
    A = [j / 10 for j in range(0, 101)] + [math.sqrt(3 * max(k, 0))]
    zero = lambda a: abs(I_(a)) < 1e-9
    right = (all(I_(a) > 1e-9 for a in A), all(a == 0 for a in A if zero(a)), any(a > 2 and I_(a) < -1e-9 for a in A),
             any(a != 0 and zero(a) for a in A))
    return tuple(i for i, r in enumerate(right, 1) if r)
