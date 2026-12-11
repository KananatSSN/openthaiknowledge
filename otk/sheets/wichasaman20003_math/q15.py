"""ข้อ 15 — ก (the triple product is cyclic) is true; ข (the cross product is not associative) is false; ค (u⃗ · v⃗ = v⃗ · u⃗)
is true; ง: u⃗ × u⃗ + u⃗ × v⃗ − v⃗ × u⃗ − v⃗ × v⃗ = 2(u⃗ × v⃗), true. 3 statements.

The answer is how many of the listed identities hold for all vectors. ``solve`` uses the known rules;
``check`` tests each on random integer vectors."""

import random

ALL = ('triple_cyclic', 'cross_assoc', 'diff_dot_sum', 'diff_cross_sum')
PARAMS = {'statements': ALL}
ANSWER = 3
VARIANTS = [{'statements': ('cross_assoc',)}, {'statements': ('triple_cyclic', 'diff_dot_sum')},
            {'statements': ('cross_assoc', 'diff_cross_sum')}]

RULES = {'triple_cyclic': True, 'cross_assoc': False, 'diff_dot_sum': True, 'diff_cross_sum': True}


def solve(statements=ALL):
    return sum(RULES[s] for s in statements)


def _cross(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def _dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def check(statements=ALL):
    rng = random.Random(15)
    add = lambda u, v: tuple(a + b for a, b in zip(u, v))
    sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
    tests = {
        'triple_cyclic': lambda u, v, w: _dot(_cross(u, v), w) == _dot(u, _cross(v, w)),
        'cross_assoc': lambda u, v, w: _cross(_cross(u, v), w) == _cross(u, _cross(v, w)),
        'diff_dot_sum': lambda u, v, w: _dot(sub(u, v), add(u, v)) == _dot(u, u) - _dot(v, v),
        'diff_cross_sum': lambda u, v, w: _cross(sub(u, v), add(u, v)) == tuple(2 * x for x in _cross(u, v)),
    }
    trios = [tuple(tuple(rng.randint(-9, 9) for _ in range(3)) for _ in range(3)) for _ in range(200)]
    return sum(all(tests[s](*t) for t in trios) for s in statements)
