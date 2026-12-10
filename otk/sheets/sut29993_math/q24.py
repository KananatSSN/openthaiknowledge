"""ข้อ 24 — f(x) = x⁴ − kx + √5 (k = 32): f′ = 4x³ − k has one real root, x = ∛(k/4) = 2.

Options: 1 one critical value; 2 two; 3 a relative minimum at x = 0; 4 a relative maximum at x = 0; 5 none.
The answer is the tuple of true options: (1,). ``check`` finds sign changes of f′ on a grid.
"""

PARAMS = {"k": 32.0}
ANSWER = (1,)
VARIANTS = [{"k": 4.0}, {"k": -32.0}, {"k": 0.0}]


def solve(k=32.0):
    out = [1]  # 4x³ = k has exactly one real root
    if k == 0:
        out.append(3)  # x⁴ has its minimum at 0
    return tuple(out)


def check(k=32.0):
    xs = [j / 1000 - 10 for j in range(20001)]
    d = [4 * x ** 3 - k for x in xs]
    crossings = [x2 for x1, x2, d1, d2 in zip(xs, xs[1:], d, d[1:]) if d1 * d2 < 0 or d2 == 0]
    count = len({round(x, 2) for x in crossings})
    out = []
    if count == 1:
        out.append(1)
    if count == 2:
        out.append(2)
    left, right = 4 * (-1e-3) ** 3 - k, 4 * (1e-3) ** 3 - k
    if left < 0 < right:
        out.append(3)
    if left > 0 > right:
        out.append(4)
    return tuple(out)
