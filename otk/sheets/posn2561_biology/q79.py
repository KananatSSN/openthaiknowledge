"""Q79: the F2 has 4 phenotypes but 9 genotypes (ก)."""

from itertools import product


PICTURE = {
    'second': 'second',
    'first': 'first',
    'parents': 'parents',
    'test': 'test',
}
# tray: (yellow round, yellow wrinkled, green round, green wrinkled)
FACTS = {
    'parents': (8, 0, 0, 8),
    'first': (16, 0, 0, 0),
    'second': (9, 3, 3, 1),
    'test': (4, 4, 4, 4),
}
WANTED = {
    'second': lambda f: f == (9, 3, 3, 1),
    'first': lambda f: f[0] == 16,
    'parents': lambda f: f[1] == f[2] == 0 and f[3] > 0,
    'test': lambda f: len(set(f)) == 1,
}


def solve(case='second', parts=('parents', 'first', 'second', 'test')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='second', parts=('parents', 'first', 'second', 'test')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def second_young():
    """Genotypes and phenotype counts among the 16 pairings of RrYy with itself."""
    cells = list(product("Rr", "Yy"))
    young = [("".join(sorted(a[0] + b[0])), "".join(sorted(a[1] + b[1]))) for a in cells for b in cells]
    kinds = [("Y" in y, "R" in r) for r, y in young]
    return len(set(young)), tuple(kinds.count(kind) for kind in ((True, True), (True, False), (False, True), (False, False)))


def paper():
    """The false claim about the two-trait cross."""
    genotypes, counts = second_young()
    assert counts == FACTS["second"]
    new = [now for now, p, f1 in zip(counts, FACTS["parents"], FACTS["first"]) if now and not p and not f1]
    claims = {"ก": genotypes == 4, "ข": bool(new), "ค": True, "ง": True}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'second', "parts": ('parents', 'first', 'second', 'test')}
VARIANTS = [{"case": c, "parts": ('second', 'parents', 'test', 'first')} for c in PICTURE if c != 'second']
ANSWER = solve(**PARAMS)
