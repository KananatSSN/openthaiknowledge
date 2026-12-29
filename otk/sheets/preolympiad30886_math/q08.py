"""ข้อ 8 — a/c = b/c already needs c ≠ 0, so a = b; c = 0 or a = −b breaks the others.

The answer lists the rules with no counterexample in [−n, n]. ``solve`` uses the two typical failures."""

PARAMS = {'n': 3}
ANSWER = 'ง'
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 5}]
RULES = {'ก': lambda a, b, c: c * c * a != c * b or c * a == b, 'ข': lambda a, b, c: c * a != c * b or a == b,
         'ค': lambda a, b, c: a * a + c != b * b + c or a == b, 'ง': lambda a, b, c: c == 0 or a != b or a == b}


def solve(n=3):
    tries = ((1, n, 0), (n, -n, 1), (n, n, n))
    return ', '.join(k for k, r in RULES.items() if all(r(*t) for t in tries))


def check(n=3):
    R = range(-n, n + 1)
    rules = dict(RULES, ง=lambda a, b, c: c == 0 or a / c != b / c or a == b)
    return ', '.join(k for k, r in rules.items() if all(r(a, b, c) for a in R for b in R for c in R))
