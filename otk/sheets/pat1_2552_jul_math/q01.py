"""ข้อ 1 — the contrapositive of ∀x[P] → ∃x[∼Q] is ∀x[Q] → ∃x[∼P]: choice 2.

``given`` names the sentence ('A' for all, 'E' for some, '-' for not). The answer lists the choices with the same meaning. ``check`` tries all P and Q
on a universe of three."""
from itertools import product

PARAMS = {'given': 'AP>E-Q'}
ANSWER = (2,)
VARIANTS = [{'given': 'E-Q>AP'}, {'given': 'EP>AQ'}, {'given': 'A-P>EQ'}]
CHOICES = ('A-P>EQ', 'AQ>E-P', 'EP>AQ', 'E-Q>AP')


def solve(given):
    def flip(s):
        return ('E' if s[0] == 'A' else 'A') + (s[2:] if s[1] == '-' else '-' + s[1:])
    # u → v is "not u, or v", in any order
    clause = lambda s: frozenset((flip(s.split('>')[0]), s.split('>')[1]))
    return tuple(i for i, c in enumerate(CHOICES, 1) if clause(c) == clause(given))


def check(given):
    def value(s, sets):
        def part(t):
            row = [v != ('-' in t) for v in sets[t[-1]]]
            return all(row) if t[0] == 'A' else any(row)
        a, b = s.split('>')
        return not part(a) or part(b)
    B = list(product((True, False), repeat=3))
    return tuple(i for i, c in enumerate(CHOICES, 1)
                 if all(value(c, {'P': p, 'Q': q}) == value(given, {'P': p, 'Q': q}) for p in B for q in B))
