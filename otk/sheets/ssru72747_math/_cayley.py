"""The Cayley table of ข้อ 11: G = {1, 2, 3, 4} is cyclic with generator 2, labelled 2⁰ = 4, 2¹ = 2, 2² = 1, 2³ = 3; the printed table hides
1 ∗ 1 (= a), 1 ∗ 4 (= b) and 3 ∗ 1 (= c). ``labels`` gives the label of exponents 0…3 (printed: (4, 2, 1, 3)).
"""

from itertools import product

LABELS = (4, 2, 1, 3)
HIDDEN = {"a": (1, 1), "b": (1, 4), "c": (3, 1)}


def table(labels=LABELS):
    exp = {lab: i for i, lab in enumerate(labels)}
    return {(x, y): labels[(exp[x] + exp[y]) % 4] for x in labels for y in labels}


def printed(labels=LABELS):
    t = table(labels)
    for cell in HIDDEN.values():
        t[cell] = None
    return t


def deduce(labels=LABELS):
    """Each hidden cell from commutativity if the mirror cell is printed, else from associativity x ∗ (y ∗ z) = (x ∗ y) ∗ z."""
    t = printed(labels)
    out = {}
    for name, (x, w) in HIDDEN.items():
        if t[(w, x)] is not None:
            out[name] = t[(w, x)]
            continue
        for y, z in product(labels, repeat=2):
            if t[(y, z)] == w and t[(x, y)] is not None and t[(t[(x, y)], z)] is not None:
                out[name] = t[(t[(x, y)], z)]
                break
    return tuple(out[k] for k in sorted(HIDDEN))


def search(labels=LABELS):
    t = printed(labels)
    found = []
    for vals in product(labels, repeat=len(HIDDEN)):
        u = dict(t)
        for k, v in zip(sorted(HIDDEN), vals):
            u[HIDDEN[k]] = v
        if all(u[(x, y)] == u[(y, x)] for x in labels for y in labels) and all(
                u[(u[(x, y)], z)] == u[(x, u[(y, z)])] for x in labels for y in labels for z in labels):
            found.append(vals)
    return found[0] if len(found) == 1 else None
