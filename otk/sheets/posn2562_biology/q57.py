"""Q57: CAM plants open their pores at night, not by day (ง is false)."""

PICTURE = {
    'cam': 'cam',
    'c4': 'c4',
    'c3': 'c3',
    'dry': 'dry',
}
# plant: (open by day, open by night, carbons of the first product)
FACTS = {
    'c3': (True, False, 3),
    'c4': (True, False, 4),
    'cam': (False, True, 4),
    'dry': (False, False, None),
}
WANTED = {
    'cam': lambda f: f[1],
    'c4': lambda f: f[0] and f[2] == 4,
    'c3': lambda f: f[2] == 3,
    'dry': lambda f: not f[0] and not f[1],
}


def solve(case='cam', parts=('c3', 'c4', 'cam', 'dry')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cam', parts=('c3', 'c4', 'cam', 'dry')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about C4 and CAM plants."""
    claims = {"ก": True, "ข": True, "ค": True, "ง": FACTS["cam"][0]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'cam', "parts": ('c3', 'c4', 'cam', 'dry')}
VARIANTS = [{"case": c, "parts": ('cam', 'c3', 'dry', 'c4')} for c in PICTURE if c != 'cam']
ANSWER = solve(**PARAMS)
