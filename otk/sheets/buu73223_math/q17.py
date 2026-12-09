"""ข้อ 17 — Σ 1/(n^{p} + c) (p = 3/2, c = 5): n^{p}aₙ → 1 > 0 and Σ 1/n^{p} converges (p > 1), so ลู่เข้า by limit comparison.

The answer is (True, "limit comparison"). ``check`` watches n^{p}aₙ settle at large n (``_tests``).
"""

from ._tests import numeric

PARAMS = {"p": 1.5, "c": 5.0}
ANSWER = (True, "limit comparison")
VARIANTS = [{"p": 2.0}, {"c": 1.0}, {"p": 3.0, "c": 10.0}]


def solve(p=1.5, c=5.0):
    return (True, "limit comparison") if p > 1 else (False, "limit comparison")


def check(p=1.5, c=5.0):
    return numeric(lambda n: 1 / (n ** p + c), p)
