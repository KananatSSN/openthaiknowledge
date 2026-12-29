"""ข้อ 15 — the chain rule makes (f ∘ g)′(x) = 1, so f(g(2)) = 5 + 2 = 7.

``slope`` is the constant value of f′(g(x)) g′(x). ``check`` takes g(x) = eˣ and the f that fits it, and steps along f."""
from math import exp

PARAMS = {'start': 5, 'at': 2, 'slope': 1}
ANSWER = 7
VARIANTS = [{'at': -3}, {'slope': 4}]


def solve(start=5, at=2, slope=1):
    return start + slope * at


def check(start=5, at=2, slope=1):
    # f′(g(x)) = slope/g′(x) with g = g′ = exp, so f′(u) = slope/u from u = 1 to u = exp(at)
    n, end = 4000, exp(at)
    h = (end - 1) / n
    return start + h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * slope / (1 + i * h) for i in range(n + 1))
