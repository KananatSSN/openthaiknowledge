"""ข้อ 29 — เส้นกำกับแนวตั้ง x = ±q = ±2 (zeros of x² − q², where x² + p ≠ 0). ``check`` scans for blow-ups."""

from ._curve import f

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = (-2.0, 2.0)
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = 1e-3


def solve(p=1.0, q=2.0):
    return (-q, q)


def check(p=1.0, q=2.0):
    n = 20000
    xs = [-3 * q + 6 * q * (k + 0.5) / n for k in range(n)]
    big = [x for x in xs if abs(f(p, q, x)) > 1e3]
    groups = []
    for x in big:
        if not groups or x - groups[-1][-1] > 0.01:
            groups.append([x])
        else:
            groups[-1].append(x)
    return tuple(round(sum(g) / len(g), 3) for g in groups)
