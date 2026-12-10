"""ข้อ 36 — l₁: y = c − (c/p)x; reflected in the y-axis: y = c + (c/p)x; down k: y = c − k + (c/p)x; reflected in the x-axis:
y = k − c − (c/p)x; right p: y = −(c/p)x + k (option 2).

The answer is (slope, intercept) for sample p, c, k. ``solve`` composes the formulas; ``check`` moves two points through the steps."""

PARAMS = {'p': 2.0, 'c': 3.0, 'k': 5.0}
ANSWER = (-1.5, 5.0)
VARIANTS = [{'p': 4.0}, {'c': 1.0}, {'k': 0.5}]
TOL = 1e-12


def solve(p=2.0, c=3.0, k=5.0):
    return (-c / p, k)


def check(p=2.0, c=3.0, k=5.0):
    pts = [(p, 0.0), (0.0, c)]
    pts = [(-x, y) for x, y in pts]
    pts = [(x, y - k) for x, y in pts]
    pts = [(x, -y) for x, y in pts]
    pts = [(x + p, y) for x, y in pts]
    (x1, y1), (x2, y2) = pts
    m = (y2 - y1) / (x2 - x1)
    return (m, y1 - m * x1)
