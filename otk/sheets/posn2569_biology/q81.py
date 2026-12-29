"""Q81: a ventral nerve cord and segmental ganglia are found in arthropods, but echinoderms have a nerve ring and radial
nerves, so ก is the wrong statement."""

PICTURE = {
    'ganglion': 'ganglion',
    'cord': 'nerve_cord',
    'brain': 'brain',
    'leg': 'leg_nerve',
}
# part: (where, how many)
FACTS = {
    'brain': ('head', 1),
    'nerve_cord': ('along the underside', 1),
    'ganglion': ('one in each segment', 6),
    'leg_nerve': ('leg', 6),
}
WANTED = {
    'ganglion': lambda f: "segment" in f[0],
    'cord': lambda f: "underside" in f[0],
    'brain': lambda f: f[0] == "head",
    'leg': lambda f: f[0] == "leg",
}


def solve(case='ganglion', parts=('brain', 'nerve_cord', 'ganglion', 'leg_nerve')):
    return parts.index(PICTURE[case]) + 1


def check(case='ganglion', parts=('brain', 'nerve_cord', 'ganglion', 'leg_nerve')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ganglion', "parts": ('brain', 'nerve_cord', 'ganglion', 'leg_nerve')}
VARIANTS = [{"case": c, "parts": ('ganglion', 'brain', 'leg_nerve', 'nerve_cord')} for c in PICTURE if c != 'ganglion']
ANSWER = solve(**PARAMS)
