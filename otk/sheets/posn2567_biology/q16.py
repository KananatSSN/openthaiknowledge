"""Q16: insects have a proventriculus (ก)."""

PICTURE = {
    'teeth': 'proventriculus',
    'store': 'crop',
    'absorb': 'midgut',
    'waste': 'tubules',
}
# part: (what it does, digests food)
FACTS = {
    'crop': ('stores', False),
    'proventriculus': ('grinds', False),
    'midgut': ('digests and absorbs', True),
    'tubules': ('collects uric acid', False),
}
WANTED = {
    'teeth': lambda f: f[0] == "grinds",
    'store': lambda f: f[0] == "stores",
    'absorb': lambda f: f[1],
    'waste': lambda f: f[0] == "collects uric acid",
}


def solve(case='teeth', parts=('crop', 'proventriculus', 'midgut', 'tubules')):
    return parts.index(PICTURE[case]) + 1


def check(case='teeth', parts=('crop', 'proventriculus', 'midgut', 'tubules')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'teeth', "parts": ('crop', 'proventriculus', 'midgut', 'tubules')}
VARIANTS = [{"case": c, "parts": ('midgut', 'crop', 'tubules', 'proventriculus')} for c in PICTURE if c != 'teeth']
ANSWER = solve(**PARAMS)
