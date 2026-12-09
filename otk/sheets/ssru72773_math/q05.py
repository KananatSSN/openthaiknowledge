"""ข้อ 5 — f(x) = ∫ₓ²¹ e^(1/t) dt: by parts ∫₁ᴮ f/x⁵ = −f(B)/(4B⁴) − (e − e^(1/B²))/4 (f′ = −2xe^(1/x²), s = 1/x²), and −f(B) = ∫₁^(B²) e^(1/t),
so 4B⁴∫₁ᴮ f/x⁵ − ∫₁^(B²) e^(1/x) dx = B⁴(e^(1/B²) − e); for B = 2 this is the printed 64∫₁² f/x⁵ − ∫₁⁴ e^(1/x) = 16(e^(1/4) − e).

A "show that" item; the answer records the value. ``solve`` uses the closed form; ``check`` evaluates both integrals by nested Simpson's
rule.
"""

import math

from otk.sheets.ssru72762_math.q09 import _simpson

PARAMS = {"B": 2.0}
ANSWER = 16 * (math.exp(0.25) - math.e)
VARIANTS = [{"B": 1.5}, {"B": 3.0}, {"B": 1.2}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the value (the multiplier 64 = 4B⁴ and the limit 4 = B² for B = 2)."


def solve(B=2.0):
    return B ** 4 * (math.exp(1 / B ** 2) - math.e)


def check(B=2.0):
    def f(x):
        return _simpson(lambda t: math.exp(1 / t), x * x, 1.0, 200)

    return 4 * B ** 4 * _simpson(lambda x: f(x) / x ** 5, 1.0, B, 200) - _simpson(lambda x: math.exp(1 / x), 1.0, B * B, 400)
