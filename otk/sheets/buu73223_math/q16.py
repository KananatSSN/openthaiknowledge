"""ข้อ 16 — Σ n/ln n (from n = 2; n = 1 is undefined): n/ln n → ∞ ≠ 0, so ลู่ออก by the nth-term test.

The answer is (converges, test) = (False, "nth-term"). ``solve`` applies the rule (nᵏ/ln n → ∞ for k > 0); ``check``
evaluates terms at large n (``_tests``).
"""

import math

from ._tests import numeric

PARAMS = {"k": 1.0}
ANSWER = (False, "nth-term")
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]


def solve(k=1.0):
    return (False, "nth-term") if k > 0 else (None, "inconclusive")


def check(k=1.0):
    return numeric(lambda n: n ** k / math.log(n))
