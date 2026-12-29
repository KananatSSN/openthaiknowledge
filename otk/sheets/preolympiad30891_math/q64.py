"""ข้อ 64 — A difference of squares: 2b²·2a² = 4a²b² = (2ab)².

The answer is the matching option at the sample a, b. ``check`` tests a grid as well."""

PARAMS = {'a': 3, 'b': 5}
ANSWER = 'ง'
VARIANTS = [{'a': 2, 'b': 7}, {'a': -4}, {'a': 6, 'b': -1}]
OPTIONS = {'ก': lambda a, b: 2 * a * b, 'ข': lambda a, b: 4 * a * b,
           'ค': lambda a, b: 2 * (a * b) ** 2, 'ง': lambda a, b: (2 * a * b) ** 2}


def solve(a=3, b=5):
    value = 2 * b * b * 2 * a * a
    return ', '.join(k for k, f in OPTIONS.items() if f(a, b) == value)


def check(a=3, b=5):
    points = [(a, b)] + [(x, y) for x in range(-3, 4) for y in range(-3, 4)]
    return ', '.join(k for k, f in OPTIONS.items()
                     if all(f(x, y) == (x * x + y * y) ** 2 - (x * x - y * y) ** 2 for x, y in points))
