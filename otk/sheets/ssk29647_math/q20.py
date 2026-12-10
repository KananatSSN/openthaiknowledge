"""ข้อ 1.20 — dividend = divisor × quotient = −9x³y²(−3x + 2y + 4xy³) = 27x⁴y² − 18x³y³ − 36x⁴y⁵ (option 4).

The answer is the option. ``check`` evaluates at sample x, y."""

PARAMS = {'q': (-3, 2, 4), 'd': -9}
ANSWER = 4
VARIANTS = [{'d': 9}, {'q': (3, 2, 4)}, {'q': (-3, -2, -4)}]


def solve(q=(-3, 2, 4), d=-9):
    terms = (d * q[0], d * q[1], d * q[2])        # coefficients of x⁴y², x³y³, x⁴y⁵
    opts = [(-27, -18, -36), (-27, 18, -36), (27, 18, 36), (27, -18, -36)]
    hit = [i + 1 for i, o in enumerate(opts) if o == terms]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)


def check(q=(-3, 2, 4), d=-9):
    f = lambda x, y: d * x ** 3 * y * y * (q[0] * x + q[1] * y + q[2] * x * y ** 3)
    opts = [(-27, -18, -36), (-27, 18, -36), (27, 18, 36), (27, -18, -36)]
    g = lambda o: lambda x, y: o[0] * x ** 4 * y * y + o[1] * x ** 3 * y ** 3 + o[2] * x ** 4 * y ** 5
    pts = [(1.1, 0.7), (-0.8, 1.3)]
    hit = [i + 1 for i, o in enumerate(opts) if all(abs(g(o)(x, y) - f(x, y)) < 1e-9 for x, y in pts)]
    return hit[0] if len(hit) == 1 else (tuple(hit) if hit else 0)
