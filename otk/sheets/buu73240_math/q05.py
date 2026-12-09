"""ข้อ 5 — Σ√(n² + n + 2)/(4n^q + n − 1) (q = 3): the terms behave like 1/(4n^{q−1}) = 1/(4n²); by limit comparison with Σ1/n²,
ลู่เข้า (converges iff q − 1 > 1).

The answer is the verdict. ``check`` measures the growth of the integral of the terms (``_verdict``).
"""

import math

from ._verdict import series

PARAMS = {"q": 3.0}
ANSWER = "converges"
VARIANTS = [{"q": 2.0}, {"q": 4.0}, {"q": 2.5}]


def solve(q=3.0):
    return "converges" if q - 1 > 1 else "diverges"


def check(q=3.0):
    return series(lambda x: math.sqrt(x * x + x + 2) / (4 * x ** q + x - 1))
