"""ข้อ 22 — สี่เหลี่ยม: ด้านกว้างยืด w′ = 1, ด้านยาวหด l′ = −2 cm/s, ขณะ w = l = 60: A′ = w′l + w l′ = 60 − 120 = −60 cm²/s.

The answer is −60. ``check`` differences A(t) = (w + w′t)(l + l′t) at t = 0.
"""

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"dw": 1.0, "dl": -2.0, "s": 60.0}
ANSWER = -60.0
VARIANTS = [{"dw": 3.0}, {"dl": 1.0}, {"s": 10.0, "dw": -1.0}]
TOL = 1e-8


def solve(dw=1.0, dl=-2.0, s=60.0):
    return dw * s + s * dl


def check(dw=1.0, dl=-2.0, s=60.0):
    return deriv(lambda t: (s + dw * t) * (s + dl * t), 0.0)
