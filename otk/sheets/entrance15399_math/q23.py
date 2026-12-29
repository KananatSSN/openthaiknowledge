"""ข้อ 23 — f(1) is −5/6 in 1 and 3 in each of the others.

``check`` integrates from 0 to 1 by Simpson's rule, after putting x = u² in 2 and x = u³ in 3."""
PARAMS = {'c': 4}                               # (cx² + 1)(x − 1)
ANSWER = '1'
VARIANTS = [{'c': -42}]


def solve(c=4):
    return '1' if abs(-c / 12 - 1 / 2 - 3) > 1e-9 else 'ไม่มี'


def check(c=4):
    F = (lambda x: (c * x * x + 1) * (x - 1), lambda u: 8 - 10 * u, lambda u: 4 * u * 3 * u * u, lambda x: 4 * x * (x * x + 1))
    v = [round((f(0) + 4 * f(0.5) + f(1)) / 6, 9) for f in F]
    return ', '.join(str(i) for i, x in enumerate(v, 1) if v.count(x) == 1) or 'ไม่มี'
