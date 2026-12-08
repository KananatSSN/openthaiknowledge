"""ข้อ 18 — f(x) = ax + b/x: f′ = a − b/x² = 0 at x² = b/a, two points when ab > 0 (a = 1, b = 2).

``check`` counts sign changes of f′ on a grid.
"""

PARAMS = {"a": 1.0, "b": 2.0}
ANSWER = 2
VARIANTS = [{"a": -1.0}, {"b": -3.0}, {"a": -2.0, "b": -1.0}]


def solve(a=1.0, b=2.0):
    return 2 if a * b > 0 else 0


def check(a=1.0, b=2.0):
    xs = [k / 1000 for k in range(-20000, 20001) if k != 0]
    d = [a - b / (x * x) for x in xs]
    return sum(1 for (x1, d1), (x2, d2) in zip(zip(xs, d), zip(xs[1:], d[1:])) if x1 * x2 > 0 and d1 * d2 < 0)
