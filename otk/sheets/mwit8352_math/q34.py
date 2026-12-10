"""ข้อ 3.1.2 (รอบ 2) — pots of radius r in a column of height H, A apart: k pots need 2rk + A(k − 1) ≤ H, so ⌊(H + A)/(2r + A)⌋ rows.
Recorded at H = 100, r = 5, A = 2 (8 rows).

The answer is the number of rows. ``check`` stacks pots until the next one does not fit.
"""

import math

PARAMS = {"H": 100.0, "r": 5.0, "A": 2.0}
ANSWER = 8
VARIANTS = [{"H": 60.0}, {"r": 2.5, "A": 0.5}, {"H": 11.0, "r": 1.0, "A": 1.0}]
NOTE = "The item asks for the formula ⌊(H + A)/(2r + A)⌋; recorded at one set of sizes."


def solve(H=100.0, r=5.0, A=2.0):
    return math.floor((H + A) / (2 * r + A) + 1e-12)


def check(H=100.0, r=5.0, A=2.0):
    k, top = 0, 0.0
    while top + (A if k else 0) + 2 * r <= H + 1e-12:
        top += (A if k else 0) + 2 * r
        k += 1
    return k
