"""Q50: a monocot root has its pipes in a ring, not scattered (ค)."""

PICTURE = {
    'ring': 'ring',
    'scatter': 'scatter',
    'star': 'star',
    'circle': 'circle',
}
# slice: (organ, seed leaves, how the pipes lie)
FACTS = {
    'ring': ('stem', 2, 'bundles in one ring'),
    'scatter': ('stem', 1, 'bundles scattered'),
    'star': ('root', 2, 'star in the middle'),
    'circle': ('root', 1, 'many pipes round a pith'),
}
WANTED = {
    'ring': lambda f: "one ring" in f[2],
    'scatter': lambda f: "scattered" in f[2],
    'star': lambda f: "star" in f[2],
    'circle': lambda f: f[:2] == ("root", 1),
}


def solve(case='ring', parts=('ring', 'scatter', 'star', 'circle')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ring', parts=('ring', 'scatter', 'star', 'circle')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about the parts of flowering plants."""
    claims = {"ก": True, "ข": "one ring" in FACTS["ring"][2], "ค": "scattered" in FACTS["circle"][2], "ง": True}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'ring', "parts": ('ring', 'scatter', 'star', 'circle')}
VARIANTS = [{"case": c, "parts": ('star', 'ring', 'circle', 'scatter')} for c in PICTURE if c != 'ring']
ANSWER = solve(**PARAMS)
