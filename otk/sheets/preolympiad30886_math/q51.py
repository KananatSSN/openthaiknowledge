"""ข้อ 51 — ab(ab² − 2b) = a²b³ − 2ab² is the only true expansion.

``solve`` tests the sample a, b; ``check`` a grid as well."""

PARAMS = {'a': 3, 'b': 5}
ANSWER = 'ง'
VARIANTS = [{'a': 2, 'b': 7}, {'a': -4, 'b': 3}, {'a': 5, 'b': -2}]


def identities(a, b):
    return {'ก': a ** 3 * b ** 2 + a * b == a * b * (a * a * b + a * b),
            'ข': a ** 2 * b ** 3 - a ** 3 * b ** 2 == a * b * b * (a * b - a * a * b),
            'ค': a * a * b - 2 * a * b == a * b * (a - 2 * b),
            'ง': a ** 2 * b ** 3 - 2 * a * b * b == a * b * (a * b * b - 2 * b)}


def solve(a=3, b=5):
    return ', '.join(k for k, t in identities(a, b).items() if t)


def check(a=3, b=5):
    rows = [identities(x, y) for x, y in [(a, b)] + [(x, y) for x in range(-4, 5) for y in range(-4, 5)]]
    return ', '.join(k for k in 'กขคง' if all(r[k] for r in rows))
