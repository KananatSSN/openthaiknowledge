"""ข้อ 12 — x² − 4(y − 3)² = −4: the centre is (0, 3).

``check`` tests the options for symmetry about the point."""
PARAMS = {'e': 24}                              # + ey
ANSWER = '1'
VARIANTS = [{'e': -24}]
_O = ((0, 3), (0, -3), (3, 0), (-3, 0))


def solve(e=24):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == (0, e / 8)) or '5'


def check(e=24):
    def f(x, y):
        return x * x - 4 * y * y + e * y - 32
    return ', '.join(str(i) for i, (h, k) in enumerate(_O, 1) if all(f(h + u, k + v) == f(h - u, k - v) for u in range(4) for v in range(4))) or '5'
