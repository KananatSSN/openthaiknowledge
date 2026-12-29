"""ข้อ 7 — f(x) = ½ sin 2x: amplitude 0.5, period π, but sin(4π/7) > sin(4π/5), so only ก and ค hold.

f(x) = A sin(kx), compared at 2π/p and 2π/q. ``solve`` orders the sines by distance from π/2;
``check`` evaluates f."""
import math
from fractions import Fraction

PARAMS = {'A': 0.5, 'k': 2, 'p': 7, 'q': 5}
ANSWER = 'ก, ค'
VARIANTS = [{'p': 5, 'q': 7}, {'k': 1}, {'A': 1.5, 'p': 9, 'q': 4}]


def solve(A=0.5, k=2, p=7, q=5):
    off = [abs(Fraction(2 * k, d) - Fraction(1, 2)) for d in (p, q)]   # in units of π, on [0, π]
    truth = {'ก': A == 0.5, 'ข': off[0] > off[1], 'ค': k % 2 == 0}
    return ', '.join(s for s, t in truth.items() if t)


def check(A=0.5, k=2, p=7, q=5):
    def f(x):
        return A * math.sin(k * x)

    top = max(f(i * math.pi / 5000) for i in range(10001))
    truth = {
        'ก': abs(top - 0.5) < 1e-6,
        'ข': f(2 * math.pi / p) < f(2 * math.pi / q),
        'ค': all(abs(f(x + n * math.pi) - f(x)) < 1e-9 for x in (0.3, 1.1, 2.4) for n in (-3, -1, 1, 2)),
    }
    return ', '.join(s for s, t in truth.items() if t)
