"""Q53: the endodermis belongs to the cortex, not to the stele, so ค is the false claim."""

PICTURE = {
    'outside': 'endodermis',
    'branch': 'pericycle',
    'water': 'xylem',
    'food': 'phloem',
}
# part: where it lies
FACTS = {
    'endodermis': 'last ring of the cortex',
    'pericycle': 'first ring of the stele',
    'xylem': 'star that carries water',
    'phloem': 'lies between the arms',
}
WANTED = {
    'outside': lambda f: "cortex" in f,
    'branch': lambda f: "first ring" in f,
    'water': lambda f: "water" in f,
    'food': lambda f: "between" in f,
}


def solve(case='outside', parts=('endodermis', 'pericycle', 'xylem', 'phloem')):
    return parts.index(PICTURE[case]) + 1


def check(case='outside', parts=('endodermis', 'pericycle', 'xylem', 'phloem')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'outside', "parts": ('endodermis', 'pericycle', 'xylem', 'phloem')}
VARIANTS = [{"case": c, "parts": ('xylem', 'endodermis', 'phloem', 'pericycle')} for c in PICTURE if c != 'outside']
ANSWER = solve(**PARAMS)
