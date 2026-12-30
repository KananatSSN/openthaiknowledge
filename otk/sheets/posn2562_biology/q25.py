"""Q25: a conifer's embryo feeds on the female gametophyte, not on an endosperm (ง is false)."""

PICTURE = {
    'pine': 'pine',
    'grain': 'grain',
    'bean': 'bean',
    'fern': 'fern',
}
# plant: (food store, chromosome sets in it)
FACTS = {
    'pine': ('female gametophyte', 1),
    'grain': ('endosperm', 3),
    'bean': ('seed leaves', 2),
    'fern': ('green heart-shaped plant', 1),
}
WANTED = {
    'pine': lambda f: "female" in f[0],
    'grain': lambda f: f[1] == 3,
    'bean': lambda f: "leaves" in f[0],
    'fern': lambda f: "heart" in f[0],
}


def solve(case='pine', parts=('pine', 'grain', 'bean', 'fern')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pine', parts=('pine', 'grain', 'bean', 'fern')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on plants with seeds."""
    sets = {"megaspore": 1, "female gametophyte": 1, "seed coat": 2}
    claims = {"ก": True, "ข": tuple(sets.values()) == (1, 1, 2), "ค": True, "ง": FACTS["pine"][0] == "endosperm"}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'pine', "parts": ('pine', 'grain', 'bean', 'fern')}
VARIANTS = [{"case": c, "parts": ('bean', 'pine', 'fern', 'grain')} for c in PICTURE if c != 'pine']
ANSWER = solve(**PARAMS)
