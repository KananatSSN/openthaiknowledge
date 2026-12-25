"""ข้อ 2 — "unless" gives: Sunday and no exam → eats there. Not eating leaves two reasons open, and nothing is known of other Sundays: choice 4.

``strict`` says whether an exam also stops him (then choice 3 follows) and ``sunday`` whether today is known to be a Sunday. The answer
lists the conclusions that follow, or 4 for none. ``check`` goes through all cases."""
from itertools import product

PARAMS = {'strict': False, 'sunday': False}
ANSWER = (4,)
VARIANTS = [{'strict': True}, {'sunday': True}, {'strict': True, 'sunday': True}]


def solve(strict, sunday):
    if sunday:
        return (2, 3)
    return (3,) if strict else (4,)


def check(strict, sunday):
    good = [True] * 3
    for is_sunday, exam, eats, other_exam, other_eats in product((False, True), repeat=5):
        if eats or sunday and not is_sunday:
            continue
        if is_sunday:
            other_exam, other_eats = exam, eats           # the Sunday spoken of is today
        if other_exam or other_eats:                      # the rule for that Sunday
            if not (strict and other_exam and other_eats):
                good[0] &= not is_sunday
                good[1] &= exam
                good[2] &= not other_eats or not other_exam
    return tuple(i for i, v in enumerate(good, 1) if v) or (4,)
