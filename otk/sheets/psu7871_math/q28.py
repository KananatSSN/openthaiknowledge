"""ข้อ 28 — x² → 0⁺ gives 2·0 + 5 = 5; x − 1 → 0⁻ gives 0 − 1 = −1; 2x − 1 → 1⁺ gives 3 + 2 = 5: total 9.

The answer is the sum. ``f1`` = (a, b) for ax + b on x < 0, ``f2`` likewise on [0, 1), ``f3`` = (a, b) for ax² + b on x ≥ 1.
``check`` evaluates near the limits."""

PARAMS = {'f1': (1, -1), 'f2': (2, 5), 'f3': (3, 2)}
ANSWER = 9
VARIANTS = [{'f1': (1, 4)}, {'f2': (2, 1)}, {'f3': (1, 7)}]


def solve(f1=(1, -1), f2=(2, 5), f3=(3, 2)):
    return f2[1] + (f1[1]) + (f3[0] + f3[1])


def check(f1=(1, -1), f2=(2, 5), f3=(3, 2)):
    def f(x):
        if x < 0:
            return f1[0] * x + f1[1]
        if x < 1:
            return f2[0] * x + f2[1]
        return f3[0] * x * x + f3[1]

    h = 1e-9
    v = f((-h) ** 2) + f((1 - h) - 1) + f(2 * (1 + h) - 1)
    return round(v, 6) if abs(v - round(v)) > 1e-6 else round(v)
