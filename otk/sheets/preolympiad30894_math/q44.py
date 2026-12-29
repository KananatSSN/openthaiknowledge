"""ข้อ 44 — 9x⁴ + 42x²y² + 49y⁴ = (3x² + 7y²)²; the others drop or change a term.

``solve`` tests the sample x, y; ``check`` a grid as well."""

PARAMS = {'x': 2, 'y': 3}
ANSWER = 'ค'
VARIANTS = [{'x': 5}, {'y': -4}, {'x': -3, 'y': 7}]


def identities(x, y):
    return {'ก': (1 - x) * (1 - y) == 1 - x * y, 'ข': (x - y) ** 2 * (x + y) ** 2 == x ** 4 - y ** 4,
            'ค': 9 * x ** 4 + 7 * y * y * (6 * x * x + 7 * y * y) == (3 * x * x + 7 * y * y) ** 2,
            'ง': 125 * x ** 3 - 8 * y ** 3 == (5 * x - 2 * y) * (25 * x * x + 20 * x * y + 4 * y * y)}


def solve(x=2, y=3):
    return ', '.join(k for k, t in identities(x, y).items() if t)


def check(x=2, y=3):
    rows = [identities(p, q) for p, q in [(x, y)] + [(p, q) for p in range(-3, 4) for q in range(-3, 4)]]
    return ', '.join(k for k in 'กขคง' if all(r[k] for r in rows))
