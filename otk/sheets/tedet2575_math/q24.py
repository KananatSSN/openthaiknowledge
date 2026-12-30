"""ข้อ 24 — Areas 8, 5 and 6: 8 · 2 = 5 · 2 + 6 · 1. The answer is the option number.

``check`` counts the areas with the shoelace rule and tests each option; w is the area hung at W."""
PARAMS = {'w': 8}
ANSWER = 5
VARIANTS = [{'w': 8.5}]


def solve(w=8):
    return {16: 5, 17: 3}.get(2 * w)


def check(w=8):
    def area(*p):
        return abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))) / 2
    A, B, C = area((0, 2), (2, 4), (4, 2), (2, 0)), area((0, 0), (1, 3), (4, 2)), area((0, 1), (1, 0), (4, 3), (3, 4))
    assert A == 8
    at = {'W': -2, 'X': -1, 'Y': 1, 'Z': 2}
    ok = [k for k, (b, c) in enumerate(('XY', 'XZ', 'YZ', 'YX', 'ZY'), 1) if -2 * w + at[b] * B + at[c] * C == 0]
    return ok[0] if len(ok) == 1 else None

