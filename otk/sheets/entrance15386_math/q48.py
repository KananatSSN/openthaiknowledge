"""ข้อ 48 — g(1) = 5 and g′(1) = 0, so f′(1) = 11 · 5.

``check`` takes a quotient for two polynomials g with that high point."""
PARAMS = {'top': 5}
ANSWER = 55
TOL = 1e-6
VARIANTS = [{'top': 4}, {'top': 2}]


def solve(top=5):
    return 11 * top


def check(top=5):
    out = []
    for k in (1, 3):
        def f(x, k=k):
            return (3 * x * x + 5 * x) * (top - k * (x - 1) ** 2 + (x - 1) ** 3)
        out.append((f(1 + 1e-5) - f(1 - 1e-5)) / 2e-5)
    assert abs(out[0] - out[1]) < 1e-5
    return out[0]
