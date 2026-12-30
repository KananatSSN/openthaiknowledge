"""Q11: father to son and through a healthy daughter: a man-only autosomal trait (ง)."""

from itertools import product

PICTURE = {
    'limited': 'limited',
    'y': 'y',
    'x': 'x',
    'both': 'both',
}
# family: the numbers of the people who have the disease (2 is the grandfather)
FACTS = {
    'limited': (2, 5, 9, 11),
    'y': (2, 5, 11),
    'x': (2, 9),
    'both': (2, 4, 5, 8, 10),
}
WANTED = {
    'limited': lambda f: fits(f) == {"limited"},
    'y': lambda f: fits(f) >= {"y"},
    'x': lambda f: fits(f) >= {"x"},
    'both': lambda f: fits(f) == {"dominant"},
}


def solve(case='limited', parts=('limited', 'y', 'x', 'both')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='limited', parts=('limited', 'y', 'x', 'both')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


MEN = {2, 3, 5, 7, 9, 11}
KIDS = ((1, 2, (4, 5)), (3, 4, (7, 8, 9)), (5, 6, (10, 11)))


def fits(sick):
    """Ways of passing on that can give this family, found by trying every genotype.

    A genotype is the pair (from mother, from father); 1 is the disease allele, None an empty place.
    """
    def founders(way, man):
        if way == "y":
            return [(None, 0), (None, 1)] if man else [(None, None)]
        if way == "x" and man:
            return [(0, None), (1, None)]
        return [(0, 0), (0, 1), (1, 1)]

    def child(way, mother, father, man):
        if way == "y":
            return {(None, father[1])} if man else {(None, None)}
        if way == "x":
            return {(m, None) for m in mother} if man else {(m, father[0]) for m in mother}
        return {(m, p) for m in mother for p in father}

    def shows(way, genes, man):
        held = [g for g in genes if g is not None]
        return bool(held) and (all(held) if way == "x" else any(held)) and (man or way != "limited")

    def works(way, genes):
        """Fill in the couples one after another."""
        if len(genes) == 11:
            return True
        mum_dad, kids = next(((c[:2]), c[2]) for c in KIDS if c[2][0] not in genes)
        for who in mum_dad:
            if who not in genes:
                return any(works(way, {**genes, who: g}) for g in founders(way, who in MEN) if shows(way, g, who in MEN) == (who in sick))
        mother, father = sorted(mum_dad, key=lambda who: who in MEN)
        choices = [[g for g in child(way, genes[mother], genes[father], kid in MEN) if shows(way, g, kid in MEN) == (kid in sick)] for kid in kids]
        return all(choices) and any(works(way, {**genes, **dict(zip(kids, pick))}) for pick in product(*choices))
    clean = {"y": (None, None)}
    return {way for way in ("limited", "y", "x", "dominant") if works(way, {1: clean.get(way, (0, 0))})}


def paper():
    """The paper's family matches the man-only autosomal pattern and no other."""
    way = fits(FACTS["limited"])
    return [mark for mark, claim in {"ก": "x", "ข": "y", "ง": "limited"}.items() if way == {claim}]


PARAMS = {"case": 'limited', "parts": ('limited', 'y', 'x', 'both')}
VARIANTS = [{"case": c, "parts": ('x', 'limited', 'both', 'y')} for c in PICTURE if c != 'limited']
ANSWER = solve(**PARAMS)
