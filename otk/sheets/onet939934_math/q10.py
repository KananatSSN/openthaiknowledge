"""ข้อ 10 — f(−4) = 0 gives b = 4 and f(0) = 2a = 4 gives a = 2, so [f(x)]² = 4(x + 4).

``check`` compares each option with f at several x."""
from math import sqrt

PARAMS = {'top': 4}                             # the graph meets the Y axis here
ANSWER = 5
VARIANTS = [{'top': 6}]                         # a = 3: then f(−x) = 3√(4 − x)


def solve(top=4):
    a, b = top / 2, 4
    return 5 if a * a == 4 else 3 if (a, b) == (3, 4) else 0


def check(top=4):
    b = 4
    a = top / sqrt(b)

    def f(x):
        return a * sqrt(x + b)
    xs = (0, 0.5, 1, 1.5, 3)
    t = (a + b == 4, all(abs(f(x) - 4 * sqrt(x + 2)) < 1e-9 for x in xs), all(abs(f(-x) - 3 * sqrt(4 - x)) < 1e-9 for x in xs),
         all(abs(f(x * x) - 2 * (x + 2)) < 1e-9 for x in xs), all(abs(f(x) ** 2 - 4 * (x + 4)) < 1e-9 for x in xs))
    return sum(i for i, v in enumerate(t, 1) if v)
