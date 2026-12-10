"""ข้อ 12 — with t = √(4x/(1 + x)) the second root is 12/t, so 3t + 12/t = 13: t = 3 or 4/3, x = −9/5 or 4/5 and √|ab| = 6/5.

The answer is √|ab|. ``check`` scans the original equation for roots."""

PARAMS = {'c': 3, 'rhs': 13}
ANSWER = 1.2
VARIANTS = [{'rhs': 15}, {'c': 2, 'rhs': 11}, {'c': 1, 'rhs': 7}]
TOL = 1e-6
NOTE = 'The 3 before the first root is a coefficient, as the transcript reads it.'


def solve(c=3, rhs=13):
    import math
    # c t + 12/t = rhs  ->  c t^2 - rhs t + 12 = 0
    d = rhs * rhs - 48 * c
    xs = []
    for sg in (1, -1):
        t = (rhs + sg * math.sqrt(d)) / (2 * c)
        q = t * t / 4                      # 4x/(1 + x) = t^2  ->  x = q/(1 - q)
        xs.append(q / (1 - q))
    return math.sqrt(abs(xs[0] * xs[1]))


def check(c=3, rhs=13):
    import math
    def f(x):
        if x == 0 or x == -1 or 4 * x / (1 + x) < 0 or 36 + 36 / x < 0:
            return None
        return c * math.sqrt(4 * x / (1 + x)) + math.sqrt(36 + 36 / x) - rhs
    roots = []
    grid = [-50 + i * 0.0005 for i in range(200001)]
    for a, b in zip(grid, grid[1:]):
        fa, fb = f(a), f(b)
        if fa is None or fb is None:
            continue
        if fa == 0 or fa * fb < 0:
            for _ in range(80):
                m = (a + b) / 2
                fm = f(m)
                if fm is None:
                    break
                if fa * fm <= 0:
                    b = m
                else:
                    a, fa = m, fm
            roots.append(a)
    assert len(roots) == 2
    return math.sqrt(abs(roots[0] * roots[1]))
