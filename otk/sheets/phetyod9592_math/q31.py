"""ข้อ 31 — At a complex cube root ω of 1 the polynomial is ω²ⁿ + 1 + ωⁿ, zero unless 3 | n; so n = 21.

``check`` divides the polynomials."""
PARAMS = {'options': (17, 20, 21, 64)}
ANSWER = 21
VARIANTS = [{'options': (17, 20, 22, 63)}]


def solve(options=PARAMS['options']):
    return next(n for n in options if n % 3 == 0)


def check(options=PARAMS['options']):
    def remainder(base, e):
        a, b = 1, 0
        for _ in range(e):
            # (a + bx)(p + qx) with x² = −x − 1
            p, q = base
            a, b = a * p - b * q, a * q + b * p - b * q
        return a, b
    hits = []
    for n in options:
        u, v = remainder((0, 1), 2 * n), remainder((1, 1), 2 * n)
        if (u[0] + v[0] + 1, u[1] + v[1]) != (0, 0):
            hits.append(n)
    assert len(hits) == 1
    return hits[0]
