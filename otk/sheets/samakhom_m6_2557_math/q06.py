"""ข้อ 6 — with x = cos t, y = cos 3t and x = cos 9t: cos 9t = cos t has 9 values of x.

``k`` = 3 stands for y = cos(kt) written with x = cos t. ``check`` counts sign changes of f(f(x)) − x."""
PARAMS = {'k': 3}
ANSWER = 9
VARIANTS = [{'k': 2}, {'k': 4}, {'k': 5}]


def solve(k):
    # k²t = ±t + 2πm with 0 ≤ t ≤ π
    return (k * k - 1) // 2 + 1 + (k * k + 1) // 2 - (1 if k % 2 else 0)


def check(k):
    def f(x):
        a, b = 1, x
        for _ in range(k - 1):
            a, b = b, 2 * x * b - a
        return b
    xs = [-1.01 + 2.02 * (j + 0.37) / 20000 for j in range(20000)]
    g = [f(f(x)) - x for x in xs]
    return sum(p * q < 0 for p, q in zip(g, g[1:]))
