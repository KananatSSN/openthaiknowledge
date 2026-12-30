"""Q46: roundworms (Nematoda) have a false body space (ค)."""

PICTURE = {
    'false': 'half',
    'true': 'full',
    'none': 'packed',
    'two': 'two',
}
# body: what fills the space between the gut and the body wall
FACTS = {
    'half': 'space lined by muscle on the outer side only',
    'full': 'space lined by muscle all round',
    'packed': 'packed with cells, no space',
    'two': 'jelly between two layers of cells',
}
WANTED = {
    'false': lambda f: "outer side only" in f,
    'true': lambda f: "all round" in f,
    'none': lambda f: "packed" in f,
    'two': lambda f: "two layers" in f,
}


def solve(case='false', parts=('half', 'full', 'packed', 'two')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='false', parts=('half', 'full', 'packed', 'two')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The phylum with a false body space."""
    body = {"ก": "full", "ข": "full", "ค": "half", "ง": "full"}  # annelids, echinoderms, nematodes, molluscs
    return [mark for mark, kind in body.items() if "outer side only" in FACTS[kind]]


PARAMS = {"case": 'false', "parts": ('half', 'full', 'packed', 'two')}
VARIANTS = [{"case": c, "parts": ('packed', 'half', 'two', 'full')} for c in PICTURE if c != 'false']
ANSWER = solve(**PARAMS)
