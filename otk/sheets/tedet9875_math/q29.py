"""ข้อ 29 — Joy and Jim and Jane go 4 times each.

``check`` fills in the week day by day; x lists the days that are out for each of them (Sunday is 0)."""
from fractions import Fraction
from itertools import product

PARAMS = {'x': [(0, 2, 4), (4, 6), (0,)]}
ANSWER = 3
VARIANTS = [{'x': [(0, 1, 3), (2, 4), (0,)]}]


def solve(x=[(0, 2, 4), (4, 6), (0,)]):
    def weeks(out):
        for days in product((0, 1), repeat=7):
            if not any(days[d] for d in out) and not any(all(days[d:d + 3]) for d in range(5)):
                yield days


    answers = set()
    for a, b, c in product(*(list(weeks(out)) for out in x)):
        n = [sum(day) for day in zip(a, b, c)]
        if n.count(3) == 1 and 0 not in n and all(sum(p[d] and n[d] == 1 for d in range(7)) == 1 for p in (a, b, c)):
            answers.add(sum(a) - Fraction(sum(b), sum(c)))
    assert len(answers) == 1
    return answers.pop()


def check(x=[(0, 2, 4), (4, 6), (0,)]):
    found = set()


    def fill(day, week):
        for p in range(3):
            if len(week) > 2 and all(p in s for s in week[-3:]) or sum(s == {p} for s in week) > 1:
                return
        if sum(len(s) == 3 for s in week) > 1:
            return
        if day == 7:
            if all({p} in week for p in range(3)) and {0, 1, 2} in week:
                a, b, c = (sum(p in s for s in week) for p in range(3))
                found.add((a * c - b) / c)
            return
        free = [p for p in range(3) if day not in x[p]]
        for bits in range(1, 2 ** len(free)):
            fill(day + 1, [*week, {p for i, p in enumerate(free) if bits >> i & 1}])


    fill(0, [])
    return min(found) if len(found) == 1 else None

