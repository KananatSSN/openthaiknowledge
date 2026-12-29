"""ข้อ 3 — The table is true exactly when an odd number of p, q, r are true; one of s, ~s is true, so t is false: ข, ค hold.

``check`` finds every binary connective that fits the table; ``want`` is the value of (s ⊗ t) ⊗ ~s."""
from itertools import product

PARAMS = {'want': True}
ANSWER = 'ข, ค'
VARIANTS = [{'want': False}]


def solve(want=True):
    t = not want
    values = {'ก': [t], 'ข': [not t or s for s in (True, False)], 'ค': [not (t and s) for s in (True, False)]}
    return ', '.join(k for k, v in values.items() if all(v))


def check(want=True):
    pairs = list(product((True, False), repeat=2))
    table = dict(zip(product((True, False), repeat=3), (c == 'T' for c in 'TFFTFTTF')))
    cases = []
    for outs in product((True, False), repeat=4):
        op = dict(zip(pairs, outs))
        if all(op[op[p, q], r] is v for (p, q, r), v in table.items()):
            cases += [(s, t) for s, t in pairs if op[op[s, t], not s] is want]
    assert cases
    tests = {'ก': lambda s, t: t, 'ข': lambda s, t: not t or s, 'ค': lambda s, t: not (t and s)}
    return ', '.join(k for k, f in tests.items() if all(f(s, t) for s, t in cases))
