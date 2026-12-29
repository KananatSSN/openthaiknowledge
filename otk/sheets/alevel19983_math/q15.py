"""ข้อ 15 — x = π + kπ/e stays in [0, 2π] when |k| ≤ e, so k = −2, …, 2: five solutions.

``check`` counts the sign changes of sin(e(x − π))."""
import math

PARAMS = {'e': 2.71}
ANSWER = 5
VARIANTS = [{'e': 3.5}, {'e': 1.5}, {'e': 4.2}]


def solve(e=2.71):
    return 2 * math.floor(e) + 1


def check(e=2.71):
    n = 20011
    y = [math.sin(e * (2 * math.pi * i / n - math.pi)) for i in range(n + 1)]
    return sum(a * b < 0 for a, b in zip(y, y[1:]))
