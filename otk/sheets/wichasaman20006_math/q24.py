"""ข้อ 24 — f = 2x² + x + C with f(1) = 0: f = 2x² + x − 3 = (2x + 3)(x − 1). F′ = f turns from + to − at x = −3/2,
F's relative maximum.

f′ = ax + b and f(x0) = y0. ``check`` integrates f numerically to F on a grid and picks out its local maxima."""
import math

PARAMS = {'a': 4, 'b': 1, 'x0': 1, 'y0': 0}
ANSWER = -1.5
TOL = 1e-4
VARIANTS = [{'a': 2, 'b': -1, 'x0': 2}, {'a': 6, 'b': 0}, {'a': 4, 'b': 2, 'x0': 0, 'y0': -6}]


def solve(a=4, b=1, x0=1, y0=0):
    A, B = a / 2, b
    C = y0 - A * x0 * x0 - B * x0
    disc = B * B - 4 * A * C
    if A <= 0 or disc <= 0:
        return None
    return (-B - math.sqrt(disc)) / (2 * A)     # f goes + → − at the smaller root


def check(a=4, b=1, x0=1, y0=0):
    f = lambda x: y0 + a * (x * x - x0 * x0) / 2 + b * (x - x0)      # ∫ f′ from x0
    h = 1e-4
    xs = [-20 + k * h for k in range(int(40 / h) + 1)]
    F = [0.0]
    for u, v in zip(xs, xs[1:]):
        F.append(F[-1] + (f(u) + f(v)) * h / 2)
    peaks = [xs[i] for i in range(1, len(xs) - 1) if F[i] > F[i - 1] and F[i] >= F[i + 1]]
    return peaks[0] if len(peaks) == 1 else None
