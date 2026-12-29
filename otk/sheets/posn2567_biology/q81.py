"""Q81: Mendel's genes come in two versions, not one (ค is not among his ideas)."""

PICTURE = {
    'forms': 'versions',
    'split': 'gamete',
    'both': 'pairs',
    'hide': 'masking',
}
# picture: the idea it shows
FACTS = {
    'versions': 'two forms of one gene',
    'pairs': 'two copies in a body cell',
    'gamete': 'one copy in a gamete',
    'masking': 'one form hides the other',
}
WANTED = {
    'forms': lambda f: "two forms" in f,
    'split': lambda f: "gamete" in f,
    'both': lambda f: "body cell" in f,
    'hide': lambda f: "hides" in f,
}


def solve(case='forms', parts=('versions', 'pairs', 'gamete', 'masking')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='forms', parts=('versions', 'pairs', 'gamete', 'masking')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'forms', "parts": ('versions', 'pairs', 'gamete', 'masking')}
VARIANTS = [{"case": c, "parts": ('gamete', 'versions', 'masking', 'pairs')} for c in PICTURE if c != 'forms']
ANSWER = solve(**PARAMS)
