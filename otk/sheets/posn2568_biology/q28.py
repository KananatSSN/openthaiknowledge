"""Q28: the type II restriction enzymes used in cloning need Mg2+ but not ATP (ข is the property they lack)."""

PICTURE = {
    'sticky5': 'five_end',
    'flat': 'blunt',
    'sticky3': 'three_end',
    'one': 'nick',
}
# cut: (site 5' to 3', top strand cut after, bottom strand cut after); None is uncut
FACTS = {
    'five_end': ('GAATTC', 1, 5),
    'blunt': ('CCCGGG', 3, 3),
    'three_end': ('CTGCAG', 5, 1),
    'nick': ('GAATTC', 1, None),
}
WANTED = {
    'sticky5': lambda f: f[2] is not None and f[1] < f[2],
    'flat': lambda f: f[1] == f[2],
    'sticky3': lambda f: f[2] is not None and f[1] > f[2],
    'one': lambda f: f[2] is None,
}


def solve(case='sticky5', parts=('five_end', 'blunt', 'three_end', 'nick')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sticky5', parts=('five_end', 'blunt', 'three_end', 'nick')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sticky5', "parts": ('five_end', 'blunt', 'three_end', 'nick')}
VARIANTS = [{"case": c, "parts": ('three_end', 'five_end', 'nick', 'blunt')} for c in PICTURE if c != 'sticky5']
ANSWER = solve(**PARAMS)
