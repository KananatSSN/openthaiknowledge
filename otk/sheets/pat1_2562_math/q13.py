"""ข้อ 13 — 5x + 7y = 287 has x a multiple of 7: x = 7, 14, …, 56, eight ways (ก false), totals 43 to 57 (ข, ค true).

``claims`` are the count, the least total and the greatest total stated. The answer names the true statements.
``solve`` steps along the solutions by (b, −a); ``check`` tries every pair."""
from math import gcd

PARAMS = {'a': 5, 'b': 7, 'c': 287, 'claims': (9, 43, 57)}
ANSWER = 'ขค'
VARIANTS = [{'c': 210, 'claims': (5, 32, 40)}, {'a': 3, 'b': 8, 'c': 100, 'claims': (4, 15, 30)},
            {'a': 4, 'b': 9, 'c': 200, 'claims': (5, 25, 45)}]


def solve(a, b, c, claims):
    assert gcd(a, b) == 1
    x = c * pow(a, -1, b) % b or b
    n = (c - b - a * x) // (a * b) + 1
    y = (c - a * x) // b
    totals = (x + y, x + y + (n - 1) * (b - a))
    facts = (n, min(totals), max(totals))
    return ''.join(s for s, t in zip('กขค', (f == g for f, g in zip(facts, claims))) if t)


def check(a, b, c, claims):
    totals = [x + y for x in range(1, c) for y in range(1, c // b + 1) if a * x + b * y == c]
    facts = (len(totals), min(totals), max(totals))
    return ''.join(s for s, t in zip('กขค', (f == g for f, g in zip(facts, claims))) if t)
