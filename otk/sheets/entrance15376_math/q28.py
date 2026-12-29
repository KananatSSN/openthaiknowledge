"""ข้อ 28 — f(−2) = 16 and f′(−2) = 0 give f(x) = x³ − 12x, rising outside [−2, 2] and falling inside.

``check`` finds a and b and compares values along each interval."""
PARAMS = {'up': (3, 5), 'down': (-3, -1)}
ANSWER = 'ก'
VARIANTS = [{'down': (-2, -1)}, {'up': (1, 5)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(up=(3, 5), down=(-3, -1)):
    return _label(up[0] >= 2 or up[1] <= -2, -2 <= down[0] and down[1] <= 2)


def check(up=(3, 5), down=(-3, -1)):
    a, b = next((a, b) for a in range(-9, 10) for b in range(-9, 10) if -8 * a - 24 * b == 16 and 12 * a + 12 * b == 0)

    def values(ends, n=400):
        xs = [ends[0] + (ends[1] - ends[0]) * i / n for i in range(n + 1)]
        return [a * x ** 3 + 12 * b * x for x in xs]
    u, d = values(up), values(down)
    return _label(all(p < q for p, q in zip(u, u[1:])), all(p > q for p, q in zip(d, d[1:])))
