"""ข้อ 30 — the system has the solution x = 76, y = 28, z = 52 (e.g. √64 + √16 = √25 + √49 = √25 + √49 = 12), so 2x + 3y + 4z = 444.

The answer is 2x + 3y + 4z. ``solve`` runs Newton's method; ``check`` eliminates y and z and bisects on x."""

PARAMS = {'k': (12, 3, 27), 'total': 12, 'w': (2, 3, 4)}
ANSWER = 444
VARIANTS = [{'w': (1, 1, 1)}, {'k': (12, 3, 28)}, {'k': (11, 3, 27)}]
TOL = 1e-5
NOTE = 'The check keeps the branch with √(x − k) below the total, which every real solution needs.'


def solve(k=(12, 3, 27), total=12, w=(2, 3, 4)):
    import math
    import numpy as np
    k1, k2, k3 = k
    v = np.array([k3 + 40.0, k1 + 10.0, k3 + 20.0])
    for _ in range(100):
        x, y, z = v
        f = np.array([math.sqrt(x - k1) + math.sqrt(y - k1) - total, math.sqrt(y - k2) + math.sqrt(z - k2) - total,
                      math.sqrt(z - k3) + math.sqrt(x - k3) - total])
        J = np.array([[.5 / math.sqrt(x - k1), .5 / math.sqrt(y - k1), 0], [0, .5 / math.sqrt(y - k2), .5 / math.sqrt(z - k2)],
                      [.5 / math.sqrt(x - k3), 0, .5 / math.sqrt(z - k3)]])
        step = np.linalg.solve(J, f)
        lam = 1.0
        while lam > 1e-6 and min(v[0] - lam * step[0] - max(k1, k3), v[1] - lam * step[1] - max(k1, k2), v[2] - lam * step[2] - max(k2, k3)) <= 0:
            lam /= 2
        v = v - lam * step
    x, y, z = v
    val = w[0] * x + w[1] * y + w[2] * z
    return int(round(val)) if abs(val - round(val)) < 1e-6 else float(val)


def check(k=(12, 3, 27), total=12, w=(2, 3, 4)):
    import math
    k1, k2, k3 = k
    def g(x):
        y = k1 + (total - math.sqrt(x - k1)) ** 2
        z = k3 + (total - math.sqrt(x - k3)) ** 2
        return math.sqrt(y - k2) + math.sqrt(z - k2) - total, y, z
    lo, hi = max(k1, k3) + 1e-9, k3 + total * total - 1e-9
    xs = [lo + (hi - lo) * i / 20000 for i in range(20001)]
    roots = [(a, b) for a, b in zip(xs, xs[1:]) if g(a)[0] * g(b)[0] <= 0]
    a, b = roots[0]
    for _ in range(200):
        m = (a + b) / 2
        if g(a)[0] * g(m)[0] <= 0:
            b = m
        else:
            a = m
    _, y, z = g(a)
    val = w[0] * a + w[1] * y + w[2] * z
    return int(round(val)) if abs(val - round(val)) < 1e-6 else float(val)
