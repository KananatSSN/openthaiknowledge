"""ข้อ 5 — √(√2 + 2) ≠ √(1 + √3) for (1, 1, 2), and √3 ≠ √2 + √2 for (1, 1, 1): both are wrong.

``op`` names the operation: 'root' is the printed one. The answer is (ก, ข). ``check`` tries small numbers."""
PARAMS = {'op': 'root'}
ANSWER = (False, False)
VARIANTS = [{'op': 'add'}, {'op': 'mul'}, {'op': 'max'}]


def solve(op):
    # add, mul and max are associative; only mul splits a sum
    return op != 'root', op == 'mul'


def check(op):
    f = {'root': lambda a, b: (a + b) ** 0.5, 'add': lambda a, b: a + b, 'mul': lambda a, b: a * b, 'max': max}[op]
    R = range(1, 5)
    same = lambda g: all(abs(g(a, b, c)) < 1e-9 for a in R for b in R for c in R)
    return same(lambda a, b, c: f(f(a, b), c) - f(a, f(b, c))), same(lambda a, b, c: f(a, b + c) - f(a, b) - f(a, c))
