"""Q85: DNA's sugar is deoxyribose, not ribose (ข)."""

PICTURE = {
    'sugar': 'sugar',
    'phosphate': 'phosphate',
    'purine': 'two_ring',
    'pyrimidine': 'one_ring',
}
# part: what it is
FACTS = {
    'sugar': 'deoxyribose, joins the phosphate and the base',
    'phosphate': 'links one sugar to the next',
    'two_ring': 'base with two rings, A or G',
    'one_ring': 'base with one ring, T or C',
}
WANTED = {
    'sugar': lambda f: "deoxyribose" in f,
    'phosphate': lambda f: "next" in f,
    'purine': lambda f: "two rings" in f,
    'pyrimidine': lambda f: "one ring" in f,
}


def solve(case='sugar', parts=('sugar', 'phosphate', 'two_ring', 'one_ring')):
    return parts.index(PICTURE[case]) + 1


def check(case='sugar', parts=('sugar', 'phosphate', 'two_ring', 'one_ring')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about DNA."""
    rings = {"two" if "two rings" in what else "one" for what in FACTS.values() if "ring" in what}
    claims = {"ก": True, "ข": FACTS["sugar"].startswith("ribose"), "ค": len(rings) == 2, "ง": True}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'sugar', "parts": ('sugar', 'phosphate', 'two_ring', 'one_ring')}
VARIANTS = [{"case": c, "parts": ('two_ring', 'sugar', 'one_ring', 'phosphate')} for c in PICTURE if c != 'sugar']
ANSWER = solve(**PARAMS)
