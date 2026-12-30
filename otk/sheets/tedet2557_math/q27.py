"""ข้อ 27 — Moving the piece adds two side faces: 2 · AB · 2xy⁴. The answer is the option number.

``check`` compares numbers; o lists the options as (factor, powers of x and y, factor of y)."""
PARAMS = {'o': ((4, 1, 1, 2), (6, 1, 1, 2), (6, 1, 2, 2), (6, 1, 2, 4), (4, 1, 2, 6))}
ANSWER = 3
VARIANTS = [{'o': ((6, 1, 2, 2), (6, 1, 1, 2), (4, 1, 1, 2), (6, 1, 2, 4), (4, 1, 2, 6))}]


def solve(o=((4, 1, 1, 2), (6, 1, 1, 2), (6, 1, 2, 2), (6, 1, 2, 4), (4, 1, 2, 6))):
    return o.index((24 // 4, 2 - 1, 6 - 4, 8 // 4)) + 1


def check(o=((4, 1, 1, 2), (6, 1, 1, 2), (6, 1, 2, 2), (6, 1, 2, 4), (4, 1, 2, 6))):
    def surface(w, d, h, a, moved):
        # w × d base without a corner a × a, and the piece at a side
        around = 2 * (w + d) + (2 * a if moved else 0)
        return 2 * w * d + around * h
    ok = []
    for k, (f, m, n, g) in enumerate(o, 1):
        fits = True
        for x, y in ((1, 1), (2, 1), (1, 3), (3, 2)):
            a, h = f * x ** m * y ** n + g * y, 2 * x * y ** 4
            fits = fits and surface(5 * a, 3 * a, h, a, True) - surface(5 * a, 3 * a, h, a, False) == 24 * x * x * y ** 6 + 8 * x * y ** 5
        if fits:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

