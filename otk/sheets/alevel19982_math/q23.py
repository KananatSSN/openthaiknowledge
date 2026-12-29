"""ข้อ 23 — f(x) = 4x − x² has f′(x) = 4 − 2x, the line h; ∫h over [0, 2] is 4 and ∫g over [2, 4] is −1.

The lines cross the Y axis at 4 (h) and 1 (g) in the drawing. The answer names f′ and the factor.
``check`` works numerically."""

PARAMS = {'peak': 4, 'g0': 1}
ANSWER = "f′ = h, −4"
VARIANTS = [{'peak': 6}, {'g0': 2}, {'peak': 3, 'g0': 0.5}]


def solve(peak=4, g0=1):
    # f = peak·x(4 − x)/4, so f′(0) = peak: the line through (0, peak) and (2, 0)
    return f"f′ = h, −{peak / g0:g}"


def check(peak=4, g0=1):
    def f(x):
        return peak * x * (4 - x) / 4

    def h(x):
        return peak * (1 - x / 2)

    def g(x):
        return g0 * (1 - x / 2)

    def area(line, a, b):
        return sum(line(a + (b - a) * (i + 0.5) / 100) for i in range(100)) * (b - a) / 100
    slope = {x: (f(x + 1e-4) - f(x - 1e-4)) / 2e-4 for x in (0.5, 1, 3)}
    name = next(n for n, line in (('h', h), ('g', g)) if all(abs(line(x) - s) < 1e-6 for x, s in slope.items()))
    return f"f′ = {name}, −{round(-area(h, 0, 2) / area(g, 2, 4), 6):g}"
