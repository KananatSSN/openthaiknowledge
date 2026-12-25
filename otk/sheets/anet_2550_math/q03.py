"""ข้อ 3 — some x has ~R(x), so Q(x) by the third premise: ∃x[Q(x)] follows. Nothing gives a P(x) or Q(x) for all x.

``fourth`` is the fourth premise. The answer lists the conclusions that follow. ``solve`` looks at the kinds of members allowed; ``check``
runs through all universes with one, two or three members."""
from itertools import combinations_with_replacement, product

PARAMS = {'fourth': 'some not R'}
ANSWER = (2,)
VARIANTS = [{'fourth': 'some P'}, {'fourth': 'all not R'}, {'fourth': 'some R'}]
KINDS = [(p, q, r) for p, q, r in product((True, False), repeat=3) if (not p or q) and (q or r)]


def solve(fourth):
    word, *rest = fourth.split()
    test = lambda k: k['PQR'.index(rest[-1])] != ('not' in rest)
    allowed = [k for k in KINDS if word != 'all' or test(k)]
    sure = [k for k in allowed if test(k)]                # some member is one of these
    follows = (all(k[0] for k in sure), all(k[1] for k in sure), all(k[0] for k in allowed), all(k[1] for k in allowed))
    return tuple(i for i, f in enumerate(follows, 1) if f)


def check(fourth):
    word, *rest = fourth.split()
    test = lambda k: k['PQR'.index(rest[-1])] != ('not' in rest)
    good = [True] * 4
    for n in (1, 2, 3):
        for U in combinations_with_replacement(KINDS, n):
            if (all if word == 'all' else any)(test(k) for k in U):
                for i, v in enumerate((any(k[0] for k in U), any(k[1] for k in U), all(k[0] for k in U), all(k[1] for k in U))):
                    good[i] &= v
    return tuple(i for i, g in enumerate(good, 1) if g)
