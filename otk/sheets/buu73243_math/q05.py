"""ข้อ 5 — Σ(n − 1)/(n^q + 3n + 4) (q = 5): the terms behave like 1/n^{q−1} = 1/n⁴; by limit comparison ลู่เข้า (iff q − 1 > 1).

The answer is the verdict. ``check`` measures the growth of the integral of the terms (buu73240 ``_verdict``).
"""

from otk.sheets.buu73240_math._verdict import series

PARAMS = {"q": 5.0}
ANSWER = "converges"
VARIANTS = [{"q": 2.0}, {"q": 3.0}, {"q": 2.5}]


def solve(q=5.0):
    return "converges" if q - 1 > 1 else "diverges"


def check(q=5.0):
    return series(lambda x: (x - 1) / (x ** q + 3 * x + 4))
