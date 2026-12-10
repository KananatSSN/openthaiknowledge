"""ข้อ 19 (digest 23) — ∫₀^∞ 2x e^{x²}dx = lim (e^{t²} − 1) = ∞: ลู่ออก.

The answer is "diverges". ``check`` integrates to t = 2, 4 and sees the value grow without settling.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 1.0}
ANSWER = "diverges"
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]


def solve(k=1.0):
    """∫₀^∞ 2x e^{k x²}dx converges (to −1/k) only for k < 0."""
    return "diverges" if k >= 0 else ("converges", -1 / k)


def check(k=1.0):
    def upto(t):
        return gauss(lambda x: 2 * x * math.exp(k * x * x), 0.0, t, 64)

    b, c = upto(8.0), upto(16.0)
    if abs(c - b) < 1e-9 * max(1.0, abs(c)):
        return ("converges", round(c, 9))
    return "diverges"
