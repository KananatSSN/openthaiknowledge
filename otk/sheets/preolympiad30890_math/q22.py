"""ข้อ 22 — b² − a² = −(a − b)(a + b) is the only identity among the four.

``solve`` tests the sample a, b; ``check`` a grid as well."""

PARAMS = {'a': 5, 'b': 2}
ANSWER = 'ข'
VARIANTS = [{'a': 3, 'b': -4}, {'a': 2, 'b': 7}, {'a': -6, 'b': 5}]


def identities(a, b):
    return {'ก': a * b * b - a * a * b == a * b * (a - b), 'ข': b * b - a * a == -(a - b) * (a + b),
            'ค': a ** 3 + b ** 3 == (a - b) * (a * a + a * b + b * b),
            'ง': (a + b) ** 3 == a ** 3 + 3 * a * b + b ** 3}


def solve(a=5, b=2):
    return ', '.join(k for k, t in identities(a, b).items() if t)


def check(a=5, b=2):
    rows = [identities(x, y) for x, y in [(a, b)] + [(x, y) for x in range(-4, 5) for y in range(-4, 5)]]
    return ', '.join(k for k in 'กขคง' if all(r[k] for r in rows))
