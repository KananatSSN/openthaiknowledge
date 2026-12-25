"""ข้อ 27 — a ≥ (u² + 3)/(u + 1) for some u = 2ˣ > 0, and the least of these is 2, at u = 1: [2, ∞).

``c`` is the 3. The answer is the left end. ``check`` narrows x."""
import math

PARAMS = {'c': 3}
ANSWER = 2
VARIANTS = [{'c': 8}, {'c': 15}, {'c': 1}]


def solve(c):
    return 2 * math.sqrt(1 + c) - 2


def check(c):
    need = lambda x: (4 ** x + c) / (2 ** x + 1)
    lo, hi = -10.0, 10.0
    for _ in range(100):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if need(a) > need(b) else (lo, b)
    return need(lo)
