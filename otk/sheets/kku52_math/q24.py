"""ข้อ 24 — sin x + cos x = √2 sin(x + π/4) is largest at x = π/4, where sin 2x = 1.

The answer is sin 2x at the maximum of a sin x + b cos x (here a = b = 1). ``solve`` uses 2ab/(a² + b²); ``check`` scans x."""

PARAMS = {'a': 1, 'b': 1}
ANSWER = 1.0
VARIANTS = [{'a': 3, 'b': 4}, {'a': 5, 'b': 12}, {'a': 1, 'b': 3}]
TOL = 1e-4


def solve(a=1, b=1):
    return 2 * a * b / (a * a + b * b)


def check(a=1, b=1):
    import math
    xs = [i * 2 * math.pi / 400000 for i in range(400000)]
    x = max(xs, key=lambda t: a * math.sin(t) + b * math.cos(t))
    return math.sin(2 * x)
