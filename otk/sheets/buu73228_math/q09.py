"""ข้อ 3.4 — at −∞, √(x² − 3) = |x|√(1 − 3/x²) ~ −x, so the quotient behaves like (3x + x)/(−x): the limit is −4.

The answer is the limit of (ax − √(x² − 3) + 7)/(4 − x), which is −(a + 1). ``check`` evaluates at large negative x."""

PARAMS = {'a': 3}
ANSWER = -4
VARIANTS = [{'a': 1}, {'a': -2}, {'a': 5}]


def solve(a=3):
    return -(a + 1)


def check(a=3):
    vals = []
    for x in (-1e6, -1e7):
        vals.append((a * x - (x * x - 3) ** 0.5 + 7) / (4 - x))
    v = vals[-1]
    return int(round(v)) if abs(v - round(v)) < 1e-5 else v
