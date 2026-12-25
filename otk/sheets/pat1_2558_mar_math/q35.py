"""ข้อ 35 — (x + y)³ = x³ + y³ + 3x²y + 3xy², so f(x) = x³ + 2x: f′(1) + f″(5) = 5 + 30 = 35.

3 is ``k``, the limit 2 is ``L`` and ``at`` are the two points. ``check`` steps f along from the printed equation with
f(h) ≈ Lh and takes differences."""
from fractions import Fraction

PARAMS = {'k': 3, 'L': 2, 'at': (1, 5)}
ANSWER = 35
TOL = 1e-3
VARIANTS = [{'L': 7}, {'k': 6}, {'k': 3, 'L': -1, 'at': (2, 3)}]


def solve(k, L, at):
    return k * at[0] ** 2 + L + 2 * k * at[1]            # f(x) = kx³/3 + Lx


def check(k, L, at):
    n = 200
    h = Fraction(1, n)
    f = [Fraction(0)]
    for j in range(n * max(at) + 1):
        x = j * h
        f.append(f[-1] + L * h + k * x * x * h + k * x * h * h)
    p, q = at[0] * n, at[1] * n
    return float((f[p + 1] - f[p - 1]) / (2 * h) + (f[q + 1] + f[q - 1] - 2 * f[q]) / (h * h))
