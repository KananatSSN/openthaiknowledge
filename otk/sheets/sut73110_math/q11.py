"""ข้อ 11 — ชนิดของ (csc x) y y′ = k (k = 1) ตามรูปที่พิมพ์ −k dx + y csc x dy = 0: separable.

M = −k and N = y·csc x each factor into f(x)g(y); as written it is not exact (N_x ≠ 0 = M_y),
not linear (N depends on y) and not homogeneous. ``solve`` uses the shared closed classifier,
``check`` the numeric one; the answer is the set of types: ("separable",).
"""

from otk.sheets._shared.odes import classify, classify_numeric

PARAMS = {"k": 1.0, "power": 1}
ANSWER = ("separable",)
VARIANTS = [{"k": 2.0}, {"power": 0}, {"power": 2, "k": 3.0}]


def _eq(k, power):
    return [(-k, 0, 0, "poly")], [(1.0, 0, power, "csc_x")]


def solve(k=1.0, power=1):
    return classify(*_eq(k, power))


def check(k=1.0, power=1):
    return classify_numeric(*_eq(k, power))
