"""ข้อ 17 — with L = lim aₙ: L² + L − 1 = 0, so (2L + 1)² = 4(L² + L) + 1 = 5.

0 is ``c``. ``check`` takes aₙ = L and bₙ = 3n + 1 at a very large n and finds L."""
PARAMS = {'c': 0}
ANSWER = 5
TOL = 1e-6
VARIANTS = [{'c': 1}, {'c': 2}, {'c': 5}]


def solve(c):
    return 5 + 4 * c


def check(c):
    n = 10 ** 10
    b, after = 3 * n + 1, 3 * n + 4
    lo, hi = 0.0, 100.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if (a + 1 / b) ** 2 + (a * b - after) / b < c else (lo, a)
    return (2 * lo + 1) ** 2
