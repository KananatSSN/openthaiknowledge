"""ข้อ 4 — ∫₋ᵦᵇ sin(xᵐ) dx = 0 for odd m (m = 3, b = π): u = −x turns ∫₋ᵦ⁰ into −∫₀ᵇ.

A "show that" item; the answer records the integral. ``solve`` uses the substitution; ``check`` integrates the two halves separately by
Simpson's rule with different step counts and adds them.
"""

import math

from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"m": 3, "b": math.pi}
ANSWER = 0.0
VARIANTS = [{"m": 5, "b": 1.5}, {"b": 2.0}, {"m": 1}]
TOL = 1e-8
NOTE = "A 'show that' item; recorded as the value of the integral."


def solve(m=3, b=math.pi):
    return 0.0


def check(m=3, b=math.pi):
    return _simpson(lambda x: math.sin(x ** m), -b, 0.0, 20000) + _simpson(lambda x: math.sin(x ** m), 0.0, b, 30000)
