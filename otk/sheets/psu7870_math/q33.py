"""ข้อ 33 — median 55 with mode 55 forces x₃ = x₄ = 55; x₆ = x₁ + 55 and the sum 330 give 2x₁ + x₂ + x₅ = 165, largest x₁ with
x₂ = x₁ and x₅ = 55: x₁ = 110/3, x₆ = 275/3.

The answer is the largest x₆. ``v`` is the common value. ``check`` searches x₁, x₂ in thirds and tests every statistic."""

from fractions import Fraction

PARAMS = {'v': 55}
ANSWER = 275 / 3
VARIANTS = [{'v': 30}, {'v': 60}, {'v': 12}]
TOL = 1e-12


def solve(v=55):
    return float(Fraction(5 * v, 3))


def check(v=55):
    from collections import Counter
    best = None
    grid = [Fraction(k, 3) for k in range(-3 * v, 3 * v + 1)]
    for x1 in grid:
        x6 = x1 + v
        for x2 in grid:
            if x2 < x1 or x2 > v:
                continue
            x5 = 6 * v - (x1 + x2 + 2 * v + x6)
            xs = [x1, x2, Fraction(v), Fraction(v), x5, x6]
            if xs != sorted(xs):
                continue
            c = Counter(xs)
            top = max(c.values())
            if [k for k, n in c.items() if n == top] != [v]:
                continue
            if sum(xs) / 6 == v and (xs[2] + xs[3]) / 2 == v and xs[5] - xs[0] == v:
                best = x6 if best is None else max(best, x6)
    return float(best)
