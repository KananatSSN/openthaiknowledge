"""ข้อ 21 — moving every term left, only 2x² + 8x + 4 = 0 has degree 2 (option 4); the others have degree 1 or 3.

Each option is (lhs, rhs) with coefficients lowest degree first. The answer is the option of degree exactly 2. ``check`` finds the
degree from finite differences of values."""

PARAMS = {'options': (((0, -9), (13,)), ((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)), ((4, 0, 2), (0, -8)))}
ANSWER = 4
VARIANTS = [{'options': (((4, 0, 2), (0, -8)), ((0, -9), (13,)), ((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)))}, {'options': (((0, -9), (13,)), ((4, 0, 2), (0, -8)), ((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)))}, {'options': (((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)), ((4, 0, 2), (0, -8)), ((0, -9), (13,)))}]


def solve(options=(((0, -9), (13,)), ((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)), ((4, 0, 2), (0, -8)))):
    out = []
    for k, (lhs, rhs) in enumerate(options, 1):
        d = [(lhs[i] if i < len(lhs) else 0) - (rhs[i] if i < len(rhs) else 0) for i in range(max(len(lhs), len(rhs)))]
        while d and d[-1] == 0:
            d.pop()
        if len(d) - 1 == 2:
            out.append(k)
    assert len(out) == 1
    return out[0]


def check(options=(((0, -9), (13,)), ((14, 0, 8), (0, 0, 0, 8)), ((-4, 1, 4), (-5, 0, 0, 5)), ((4, 0, 2), (0, -8)))):
    def deg(lhs, rhs):
        f = lambda x: sum(c * x ** i for i, c in enumerate(lhs)) - sum(c * x ** i for i, c in enumerate(rhs))
        vals = [f(x) for x in range(8)]
        for d in range(8):
            if all(v == 0 for v in vals):
                return d - 1
            vals = [b - a for a, b in zip(vals, vals[1:])]
        return None
    out = [k for k, (lhs, rhs) in enumerate(options, 1) if deg(lhs, rhs) == 2]
    return out[0] if len(out) == 1 else None
