"""ข้อ 30 — 3.5 + 2 + 0.5 + 1.5 hours after noon in Bangkok, less 6 hours. The answer is the option number.

``check`` follows the local clocks; v is the 2400 km an hour."""
from fractions import Fraction

PARAMS = {'v': 2400}
ANSWER = 3
VARIANTS = [{'v': 1200}]


def solve(v=2400):
    h = 12 + Fraction(8400 + 3600, v) + Fraction(5, 2) - 6
    return {Fraction(27, 2): 3, Fraction(37, 2): None}.get(h)


def check(v=2400):
    t = 13 * 24 + 12 + 8400 / v - 11             # lands in New York
    t += 2 + 0.5 + 3600 / v + 5                  # lands in London
    opts = (12 * 24 + 22.5, 13 * 24 + 11, 13 * 24 + 13.5, 13 * 24 + 19.5, 14 * 24 + 1.5)
    ok = [k for k, o in enumerate(opts, 1) if abs(o - t) < 1e-9]
    return ok[0] if ok else None
