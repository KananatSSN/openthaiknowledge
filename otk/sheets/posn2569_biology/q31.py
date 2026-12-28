"""Q31: one B' makes a man bald, but a woman needs two. A bald daughter is B'B', so she has a B' from each parent:
her father is bald, and her mother may or may not be, but carries B' (ก)."""

from itertools import product

#: (is the father bald?, is the mother bald?)
COUPLES = {"both_hair": (False, False), "father_bald": (True, False), "mother_bald": (False, True), "both_bald": (True, True)}
PICTURE = {"carrier mother": "father_bald", "all sons, no daughter": "mother_bald", "all sons, maybe daughters": "both_bald",
           "sons may keep hair": "both_hair"}
#: Copies of B' in a genotype.
GENOTYPES = {"BB": 0, "BB'": 1, "B'B'": 2}


def solve(case='carrier mother', parts=('both_hair', 'father_bald', 'mother_bald', 'both_bald')):
    return "ABCD"[parts.index(PICTURE[case])]


def bald(copies, man):
    return copies >= (1 if man else 2)


def families(part):
    """Every pair of genotypes the couple can have, with the B' counts of their children."""
    father, mother = COUPLES[part]
    for f, m in product(GENOTYPES.values(), repeat=2):
        if bald(f, True) == father and bald(m, False) == mother:
            gametes = [sorted({n // 2, (n + 1) // 2}) for n in (f, m)]
            yield f, m, {a + b for a, b in product(*gametes)}


def check(case="carrier mother", parts=('both_hair', 'father_bald', 'mother_bald', 'both_bald')):
    def fits(part):
        homes = list(families(part))
        daughter = any(bald(k, False) for *_, kids in homes for k in kids)
        every_son = all(bald(k, True) for *_, kids in homes for k in kids)
        if case == "carrier mother":
            return daughter and {m for _, m, kids in homes if any(bald(k, False) for k in kids)} == {1}
        return {"all sons, no daughter": (True, False), "all sons, maybe daughters": (True, True),
                "sons may keep hair": (False, False)}[case] == (every_son, daughter)
    found = [mark for mark, part in zip("ABCD", parts) if fits(part)]
    return found[0] if len(found) == 1 else None


def paper():
    """The couples that can have a bald daughter, and the mothers' copies of B' in them."""
    homes = [(part, m) for part in COUPLES for _, m, kids in families(part) if any(bald(k, False) for k in kids)]
    return {part for part, _ in homes}, {m for _, m in homes}


PARAMS = {"case": 'carrier mother', "parts": ('both_hair', 'father_bald', 'mother_bald', 'both_bald')}
VARIANTS = [{"case": c, "parts": ('mother_bald', 'both_hair', 'both_bald', 'father_bald')} for c in PICTURE if c != 'carrier mother']
ANSWER = solve(**PARAMS)
