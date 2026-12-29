"""Q55: leaves that stay under water can lack guard cells, so ก is the false claim."""

PICTURE = {
    'pair': 'guard',
    'tall': 'palisade',
    'loose': 'spongy',
    'red': 'vein',
}
# part: what it is
FACTS = {
    'palisade': 'tall green cells in a row',
    'spongy': 'loose cells with air',
    'vein': 'thick walls that stain red',
    'guard': 'green pair in the skin',
}
WANTED = {
    'pair': lambda f: "pair" in f,
    'tall': lambda f: "tall" in f,
    'loose': lambda f: "loose" in f,
    'red': lambda f: "red" in f,
}


def solve(case='pair', parts=('palisade', 'spongy', 'vein', 'guard')):
    return parts.index(PICTURE[case]) + 1


def check(case='pair', parts=('palisade', 'spongy', 'vein', 'guard')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pair', "parts": ('palisade', 'spongy', 'vein', 'guard')}
VARIANTS = [{"case": c, "parts": ('vein', 'palisade', 'guard', 'spongy')} for c in PICTURE if c != 'pair']
ANSWER = solve(**PARAMS)
