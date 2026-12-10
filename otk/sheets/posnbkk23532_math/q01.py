"""ข้อ 1 — f(x) = f(f(x − 11)) for x ≥ 100 unwinds to f(111) = f(f(100)) = f(109) = … = 109.

The answer is f(x₀) with step 11 and cut 100. ``solve`` recurses as defined; ``check`` runs an explicit stack."""

PARAMS = {'x0': 111, 'step': 11, 'add': 10, 'cut': 100}
ANSWER = 109
VARIANTS = [{'x0': 150}, {'x0': 105}, {'x0': 200, 'step': 12}]


def solve(x0=111, step=11, add=10, cut=100):
    def f(x):
        return x + add if x < cut else f(f(x - step))
    return f(x0)


def check(x0=111, step=11, add=10, cut=100):
    # stack of pending applications of f
    val, pending = x0, 1
    while pending:
        if val < cut:
            val += add
            pending -= 1
        else:
            val -= step
            pending += 1
    return val
