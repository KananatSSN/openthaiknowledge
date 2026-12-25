"""ข้อ 2 — with n(A ∩ B) = y and n(A ∩ B ∩ C) = x: 12 = 2y − x (A has no members of its own) and 20 = 43 − 3y + x, so y = 11,
x = 10. n((A ∪ B)′ ∩ C) = 16 − 12 = 4, not 5: choice 5.

``sizes`` are n(A), n(B), n(C) and n(A ∪ B ∪ C); ``claims`` the five printed numbers. The answer lists the wrong choices.
``check`` tries every way to fill the diagram."""
PARAMS = {'sizes': (12, 15, 16, 20), 'claims': (10, 11, 4, 12, 5)}
ANSWER = (5,)
VARIANTS = [{'claims': (10, 11, 4, 12, 4)}, {'claims': (9, 11, 5, 12, 4)}, {'sizes': (10, 14, 15, 20)}]


def solve(sizes, claims):
    a, b, c, total = sizes
    y = b + c - total                                    # A ⊂ B ∪ C, so n(B ∪ C) is the total
    x = 2 * y - a
    facts = (x, y, b - y, 2 * y - x, c - 2 * y + x)
    return tuple(i for i, (f, v) in enumerate(zip(facts, claims), 1) if f != v)


def check(sizes, claims):
    a, b, c, total = sizes
    found = set()
    for x in range(a + 1):
        for ab in range(a - x + 1):                      # in A and B only
            ac = a - x - ab
            for bc in range(b - x - ab + 1):
                bo, co = b - x - ab - bc, c - x - ac - bc
                if co >= 0 and x + ab == x + bc == x + ac and x + ab + ac + bc + bo + co == total:
                    found.add((x, x + ab, bc + bo, ac + bc + x, co))
    if len(found) != 1:
        return None
    return tuple(i for i, (f, v) in enumerate(zip(found.pop(), claims), 1) if f != v)
