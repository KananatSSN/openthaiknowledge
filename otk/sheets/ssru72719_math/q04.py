"""ข้อ 1.4 — ∫f′(2x + π)dx = A cos(2x + π) (A = 1): differentiating, f′(2x + π) = −2A sin(2x + π), so f′(u) = −2A sin u and
f(u) = 2A cos u + C. f(π) = −2A + C is fixed only up to the constant; the determinate part is f(π) − f(0) = −4A = −4.

The answer is f(π) − f(0). ``check`` recovers f′(u) by differencing A cos(2x + π) at x = (u − π)/2 and integrates it over [0, π]
by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"A": 1.0}
ANSWER = -4.0
VARIANTS = [{"A": 2.0}, {"A": -1.0}, {"A": 0.5}]
TOL = 1e-7
NOTE = ("f(π) is determined only up to the constant of integration (f(u) = 2cos u + C), and the transcriber left it blank; "
        "recorded as f(π) − f(0) = −4.")


def solve(A=1.0):
    return -4 * A


def check(A=1.0):
    def fprime(u):
        # the x-derivative of the right side is the integrand f′(2x + π)
        return deriv(lambda x: A * math.cos(2 * x + math.pi), (u - math.pi) / 2)

    return gauss(fprime, 0.0, math.pi)
