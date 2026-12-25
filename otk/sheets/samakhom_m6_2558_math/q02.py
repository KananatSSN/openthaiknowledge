"""ข้อ 2 — every x can have P or Q without P for all or Q for all (even or odd), so choice 2 is wrong.

``claims`` holds (quantifier, connective, way): '>' from the joined form to the split form, '<' back. The answer lists the wrong ones.
``check`` tries all P and Q on three members."""
from itertools import product

PARAMS = {'claims': (('all', 'and', '>'), ('all', 'or', '>'), ('some', 'and', '>'), ('some', 'or', '>'))}
ANSWER = (2,)
VARIANTS = [{'claims': (('all', 'and', '<'), ('all', 'or', '<'), ('some', 'and', '<'), ('some', 'or', '<'))},
            {'claims': (('some', 'and', '<'), ('all', 'or', '>'), ('all', 'or', '<'))},
            {'claims': (('some', 'or', '<'), ('some', 'and', '>'))}]


def solve(claims):
    return tuple(i for i, (q, c, way) in enumerate(claims, 1) if (q, c, way) in (('all', 'or', '>'), ('some', 'and', '<')))


def check(claims):
    bad = set()
    for P in product((False, True), repeat=3):
        for Q in product((False, True), repeat=3):
            for i, (q, c, way) in enumerate(claims, 1):
                test = all if q == 'all' else any
                join = (lambda a, b: a and b) if c == 'and' else (lambda a, b: a or b)
                one, two = test(join(a, b) for a, b in zip(P, Q)), join(test(P), test(Q))
                if way == '<':
                    one, two = two, one
                if one and not two:
                    bad.add(i)
    return tuple(sorted(bad))
