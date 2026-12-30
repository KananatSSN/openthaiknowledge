"""ข้อ 82 — "Every positive real …" is an implication under ∀x: option 3.

``check`` compares the forms on small number systems; keep = 'and' asks for "every number is positive and is the square of a
positive number"."""
PARAMS = {'keep': 'implies'}
ANSWER = '3'
VARIANTS = [{'keep': 'and'}]


def solve(keep='implies'):
    return '3' if keep == 'implies' else '1'


def check(keep='implies'):
    good = {'1', '3'}           # the last x of options 2 and 4 is free, so they are not statements
    for U in ((-1, 0, 1), (1,), (1, 4), (-2, 0), (1, 2, 4, 16), (0, 1), (4, 1, -1)):
        squares = {y * y for y in U if y > 0}
        positive = {x for x in U if x > 0}
        meaning = positive <= squares and (keep == 'implies' or positive == set(U))
        forms = {'1': all(x > 0 and any(y > 0 and x == y * y for y in U) for x in U),
                 '3': all(not x > 0 or any(y > 0 and x == y * y for y in U) for x in U)}
        good = {k for k in good if forms[k] == meaning}
    return ', '.join(sorted(good))
