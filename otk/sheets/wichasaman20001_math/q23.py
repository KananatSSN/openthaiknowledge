"""ข้อ 23 — the graph of f crosses the x-axis at 0, 1 and 3: on [0, 1] it lies below the axis with area 6, on [1, 3] above with
area 16 (both labelled). |f| − f is 0 where f ≥ 0 and −2f where f < 0, so the integral is 2 · 6 = 12.

The answer is ∫(|f| − f) over pieces with the given signed areas. ``check`` builds f from triangles with
those areas and integrates numerically."""

PARAMS = {'pieces': ((0, 1, -6), (1, 3, 16))}
ANSWER = 12
TOL = 1e-6
VARIANTS = [{'pieces': ((0, 2, -5), (2, 3, 4))}, {'pieces': ((0, 1, 3), (1, 4, -7), (4, 5, 2))},
            {'pieces': ((-2, 0, -1), (0, 2, -1))}]


def solve(pieces=PARAMS['pieces']):
    return sum(-2 * area for _, _, area in pieces if area < 0)


def check(pieces=PARAMS['pieces']):
    def f(x):
        for a, b, area in pieces:
            if a <= x <= b:
                h = 2 * area / (b - a)                # a triangle with peak at the midpoint
                m = (a + b) / 2
                return h * (1 - abs(x - m) / (m - a))
        return 0.0
    lo, hi = pieces[0][0], pieces[-1][1]
    n, step = 60000, (hi - lo) / 60000
    g = lambda x: abs(f(x)) - f(x)
    return sum((g(lo + i * step) + g(lo + (i + 1) * step)) / 2 * step for i in range(n))
