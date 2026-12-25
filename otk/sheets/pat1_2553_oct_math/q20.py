"""ข้อ 20 — a Θ b is the larger and a △ b the smaller number, and all three laws hold.

``ops`` name Θ and △. The answer is (ก, ข, ค). ``check`` tries small numbers."""
PARAMS = {'ops': ('max', 'min')}
ANSWER = (True, True, True)
VARIANTS = [{'ops': ('add', 'min')}, {'ops': ('first', 'min')}, {'ops': ('add', 'mul')}]


def solve(ops):
    # every operation used here is associative; only 'first' (a Θ b = a) is not commutative; min does not split a sum
    return ops[0] != 'first', True, ops != ('add', 'min')


def check(ops):
    named = {'max': lambda a, b: a if a >= b else b, 'min': lambda a, b: b if a > b else a, 'add': lambda a, b: a + b,
             'mul': lambda a, b: a * b, 'first': lambda a, b: a}
    f, g = named[ops[0]], named[ops[1]]
    R = range(1, 7)
    return (all(f(a, b) == f(b, a) for a in R for b in R), all(f(a, f(b, c)) == f(f(a, b), c) for a in R for b in R for c in R),
            all(g(a, f(b, c)) == f(g(a, b), g(a, c)) for a in R for b in R for c in R))
