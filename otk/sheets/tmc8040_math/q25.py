"""ข้อ 25 — n(n + 1)/2 = (n + 1)(n + 2)/2 · x gives x = n/(n + 2) = 5110/5112.

``check`` searches n; a is the 2555, with a + 1 below it."""
from fractions import Fraction

PARAMS = {'a': 2555}
ANSWER = 5110
VARIANTS = [{'a': 999}]


def solve(a=2555):
    return 2 * a


def check(a=2555):
    left = right = 0
    right = 1
    for n in range(1, 10 ** 5):
        left += n
        right += n + 1
        if left * (a + 1) == right * a:
            return n
    return Fraction(0)
