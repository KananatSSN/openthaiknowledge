"""ข้อ 28 — the radius is (6, 0) − (2, −3) = (4, 3), and (3, −4) is square to it.

``check`` steps along each vector: a tangent leaves the circle slowly on both sides."""
PARAMS = {'at': (6, 0)}
ANSWER = '2'
VARIANTS = [{'at': (6, -6)}]
_O = ((3, 4), (3, -4), (5, -3), (5, 3))


def solve(at=(6, 0)):
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1) if x * (at[0] - 2) + y * (at[1] + 3) == 0)


def check(at=(6, 0)):
    def c(x, y):
        return x * x + y * y - 4 * x + 6 * y - 12
    assert c(*at) == 0
    h = 1e-4
    return ', '.join(str(i) for i, (x, y) in enumerate(_O, 1)
                     if all(abs(c(at[0] + s * h * x, at[1] + s * h * y)) < 1e-6 for s in (1, -1)))
