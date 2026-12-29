"""Q76: Rhizobium turns nitrogen gas into ammonia (ค)."""

PICTURE = {
    'nodule': 'fixing',
    'nitrate': 'nitrifying',
    'gas': 'denitrifying',
    'decay': 'rotting',
}
# step: (taken in, given out)
FACTS = {
    'fixing': ('N2', 'ammonia'),
    'nitrifying': ('ammonium', 'nitrate'),
    'denitrifying': ('nitrate', 'N2'),
    'rotting': ('dead matter', 'ammonium'),
}
WANTED = {
    'nodule': lambda f: f[0] == "N2",
    'nitrate': lambda f: f[1] == "nitrate",
    'gas': lambda f: f[1] == "N2",
    'decay': lambda f: f[0] == "dead matter",
}


def solve(case='nodule', parts=('fixing', 'nitrifying', 'denitrifying', 'rotting')):
    return parts.index(PICTURE[case]) + 1


def check(case='nodule', parts=('fixing', 'nitrifying', 'denitrifying', 'rotting')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'nodule', "parts": ('fixing', 'nitrifying', 'denitrifying', 'rotting')}
VARIANTS = [{"case": c, "parts": ('denitrifying', 'fixing', 'rotting', 'nitrifying')} for c in PICTURE if c != 'nodule']
ANSWER = solve(**PARAMS)
