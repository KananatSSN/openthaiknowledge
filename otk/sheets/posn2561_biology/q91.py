"""Q91: Darwin could not say how heritable variation arises (ข)."""

PICTURE = {
    'unknown': 'slip',
    'crowd': 'crowd',
    'reach': 'reach',
    'kept': 'kept',
}
# step: (what is drawn, could Darwin explain it?)
FACTS = {
    'crowd': ('many young are born and few live', True),
    'reach': ('long necks reach the leaves', True),
    'kept': ('long necks become common', True),
    'slip': ('a changed DNA letter makes a new form', False),
}
WANTED = {
    'unknown': lambda f: not f[1],
    'crowd': lambda f: "few live" in f[0],
    'reach': lambda f: "leaves" in f[0],
    'kept': lambda f: "common" in f[0],
}


def solve(case='unknown', parts=('crowd', 'reach', 'kept', 'slip')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='unknown', parts=('crowd', 'reach', 'kept', 'slip')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What Darwin could not explain."""
    options = {"ก": "reach", "ข": "slip", "ค": "crowd", "ง": "kept"}
    return [mark for mark, step in options.items() if not FACTS[step][1]]


PARAMS = {"case": 'unknown', "parts": ('crowd', 'reach', 'kept', 'slip')}
VARIANTS = [{"case": c, "parts": ('kept', 'crowd', 'slip', 'reach')} for c in PICTURE if c != 'unknown']
ANSWER = solve(**PARAMS)
