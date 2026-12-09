"""ข้อ 3.1.2 — Achilles numbers (powerful, not a perfect power) up to 400: 72, 108, 200, 288, 392, i.e. 5.

The answer is the count. ``solve`` takes the numbers a²b³ ≤ N and removes the perfect powers mᵏ (k > 1, 1 included); ``check``
factorises: all exponents ≥ 2 and their gcd 1.
"""

from math import gcd

from .q13 import _factor

PARAMS = {"N": 400}
ANSWER = 5
VARIANTS = [{"N": 100}, {"N": 1000}, {"N": 5000}]


def solve(N=400):
    powerful = {a * a * b ** 3 for a in range(1, N + 1) for b in range(1, N + 1) if a * a * b ** 3 <= N}
    perfect = {1} | {m ** k for m in range(2, N + 1) for k in range(2, 12) if m ** k <= N}
    return len(powerful - perfect)


def check(N=400):
    out = 0
    for n in range(2, N + 1):
        e = list(_factor(n).values())
        g = 0
        for v in e:
            g = gcd(g, v)
        out += all(v >= 2 for v in e) and g == 1
    return out
