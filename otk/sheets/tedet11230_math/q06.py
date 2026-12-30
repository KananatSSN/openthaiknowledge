"""ข้อ 6 — 3 + 5 > 6. The answer is the option number.

``check`` builds the triangles; o lists the options."""
PARAMS = {'o': ((5, 2, 8), (6, 8, 2), (7, 3, 3), (4, 6, 11), (5, 3, 6))}
ANSWER = 5
VARIANTS = [{'o': ((5, 2, 8), (6, 8, 2), (5, 3, 6), (4, 6, 11), (7, 3, 3))}]


def solve(o=((5, 2, 8), (6, 8, 2), (7, 3, 3), (4, 6, 11), (5, 3, 6))):
    return next(k for k, s in enumerate(o, 1) if 2 * max(s) < sum(s))


def check(o=((5, 2, 8), (6, 8, 2), (7, 3, 3), (4, 6, 11), (5, 3, 6))):
    ok = []
    for k, (a, b, c) in enumerate(o, 1):
        x = (a * a + b * b - c * c) / (2 * a)       # the third corner over the side a
        if b * b - x * x > 1e-9:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

