"""ข้อ 14 — g(y) = 3y − 1, so 2f² − f − 3 = 0 and the negative root is f = −1 for every x; g(f(x)) = −4, and f(100) + g(100) = 298.

``check`` finds the possible values of f by trying quarters."""
PARAMS = {'said': 300}
ANSWER = 'ก'
VARIANTS = [{'said': 298}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(said=300):
    f = (1 - 5) / 4
    return _label(True, f + 3 * 100 - 1 == said)


def check(said=300):
    values = [v / 4 for v in range(-400, 0) if 2 * (v / 4) ** 2 + 2 * v / 4 - 4 == 3 * v / 4 - 1]

    def g(t):                           # undo g⁻¹(x) = (x + 1)/3
        return next(k for k in range(-1000, 1001) if (k + 1) / 3 == t)
    return _label(len(values) == 1, values[0] + g(100) == said)
