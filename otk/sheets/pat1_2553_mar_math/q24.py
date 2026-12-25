"""ข้อ 24 — with powers, 2³ ≠ 3², (2²)³ ≠ 2^(2³), 2⁵ ≠ 2² + 2³ and (1 + 1)² ≠ 1² + 1²: none holds.

``op`` names the operation: 'pow' is the printed one. The answer lists the true ones of ก–ง. ``check`` tries small numbers."""
PARAMS = {'op': 'pow'}
ANSWER = 'ไม่มี'
VARIANTS = [{'op': 'mul'}, {'op': 'first'}, {'op': 'add'}]


def solve(op):
    # mul has all four laws; a ∗ b = a is associative and splits a sum on the left; add is commutative and associative
    return {'pow': 'ไม่มี', 'mul': 'กขคง', 'first': 'ขง', 'add': 'กข'}[op]


def check(op):
    f = {'pow': lambda a, b: a ** b, 'mul': lambda a, b: a * b, 'first': lambda a, b: a, 'add': lambda a, b: a + b}[op]
    laws = (lambda a, b, c: f(a, b) == f(b, a), lambda a, b, c: f(f(a, b), c) == f(a, f(b, c)),
            lambda a, b, c: f(a, b + c) == f(a, b) + f(a, c), lambda a, b, c: f(a + b, c) == f(a, c) + f(b, c))
    R = range(1, 4)
    return ''.join(n for n, g in zip('กขคง', laws) if all(g(a, b, c) for a in R for b in R for c in R)) or 'ไม่มี'
