"""The Cayley table of ข้อ 21: a commutative operation on {1, 2, 3, 4}; it is the cyclic group with generator 1 labelled 1⁰ = 2, 1¹ = 1,
1² = 3, 1³ = 4. The printed table blanks six cells; commutativity alone fills them from their mirror cells.
"""

from itertools import product

LABELS = (2, 1, 3, 4)
BLANKS = ((1, 3), (2, 1), (2, 4), (3, 2), (3, 4), (4, 1))


def table(labels=LABELS):
    exp = {lab: i for i, lab in enumerate(labels)}
    return {(x, y): labels[(exp[x] + exp[y]) % 4] for x in labels for y in labels}


def printed(labels=LABELS):
    t = table(labels)
    for cell in BLANKS:
        t[cell] = None
    return t


def fill(labels=LABELS):
    """Each blank from its mirror (which is printed)."""
    t = printed(labels)
    for (x, y) in BLANKS:
        t[(x, y)] = t[(y, x)]
    return tuple(tuple(t[(x, y)] for y in (1, 2, 3, 4)) for x in (1, 2, 3, 4))


def search(labels=LABELS):
    """Every completion that is commutative (and, as a check, a Latin square)."""
    t = printed(labels)
    found = []
    for vals in product((1, 2, 3, 4), repeat=len(BLANKS)):
        u = dict(t)
        u.update(zip(BLANKS, vals))
        if all(u[(x, y)] == u[(y, x)] for x in labels for y in labels) and all(
                len({u[(x, y)] for y in labels}) == 4 for x in labels):
            found.append(tuple(tuple(u[(x, y)] for y in (1, 2, 3, 4)) for x in (1, 2, 3, 4)))
    return found[0] if len(found) == 1 else None
