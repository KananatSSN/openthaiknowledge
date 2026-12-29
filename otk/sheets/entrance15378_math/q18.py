"""ข้อ 18 — f(√2) = −1 is rational, so f(f(√2)) = 1; √2 + 1 is irrational: −1; f(−2) = 1 and |−1| = 1 both lead to g(1) = 2.

``check`` carries numbers as p + q√2 and calls them rational when q = 0."""
PARAMS = {'x': -2}
ANSWER = '-1, 1, 2'
VARIANTS = [{'x': 4}, {'x': -5}]


def solve(x=-2):
    return ', '.join(map(str, sorted({1, -1, 2, abs(abs(x + 1) + 1)})))


def check(x=-2):
    def f(n):
        return (1, 0) if n[1] == 0 else (-1, 0)

    def g(n):
        p, q = n[0] + 1, n[1]
        return (p, q) if p + q * 2 ** 0.5 >= 0 else (-p, -q)
    root, k = (0, 1), (x, 0)
    values = {f(f(root)), f(g(root)), g(f(k)), g(g(k))}
    assert all(q == 0 for _, q in values)
    return ', '.join(map(str, sorted(p for p, _ in values)))
