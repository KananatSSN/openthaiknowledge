"""Q56: adult amphibians breathe with lungs and skin, not gills (ก is wrong)."""

PICTURE = {
    'adult': 'frog',
    'young': 'tadpole',
    'tubes': 'grasshopper',
    'skin': 'earthworm',
}
# animal: (organ, blood carries the oxygen)
FACTS = {
    'frog': ('lungs', True),
    'tadpole': ('gills', True),
    'grasshopper': ('tracheae', False),
    'earthworm': ('skin', True),
}
WANTED = {
    'adult': lambda f: f[0] == "lungs",
    'young': lambda f: f[0] == "gills",
    'tubes': lambda f: not f[1],
    'skin': lambda f: f[0] == "skin",
}


def solve(case='adult', parts=('frog', 'tadpole', 'grasshopper', 'earthworm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='adult', parts=('frog', 'tadpole', 'grasshopper', 'earthworm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'adult', "parts": ('frog', 'tadpole', 'grasshopper', 'earthworm')}
VARIANTS = [{"case": c, "parts": ('grasshopper', 'frog', 'earthworm', 'tadpole')} for c in PICTURE if c != 'adult']
ANSWER = solve(**PARAMS)
