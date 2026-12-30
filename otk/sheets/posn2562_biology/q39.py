"""Q39: only the phage must live inside a cell (ก)."""

PICTURE = {
    'virus': 'virus',
    'free': 'free',
    'eaten': 'eaten',
    'dead': 'dead',
}
# germ: grew in (broth alone, broth with living cells)
FACTS = {
    'virus': (False, True),
    'free': (True, True),
    'dead': (False, False),
    'eaten': (True, False),
}
WANTED = {
    'virus': lambda f: f == (False, True),
    'free': lambda f: all(f),
    'eaten': lambda f: f == (True, False),
    'dead': lambda f: not any(f),
}


def solve(case='virus', parts=('virus', 'free', 'dead', 'eaten')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='virus', parts=('virus', 'free', 'dead', 'eaten')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """An obligate parasite of cells grows with them and never without."""
    grows = {"ก": FACTS["virus"], "ข": FACTS["free"], "ค": FACTS["free"], "ง": FACTS["free"]}
    return [mark for mark, (alone, with_cells) in grows.items() if with_cells and not alone]


PARAMS = {"case": 'virus', "parts": ('virus', 'free', 'dead', 'eaten')}
VARIANTS = [{"case": c, "parts": ('dead', 'virus', 'eaten', 'free')} for c in PICTURE if c != 'virus']
ANSWER = solve(**PARAMS)
