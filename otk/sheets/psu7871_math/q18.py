"""ข้อ 18 — y = 5x − x² misses √x on x ≥ 5 (it is negative there) and meets 1/(x − 10) on x < 5 once, at the root of
x³ − 15x² + 50x + 1 in (−1, 0); each other parabola meets the graph two or three times (option 4).

The answer is the option meeting it once. ``solve`` finds polynomial roots on each piece; ``check`` scans sign changes."""

PARAMS = {'opts': ((1, -6, 0), (1, -5, 0), (-1, 6, 0), (-1, 5, 0)), 'cut': 5, 'pole': 10}
ANSWER = 4
VARIANTS = [{'cut': 6}, {'pole': 12}, {'opts': ((-1, 6, 0), (-1, 5, 0), (1, -6, 0), (1, -5, 0))}]


def solve(opts=((1, -6, 0), (1, -5, 0), (-1, 6, 0), (-1, 5, 0)), cut=5, pole=10):
    import numpy as np
    out = []
    for a, b, c in opts:
        n = 0
        q = np.poly1d([a, b, c])
        for r in (q * q - np.poly1d([1, 0])).roots:            # √x = q(x): x = q², q ≥ 0
            if abs(r.imag) < 1e-9 and r.real >= cut and q(r.real) >= 0:
                n += 1
        for r in (q * np.poly1d([1, -pole]) - 1).roots:         # 1/(x − pole) = q(x)
            if abs(r.imag) < 1e-9 and r.real < cut:
                n += 1
        out.append(n)
    good = [i + 1 for i, n in enumerate(out) if n == 1]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5


def check(opts=((1, -6, 0), (1, -5, 0), (-1, 6, 0), (-1, 5, 0)), cut=5, pole=10):
    import numpy as np
    out = []
    for a, b, c in opts:
        q = lambda x: a * x * x + b * x + c
        x1 = np.linspace(cut, 400, 2000001)
        h1 = q(x1) - np.sqrt(x1)
        x2 = np.linspace(-400, cut, 4000001)[:-1]
        h2 = q(x2) - 1 / (x2 - pole)
        n = int(np.sum(np.sign(h1[1:]) != np.sign(h1[:-1])) + np.sum(np.sign(h2[1:]) != np.sign(h2[:-1])))
        out.append(n)
    good = [i + 1 for i, n in enumerate(out) if n == 1]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5
