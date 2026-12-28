"""ข้อ 32 — a² − b² = (a − b)(a + b) is the only identity among the four.

``solve`` tests the coefficient identities at the sample a, b; ``check`` uses a whole grid (the sample
is one more point)."""

PARAMS = {'a': 5, 'b': 2}
ANSWER = 'ข'
VARIANTS = [{'a': -3, 'b': 4}, {'a': 7, 'b': 3}, {'a': 2, 'b': -9}]


def identities(a, b):
    return {'ก': (a - b) ** 2 == (a - b) * (a + b), 'ข': a * a - b * b == (a - b) * (a + b),
            'ค': a * b * b - a * a * b == a * a * b * b * (a - b),
            'ง': a ** 3 * b * b + a * b * b == a * b * (a + b)}


def solve(a=5, b=2):
    return ', '.join(k for k, t in identities(a, b).items() if t)


def check(a=5, b=2):
    points = [(a, b)] + [(x, y) for x in range(-4, 5) for y in range(-4, 5)]
    rows = [identities(x, y) for x, y in points]
    return ', '.join(k for k in 'กขคง' if all(r[k] for r in rows))
