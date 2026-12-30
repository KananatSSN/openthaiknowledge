"""Q70: a detritus chain starts with fallen leaves eaten by an earthworm (ค)."""

PICTURE = {
    'detritus': 'litter',
    'land': 'grass',
    'water': 'water',
    'parasite': 'host',
}
# chain: (first link, kind)
FACTS = {
    'litter': ('dead leaves', 'detritus'),
    'grass': ('living grass', 'grazing on land'),
    'water': ('living algae', 'grazing in water'),
    'host': ('living animal', 'parasite'),
}
WANTED = {
    'detritus': lambda f: f[0].startswith("dead"),
    'land': lambda f: "land" in f[1],
    'water': lambda f: "water" in f[1],
    'parasite': lambda f: "animal" in f[0],
}


def solve(case='detritus', parts=('litter', 'grass', 'water', 'host')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='detritus', parts=('litter', 'grass', 'water', 'host')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The chain whose second link eats dead matter."""
    eats_dead = {"earthworm": True, "cow": False, "grasshopper": False, "zooplankton": False}
    options = {"ก": "cow", "ข": "grasshopper", "ค": "earthworm", "ง": "zooplankton"}
    assert FACTS["litter"][1] == "detritus"
    return [mark for mark, second in options.items() if eats_dead[second]]


PARAMS = {"case": 'detritus', "parts": ('litter', 'grass', 'water', 'host')}
VARIANTS = [{"case": c, "parts": ('water', 'litter', 'host', 'grass')} for c in PICTURE if c != 'detritus']
ANSWER = solve(**PARAMS)
