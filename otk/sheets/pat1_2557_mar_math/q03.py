"""ข้อ 3 — ก: p true makes p ∨ q true, so r ∧ s and with it s is true. ข: both sides say that p and q together give r and s.
Both are right.

``ask`` is the proposition concluded in ก and ``parts`` the two consequents on the right of ข. ``check`` uses the truth
table."""
from itertools import product

PARAMS = {'ask': 's', 'parts': ('r', 's')}
ANSWER = 'กข'
VARIANTS = [{'ask': 'q'}, {'parts': ('r', 'r')}, {'ask': 'q', 'parts': ('s', 's')}]


def solve(ask, parts):
    return ('ก' if ask != 'q' else '') + ('ข' if set(parts) == {'r', 's'} else '') or 'ไม่มี'


def check(ask, parts):
    imp = lambda u, v: (not u) or v
    first = second = True
    for row in product((True, False), repeat=4):
        v = dict(zip('pqrs', row))
        p, q, r, s = row
        if p and (p or q) == (r and s):
            first &= v[ask]
        second &= imp(p and q, r and s) == (imp(q, imp(p, v[parts[0]])) and imp(p, imp(q, v[parts[1]])))
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
