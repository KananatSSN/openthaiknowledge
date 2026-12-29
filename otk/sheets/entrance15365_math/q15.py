"""ข้อ 15 — the domain of f needs √(5 + 2x) ≤ 5: [−2.5, 10], and 4 · 7.5 = 30.

As printed, f ∘ g needs √(5 + 2√(5 + 2x)) ≤ 5, that is [−2.5, 47.5] and 180, which is not an option; the paper must mean
the domain of f (√(5 − x) after g), and that is what is solved here.
``check`` tests fine steps of x."""
from math import sqrt

PARAMS = {'c': 5}
ANSWER = 30
VARIANTS = [{'c': 3}, {'c': 7}]


def solve(c=5):
    return 4 * (-c / 2 + (c * c - c) / 2)


def check(c=5):
    xs = [k / 8 for k in range(-80, 800) if c + 2 * k / 8 >= 0 and c - sqrt(c + 2 * k / 8) >= 0]
    return 4 * (xs[0] + xs[-1])
