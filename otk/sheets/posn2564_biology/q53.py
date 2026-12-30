"""Q53: a one-seed-leaf root has a pith ringed by many arms of xylem (ก)."""

PICTURE = {
    'mono_root': 'mono_root',
    'di_root': 'di_root',
    'mono_stem': 'mono_stem',
    'di_stem': 'di_stem',
}
# organ: (organ, seed leaves, middle, how the veins are set)
FACTS = {
    'mono_root': ('root', 1, 'pith', 'many arms in a ring'),
    'di_root': ('root', 2, 'xylem star', 'four arms'),
    'mono_stem': ('stem', 1, 'ground tissue', 'bundles scattered'),
    'di_stem': ('stem', 2, 'pith', 'bundles in one ring'),
}
WANTED = {
    'mono_root': lambda f: f[:2] == ("root", 1),
    'di_root': lambda f: f[:2] == ("root", 2),
    'mono_stem': lambda f: f[:2] == ("stem", 1),
    'di_stem': lambda f: f[:2] == ("stem", 2),
}


def solve(case='mono_root', parts=('mono_root', 'di_root', 'mono_stem', 'di_stem')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mono_root', parts=('mono_root', 'di_root', 'mono_stem', 'di_stem')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test each option against the organs of a plant with one seed leaf."""
    root, stem = FACTS["mono_root"], FACTS["mono_stem"]
    claims = {"ก": root[2] == "pith" and "many" in root[3], "ข": "one ring" in stem[3], "ค": "scattered" in root[3], "ง": stem[2] == "xylem star"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'mono_root', "parts": ('mono_root', 'di_root', 'mono_stem', 'di_stem')}
VARIANTS = [{"case": c, "parts": ('mono_stem', 'mono_root', 'di_stem', 'di_root')} for c in PICTURE if c != 'mono_root']
ANSWER = solve(**PARAMS)
