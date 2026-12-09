"""ข้อ 34 — with A(−a, 0), B(a, 0), C(t, b) the orthocentre is (t, (a² − t²)/b): the locus is y = (a² − x²)/b (option 1).

The answer is the option. ``a``, ``b`` are sample values. ``solve`` uses the formula; ``check`` intersects two altitudes for several
C and tests each option."""

PARAMS = {'a': 3.0, 'b': 2.0}
ANSWER = 1
VARIANTS = [{'a': 1.5}, {'b': 5.0}, {'a': 4.0, 'b': 0.7}]


def solve(a=3.0, b=2.0):
    opts = [lambda x: (a * a - x * x) / b, lambda x: (4 * a * a - x * x) / b, lambda x: (a * a - x * x) / (a * b),
            lambda x: (4 * a * a - x * x) / (a * b), lambda x: (4 * a * a - 4 * x * x) / (b * b)]
    pts = [(t, (a * a - t * t) / b) for t in (-0.7 * a, 0.1 * a, 0.5 * a)]
    good = [i + 1 for i, f in enumerate(opts) if all(abs(f(x) - y) < 1e-9 for x, y in pts)]
    return good[0] if len(good) == 1 else tuple(good)


def check(a=3.0, b=2.0):
    import numpy as np
    opts = [lambda x: (a * a - x * x) / b, lambda x: (4 * a * a - x * x) / b, lambda x: (a * a - x * x) / (a * b),
            lambda x: (4 * a * a - x * x) / (a * b), lambda x: (4 * a * a - 4 * x * x) / (b * b)]
    A, B = np.array([-a, 0.0]), np.array([a, 0.0])
    pts = []
    for t in (-0.7 * a, 0.1 * a, 0.5 * a):
        C = np.array([t, b])
        # H·(C − B) = A·(C − B) and H·(C − A) = B·(C − A)
        H = np.linalg.solve(np.array([C - B, C - A]), np.array([A @ (C - B), B @ (C - A)]))
        pts.append(H)
    good = [i + 1 for i, f in enumerate(opts) if all(abs(f(x) - y) < 1e-9 for x, y in pts)]
    return good[0] if len(good) == 1 else tuple(good)
