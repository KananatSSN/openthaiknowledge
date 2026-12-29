"""ข้อ 11 — With t = x − 2, f(t) = 2(t + 2) − 1 = 2t + 3, so f(x²) = 2x² + 3.

The answer is (coefficient of x², constant). ``check`` reads two values of f from the rule."""
PARAMS = {'shift': 2, 'a': 2, 'b': -1}
ANSWER = (2, 3)
VARIANTS = [{'shift': 3}, {'a': 5, 'b': 4}]


def solve(shift=2, a=2, b=-1):
    return a, a * shift + b


def check(shift=2, a=2, b=-1):
    f = {x - shift: a * x + b for x in range(-20, 21)}
    return f[1] - f[0], f[0]
