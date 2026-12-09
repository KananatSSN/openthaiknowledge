"""ข้อ 19 — f = 1/x: f⁽ⁿ⁾ = (−1)ⁿn!/x^{n+1}, so f⁽ⁿ⁺¹⁾(a)/f⁽ⁿ⁾(a) = −(n + 1)/a; with n = 2560, a = 2561 it is −1.

The answer is the ratio. ``check`` writes the ratio as (n + 1)·(c_{k+1}/c_k) with cₖ the Taylor coefficients of 1/x at a (a
geometric sequence, so any k will do) and takes c₀, c₁ by the Cauchy integral (buu73246 ``_conv.taylor``).
"""

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"n": 2560, "a": 2561.0}
ANSWER = -1.0
VARIANTS = [{"n": 3, "a": 2.0}, {"n": 10}, {"a": 100.0}]
TOL = 1e-9


def solve(n=2560, a=2561.0):
    return -(n + 1) / a


def check(n=2560, a=2561.0):
    c0, c1 = taylor(lambda z: 1 / z, a, 2, rho=a / 2)
    return (n + 1) * c1 / c0
