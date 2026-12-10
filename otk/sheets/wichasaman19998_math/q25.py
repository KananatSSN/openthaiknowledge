"""ข้อ 25 — weighted by credits (3, 2, 3, 2): จ้อย 34/10 = 3.4, แจง 35/10 = 3.5, แจ๋ว 32/10 = 3.2, so from lowest:
แจ๋ว, จ้อย, แจง.

The answer is the names from lowest GPA to highest. ``check`` compares the GPAs pairwise by
cross-multiplying totals, without dividing."""

from fractions import Fraction

PARAMS = {'credits': (3, 2, 3, 2), 'grades': (('จ้อย', (4, 3, 4, 2)), ('แจง', (3, 4, 4, 3)), ('แจ๋ว', (4, 4, 2, 3)))}
ANSWER = ('แจ๋ว', 'จ้อย', 'แจง')
VARIANTS = [{'credits': (1, 1, 1, 1), 'grades': (('ก', (4, 3, 4, 2)), ('ข', (3, 4, 4, 4)), ('ค', (2, 2, 2, 2)))},
            {'credits': (2, 3, 2, 3)}, {'credits': (1, 3, 1, 3)}]


def solve(credits=PARAMS['credits'], grades=PARAMS['grades']):
    gpa = {name: Fraction(sum(c * g for c, g in zip(credits, gs)), sum(credits)) for name, gs in grades}
    if len(set(gpa.values())) < len(gpa):
        return None
    return tuple(sorted(gpa, key=gpa.get))


def check(credits=PARAMS['credits'], grades=PARAMS['grades']):
    pts = {name: sum(c * g for c, g in zip(credits, gs)) for name, gs in grades}
    names = [name for name, _ in grades]
    rank = {n: sum(1 for m in names if pts[m] < pts[n]) for n in names}
    if len(set(rank.values())) < len(names):
        return None
    return tuple(sorted(names, key=rank.get))
