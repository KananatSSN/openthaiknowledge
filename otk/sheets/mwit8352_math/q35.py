"""ข้อ 3.1.3 (รอบ 2) — likewise across width W with pots B apart: ⌊(W + B)/(2r + B)⌋ columns. Recorded at W = 150, r = 5, B = 3 (11)."""

from .q34 import check as _check
from .q34 import solve as _solve

PARAMS = {"W": 150.0, "r": 5.0, "B": 3.0}
ANSWER = 11
VARIANTS = [{"W": 60.0}, {"r": 2.5, "B": 0.5}, {"W": 11.0, "r": 1.0, "B": 1.0}]
NOTE = "The item asks for the formula ⌊(W + B)/(2r + B)⌋; recorded at one set of sizes."


def solve(W=150.0, r=5.0, B=3.0):
    return _solve(W, r, B)


def check(W=150.0, r=5.0, B=3.0):
    return _check(W, r, B)
