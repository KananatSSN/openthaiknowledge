"""ข้อ 54 — At x = 0, u = 1 and du/dx = 2/2004, so dy/dx = f′(0) · 2 · 2/2004 = 4.

``check`` takes f(t) = f′(0) t and differentiates numerically."""
PARAMS = {'fp': 2004}
ANSWER = 4
VARIANTS = [{'fp': 1002}]
TOL = 1e-4


def solve(fp=2004):
    return fp * (1 + 1) * 2 / 2004


def check(fp=2004):
    def y(x):
        u = (2004 + x) / (2004 - x)
        return fp * (u - 1 / u)
    h = 1e-2
    return (y(h) - y(-h)) / (2 * h)
