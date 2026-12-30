"""Q71: only a community, with many kinds, has species diversity (ค)."""

PICTURE = {
    'kinds': 'kinds',
    'ages': 'ages',
    'births': 'births',
    'places': 'places',
}
# field note: (level of life it describes, what is counted)
FACTS = {
    'kinds': ('community', 'how many of each kind'),
    'ages': ('population', 'one kind sorted by age'),
    'births': ('population', 'births and deaths of one kind'),
    'places': ('population', 'where one kind stands'),
}
WANTED = {
    'kinds': lambda f: f[0] == "community",
    'ages': lambda f: "age" in f[1],
    'births': lambda f: "births" in f[1],
    'places': lambda f: "where" in f[1],
}


def solve(case='kinds', parts=('kinds', 'ages', 'births', 'places')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='kinds', parts=('kinds', 'ages', 'births', 'places')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The property that needs more than one kind of living thing."""
    options = {"ก": "births", "ข": "ages", "ค": "kinds", "ง": "places"}
    return [mark for mark, note in options.items() if FACTS[note][0] == "community"]


PARAMS = {"case": 'kinds', "parts": ('kinds', 'ages', 'births', 'places')}
VARIANTS = [{"case": c, "parts": ('births', 'kinds', 'places', 'ages')} for c in PICTURE if c != 'kinds']
ANSWER = solve(**PARAMS)
