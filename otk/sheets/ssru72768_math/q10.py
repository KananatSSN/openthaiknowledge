"""ข้อ 10 — a − c nᵠ → −∞ ((a, c, q) = (1, 1, 1/2)): given M, n > ((a − M)/c)^(1/q) gives a − c nᵠ < M.

A proof by definition; the answer records the limit. ``solve`` decides by the signs of c and q; ``check`` evaluates at n = 10¹⁴, 10¹⁶, 10¹⁸
(``ssru72761_math._ana.classify``).
"""

from otk.sheets.ssru72761_math._ana import classify

PARAMS = {"a": 1.0, "c": 1.0, "q": 0.5}
ANSWER = "-inf"
VARIANTS = [{"c": -2.0}, {"q": 0.0}, {"a": 100.0, "q": 1.0}]
NOTE = "A proof by definition; recorded as the limit."


def solve(a=1.0, c=1.0, q=0.5):
    if q == 0:
        return a - c
    return "-inf" if c > 0 else "+inf"


def check(a=1.0, c=1.0, q=0.5):
    return classify([a - c * (10.0 ** k) ** q for k in (14, 16, 18)])
