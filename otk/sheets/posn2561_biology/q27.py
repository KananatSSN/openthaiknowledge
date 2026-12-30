"""Q27: a root from the pericycle branches off a root that grew from the radicle (ข)."""

PICTURE = {
    'side': 'side',
    'prop': 'prop',
    'bundle': 'bundle',
    'hair': 'hair',
}
# structure: where it grew from
FACTS = {
    'side': 'pericycle of an older root',
    'prop': 'node of the stem',
    'bundle': 'base of the stem',
    'hair': 'skin cell of the root',
}
WANTED = {
    'side': lambda f: "pericycle" in f,
    'prop': lambda f: "node" in f,
    'bundle': lambda f: "base" in f,
    'hair': lambda f: "skin cell" in f,
}


def solve(case='side', parts=('side', 'prop', 'bundle', 'hair')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='side', parts=('side', 'prop', 'bundle', 'hair')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about a root that starts in the pericycle."""
    start = FACTS["side"]
    claims = {"ก": False,  # side roots start behind the zone of elongation
              "ข": "older root" in start, "ค": start == FACTS["bundle"], "ง": "node" in start}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'side', "parts": ('side', 'prop', 'bundle', 'hair')}
VARIANTS = [{"case": c, "parts": ('bundle', 'side', 'hair', 'prop')} for c in PICTURE if c != 'side']
ANSWER = solve(**PARAMS)
