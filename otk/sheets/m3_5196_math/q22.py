"""ข้อ 22 — 4x² + x − 4 = 5x − 5 becomes 4x² − 4x + 1 = 0, so (a, b, c) = (4, −4, 1) (option 2).

The answer is (a, b, c) with a > 0 for lhs = rhs (coefficients lowest degree first). ``check`` recovers them from values."""

PARAMS = {'lhs': (-4, 1, 4), 'rhs': (-5, 5)}
ANSWER = (4, -4, 1)
VARIANTS = [{'rhs': (-1, 3)}, {'lhs': (2, -3, 1)}, {'lhs': (0, 0, -3), 'rhs': (6, 2)}]


def solve(lhs=(-4, 1, 4), rhs=(-5, 5)):
    d = [(lhs[i] if i < len(lhs) else 0) - (rhs[i] if i < len(rhs) else 0) for i in range(3)]
    c, b, a = d
    if a < 0:
        a, b, c = -a, -b, -c
    return (a, b, c)


def check(lhs=(-4, 1, 4), rhs=(-5, 5)):
    f = lambda x: sum(c * x ** i for i, c in enumerate(lhs)) - sum(c * x ** i for i, c in enumerate(rhs))
    c = f(0)
    a = (f(1) + f(-1) - 2 * c) // 2
    b = f(1) - a - c
    if a < 0:
        a, b, c = -a, -b, -c
    return (a, b, c)
