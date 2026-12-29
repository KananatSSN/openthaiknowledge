"""ข้อ 29 — The first determinant is 4a²b²c² and the second is −4abc, so M = 4a²b²c² + 4a²b²c² = 8a²b²c².

``check`` evaluates at several a, b, c; m multiplies the second part."""
PARAMS = {'m': 1}
ANSWER = '8a²b²c²'
VARIANTS = [{'m': 2}]


def solve(m=1):
    return f'{4 + 4 * m}a²b²c²'


def check(m=1):
    def det(r):
        (a, b, c), (d, e, f), (g, h, i) = r
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    found = set()
    for a, b, c in ((2, 3, 5), (1, 4, 7), (-2, 5, 3)):
        M = det(((a * a, b * c, a * c + c * c), (a * a + a * b, b * b, a * c), (a * b, b * b + b * c, c * c)))
        M -= m * a * b * c * det(((2 * c, c, a + c), (0, -b, a), (0, b, a)))
        q, r = divmod(M, (a * b * c) ** 2)
        assert r == 0
        found.add(q)
    assert len(found) == 1
    return f'{found.pop()}a²b²c²'
