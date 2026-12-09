"""The Cayley table of ข้อ 11: G = {1, 2, 3, 4} is a cyclic group with generator 1, labelled 1¹ = 1, 1² = 2, 1³ = 4, 1⁴ = 3, so x ∗ y
has the label of the sum of the exponents. The printed table hides 2 ∗ 2 (= a) and 3 ∗ 1 (= b). The parameter ``labels`` gives the
label of exponents 0, 1, 2, 3 (printed: (3, 1, 2, 4)).
"""

from itertools import product

LABELS = (3, 1, 2, 4)
HIDDEN = {"a": (2, 2), "b": (3, 1)}


def table(labels=LABELS):
    """The full table as a dict {(x, y): x ∗ y}."""
    exp = {lab: i for i, lab in enumerate(labels)}
    return {(x, y): labels[(exp[x] + exp[y]) % 4] for x in labels for y in labels}


def printed(labels=LABELS):
    """The printed table, with the hidden cells set to None."""
    t = table(labels)
    for cell in HIDDEN.values():
        t[cell] = None
    return t


def deduce(labels=LABELS):
    """a and b from the printed table: b by commutativity, a by associativity (a = x ∗ (y ∗ z) = (x ∗ y) ∗ z for some known
    decomposition of the hidden cell)."""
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
    return (out["a"], out["b"])


def search(labels=LABELS):
    """a and b by brute force: every completion that is commutative and associative."""
    t = printed(labels)
    found = []
    for a, b in product(labels, repeat=2):
        u = dict(t)
        u[HIDDEN["a"]], u[HIDDEN["b"]] = a, b
        if all(u[(x, y)] == u[(y, x)] for x in labels for y in labels) and all(
                u[(u[(x, y)], z)] == u[(x, u[(y, z)])] for x in labels for y in labels for z in labels):
            found.append((a, b))
    return found[0] if len(found) == 1 else None
