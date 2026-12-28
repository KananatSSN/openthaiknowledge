"""ข้อ 21 — (a + b)(a + c) − (a + bc) = a(a + b + c − 1), so the rule holds when a + b + c = 1.

The answer lists the conditions under which it always holds, tried on values up to n.
``solve`` uses the factor, ``check`` the two sides."""

PARAMS = {'n': 4}
ANSWER = 'ค'
VARIANTS = [{'n': 3}, {'n': 6}, {'n': 8}]


def triples(n):
    R = range(-n, n + 1)
    return {'ก': [(a, a, a) for a in R], 'ข': [(a, b, -a - b) for a in R for b in R],
            'ค': [(a, b, 1 - a - b) for a in R for b in R], 'ง': [(a, b, a + b) for a in R for b in R]}


def solve(n=4):
    return ', '.join(k for k, rows in triples(n).items() if all(a * (a + b + c - 1) == 0 for a, b, c in rows))


def check(n=4):
    return ', '.join(k for k, rows in triples(n).items() if all(a + b * c == (a + b) * (a + c) for a, b, c in rows))
