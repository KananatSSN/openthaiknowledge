"""Q30: disabled viruses are the usual vectors for carrying genes into human cells (ข)."""

PICTURE = {
    'therapy': 'virus',
    'clone': 'plasmid',
    'plant': 'crown_gall',
    'fat': 'liposome',
}
# carrier: (what it is, cells it is mostly used for)
FACTS = {
    'virus': ('virus', 'human'),
    'plasmid': ('bare DNA', 'bacteria'),
    'crown_gall': ('bacterium', 'plant'),
    'liposome': ('lipid', 'human'),
}
WANTED = {
    'therapy': lambda f: f[0] == "virus",
    'clone': lambda f: f[1] == "bacteria",
    'plant': lambda f: f[1] == "plant",
    'fat': lambda f: f[0] == "lipid",
}


def solve(case='therapy', parts=('virus', 'plasmid', 'crown_gall', 'liposome')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='therapy', parts=('virus', 'plasmid', 'crown_gall', 'liposome')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'therapy', "parts": ('virus', 'plasmid', 'crown_gall', 'liposome')}
VARIANTS = [{"case": c, "parts": ('crown_gall', 'virus', 'liposome', 'plasmid')} for c in PICTURE if c != 'therapy']
ANSWER = solve(**PARAMS)
