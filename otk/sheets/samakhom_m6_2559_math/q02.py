"""ข้อ 2 — สน and แสง say opposite things, so สืบ lies ("both true"); then สน lies too, and แสง tells the truth: choice 3.

``claims`` holds what each of สืบ, สน and แสง says: (who, whether they are said to be honest). The answer lists who is honest.
``solve`` follows each value of the first speaker; ``check`` tries all eight cases."""
from itertools import product

PARAMS = {'claims': (((1, True), (2, True)), ((0, True),), ((1, False),))}
ANSWER = ((False, False, True),)
VARIANTS = [{'claims': (((1, False),), ((2, False),), ((0, False), (1, False)))}, {'claims': (((1, True),), ((2, True),), ((0, True),))},
            {'claims': (((2, False),), ((0, True),), ((0, True), (1, True)))}]


def solve(claims):
    out = []
    for mask in range(8):
        honest = {k for k in range(3) if mask >> k & 1}
        right = {k for k, said in enumerate(claims) if {w for w, v in said if v} <= honest and not {w for w, v in said if not v} & honest}
        if right == honest:
            out.append(tuple(k in honest for k in range(3)))
    return tuple(sorted(out))


def check(claims):
    return tuple(case for case in product((False, True), repeat=3)
                 if all(case[k] == all(case[w] == v for w, v in said) for k, said in enumerate(claims)))
