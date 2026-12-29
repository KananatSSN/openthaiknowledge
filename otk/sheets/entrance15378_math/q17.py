"""ข้อ 17 — 2g(x − 1) − 1 = 2(x − 1)² + 3 gives g(t) = t² + 2, so f + g = (x + 1)².

``check`` works g out at each option's x."""
PARAMS = {'pts': ((-2, 1), (-2, 9), (2, 1), (2, 8))}
ANSWER = '1'
VARIANTS = [{'pts': ((-2, 9), (0, 2), (2, 9), (2, 8))}]


def solve(pts=((-2, 1), (-2, 9), (2, 1), (2, 8))):
    return ', '.join(str(i) for i, (x, y) in enumerate(pts, 1) if (x + 1) ** 2 == y)


def check(pts=((-2, 1), (-2, 9), (2, 1), (2, 8))):
    def g(t):
        x = t + 1
        return (2 * x * x - 4 * x + 5 + 1) / 2
    return ', '.join(str(i) for i, (x, y) in enumerate(pts, 1) if 2 * x - 1 + g(x) == y)
