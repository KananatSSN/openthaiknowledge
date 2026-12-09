"""f = (1 − x²)/(1 − x) for x < 1, m x for x ≥ 1 (m = 2), at a = 1 (ข้อ 9–10): the three conditions of continuity.
``conditions`` evaluates them by algebra (the left piece is 1 + x); ``conditions_numeric`` by one-sided evaluation."""


def conditions(m):
    left, right, value = 2.0, m, m
    return (("f(a) defined", True), ("lim exists", left == right), ("lim = f(a)", left == right == value))


def conditions_numeric(m):
    def f(x):
        return (1 - x * x) / (1 - x) if x < 1 else m * x

    left, right, value = f(1 - 1e-9), f(1 + 1e-9), f(1.0)
    exists = abs(left - right) < 1e-6
    return (("f(a) defined", value == value), ("lim exists", exists), ("lim = f(a)", exists and abs(left - value) < 1e-6))
