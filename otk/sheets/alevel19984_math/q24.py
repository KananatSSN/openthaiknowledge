"""ข้อ 24 — From the left 1 + 4 and from the right 3 + 2 are both 5, but (f + g)(1) = 3 and the products are 4 and 6: only ก.

``f`` and ``g`` hold the left and right limits at 1; f(1) is the left one and g(1) the right one, as drawn.
``check`` evaluates the graphs next to 1."""

PARAMS = {'f': (1, 3), 'g': (4, 2)}
ANSWER = 'ก'
VARIANTS = [{'f': (2, 3), 'g': (3, 2)}, {'f': (1, 1), 'g': (2, 2)}, {'g': (4, 3)}]


def solve(f=(1, 3), g=(4, 2)):
    left, right = f[0] + g[0], f[1] + g[1]
    return ', '.join(k for k, t in (('ก', left == right), ('ข', left == right == f[0] + g[1]),
                                    ('ค', f[0] * g[0] == f[1] * g[1])) if t) or 'ไม่มี'


def check(f=(1, 3), g=(4, 2)):
    def line(x, *pts):
        for (a, u), (b, v) in zip(pts, pts[1:]):
            if a <= x <= b:
                return u + (v - u) * (x - a) / (b - a)

    def F(x):
        return line(x, (-2, -0.5), (1, f[0])) if x <= 1 else line(x, (1, f[1]), (3, 3.5), (5, 2.5))

    def G(x):
        return line(x, (-2, 2.5), (0, 3.2), (1, g[0])) if x < 1 else line(x, (1, g[1]), (3, 1.2), (5, 1.8))
    e = 1e-7
    s = [F(x) + G(x) for x in (1 - e, 1, 1 + e)]
    p = [F(x) * G(x) for x in (1 - e, 1 + e)]
    first = abs(s[0] - s[2]) < 1e-5
    return ', '.join(k for k, t in (('ก', first), ('ข', first and abs(s[1] - s[0]) < 1e-5),
                                    ('ค', abs(p[0] - p[1]) < 1e-5)) if t) or 'ไม่มี'
