"""ข้อ 1 — 2 is a root (96 − 32 − 56 + 2 = 10), so A ∪ B = A and (1) is false; A and A − C are subsets of A, so (2) is true.

``b`` is the member of B. The answer is ((1), (2)). ``check`` finds the real roots and builds the sets."""
PARAMS = {'b': 2}
ANSWER = (False, True)
VARIANTS = [{'b': 1}, {'b': -1}, {'b': 0}]


def solve(b):
    return 3 * b ** 5 - 2 * b ** 4 - 7 * b ** 3 + b != 10, True


def check(b):
    g = lambda x: 3 * x ** 5 - 2 * x ** 4 - 7 * x ** 3 + x - 10
    xs = [-10.0037 + k / 50 for k in range(1001)]
    A = set()
    for p, q in zip(xs, xs[1:]):
        if g(p) * g(q) < 0:
            for _ in range(60):
                m = (p + q) / 2
                p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
            A.add(round(p, 9))
    first = not A | {float(b)} <= A
    return first, all(X <= A for X in (A, A - {round(2 / 3, 9)}))
