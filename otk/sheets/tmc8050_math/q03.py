"""ข้อ 3 — 2f(3) = log₃ 144 = 2 + 4 log₃ 2 and g(9) = log₉ 3 = 1/2: the product is 1 + 2 log₃ 2.

``check`` evaluates the half sum and half difference; q is the argument of g."""
from math import log

PARAMS = {'q': 9}
ANSWER = 1 + 2 * log(2) / log(3)
VARIANTS = [{'q': 3}]


def solve(q=9):
    return log(144, 3) * log(3, q)


def check(q=9):
    def parts(x):
        s, d = log(36) / log(x), log(4) / log(x)
        return (s + d) / 2, (s - d) / 2
    return 2 * parts(3)[0] * parts(q)[1]
