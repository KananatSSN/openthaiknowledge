"""ข้อ 1.18 — the x²y terms cancel (3 + 5 − 8) and so do the xy terms: 3xy² is left (option 1).

The answer is the option. ``check`` evaluates at sample x, y."""

PARAMS = {'c': (3, 3, 5, -6, -8, 6)}
ANSWER = 1
VARIANTS = [{'c': (3, 3, 5, -6, -8, 0)}, {'c': (4, 3, 5, -6, -8, 6)}, {'c': (3, 3, 5, 0, -8, 6)}]
NOTE = 'The terms are (3x²y + 3xy²) + (5x²y − 6xy) − (8x²y − 6xy); ``c`` holds their signed coefficients.'


def solve(c=(3, 3, 5, -6, -8, 6)):
    a1, b1, a2, b2, a3, b3 = c
    x2y = a1 + a2 + a3
    xy2 = b1
    xy = b2 + b3
    opts = [(0, 3, 0), (0, 3, 12), (3, 0, 12), (16, 3, 0)]
    hit = [i + 1 for i, o in enumerate(opts) if o == (x2y, xy2, xy)]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)


def check(c=(3, 3, 5, -6, -8, 6)):
    a1, b1, a2, b2, a3, b3 = c
    f = lambda x, y: (a1 * x * x * y + b1 * x * y * y) + (a2 * x * x * y + b2 * x * y) + (a3 * x * x * y + b3 * x * y)
    opts = [lambda x, y: 3 * x * y * y, lambda x, y: 3 * x * y * y + 12 * x * y, lambda x, y: 3 * x * x * y + 12 * x * y,
            lambda x, y: 16 * x * x * y + 3 * x * y * y]
    pts = [(1.3, 2.7), (-2.1, 0.4), (3.3, -1.9)]
    hit = [i + 1 for i, o in enumerate(opts) if all(abs(o(x, y) - f(x, y)) < 1e-9 for x, y in pts)]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)
