"""ข้อ 12 — f = g⁻¹ = 3x + 9, and h(x) = f(2x − 1) = 6x + 6.

``check`` puts numbers into the options."""
PARAMS = {'c': -1}                              # g(h(x)) = 2x + c
ANSWER = '2'
VARIANTS = [{'c': -5 / 3}]


def solve(c=-1):
    return {6: '2', 4: '1, 3'}[round(3 * c + 9, 9)]


def check(c=-1):
    def g(x):
        return x / 3 - 3

    def inverse(y):
        lo, hi = -500.0, 500.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) < y else (lo, m)
        return lo
    F = (inverse, inverse, lambda x: 3 * x + 9, lambda x: 3 * x - 9)
    X = (-3, 0, 1, 4)
    return ', '.join(str(i) for i, (f, k) in enumerate(zip(F, (4, 6, 4, 6)), 1)
                     if all(abs(f(g(x)) - x) < 1e-9 and abs(g(6 * x + k) - 2 * x - c) < 1e-9 for x in X))
