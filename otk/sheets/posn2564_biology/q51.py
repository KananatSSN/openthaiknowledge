"""Q51: a plasmid is DNA that carries an inserted gene into a cell (ข)."""

PICTURE = {
    'carry': 'enter',
    'cut': 'cut',
    'seal': 'join',
    'select': 'grow',
}
# step: what happens
FACTS = {
    'cut': 'an enzyme opens the plasmid',
    'join': 'the new gene is sealed in',
    'enter': 'the plasmid enters a bacterium',
    'grow': 'cells with the plasmid grow on antibiotic',
}
WANTED = {
    'carry': lambda f: "enters" in f,
    'cut': lambda f: "opens" in f,
    'seal': lambda f: "sealed" in f,
    'select': lambda f: "antibiotic" in f,
}


def solve(case='carry', parts=('cut', 'join', 'enter', 'grow')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='carry', parts=('cut', 'join', 'enter', 'grow')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim tells why plasmids matter to biotechnology."""
    carries = "new gene" in FACTS["join"] and "enters" in FACTS["enter"]
    claims = {"ก": False, "ข": carries, "ค": False, "ง": False}       # no breathing, no disease, no copying in a cell's cytosol
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'carry', "parts": ('cut', 'join', 'enter', 'grow')}
VARIANTS = [{"case": c, "parts": ('enter', 'cut', 'grow', 'join')} for c in PICTURE if c != 'carry']
ANSWER = solve(**PARAMS)
