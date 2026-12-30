"""ข้อ 1 — (√3 + 1)² − 2 = 2 + 2√3 and (√3 − 1)(2 + 2√3) = 2 · 2 = 4, none of the options.

``check`` multiplies floating numbers; q is the 2 under the root."""
from math import sqrt

PARAMS = {'q': 2}
ANSWER = 4
TOL = 1e-9
VARIANTS = [{'q': 1}]


def solve(q=2):
    # (√3 − 1)(4 + 2√3 − q)
    return (4 - q) * (sqrt(3) - 1) + 2 * (3 - sqrt(3))


def check(q=2):
    return (sqrt(3) - 1) * (sqrt(3) - sqrt(q) + 1) * (sqrt(3) + sqrt(q) + 1)

