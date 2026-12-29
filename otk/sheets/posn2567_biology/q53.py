"""Q53: phelloderm comes from the cork cambium of old stems and roots, not from leaves (ก)."""

PICTURE = {
    'absent': 'phelloderm',
    'green': 'parenchyma',
    'vein': 'collenchyma',
    'cover': 'epidermis',
}
# tissue: (found in ordinary leaves, its work)
FACTS = {
    'phelloderm': (False, 'inner bark'),
    'epidermis': (True, 'covers'),
    'parenchyma': (True, 'photosynthesis'),
    'collenchyma': (True, 'support'),
}
WANTED = {
    'absent': lambda f: not f[0],
    'green': lambda f: f[1] == "photosynthesis",
    'vein': lambda f: f[1] == "support",
    'cover': lambda f: f[1] == "covers",
}


def solve(case='absent', parts=('phelloderm', 'epidermis', 'parenchyma', 'collenchyma')):
    return parts.index(PICTURE[case]) + 1


def check(case='absent', parts=('phelloderm', 'epidermis', 'parenchyma', 'collenchyma')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'absent', "parts": ('phelloderm', 'epidermis', 'parenchyma', 'collenchyma')}
VARIANTS = [{"case": c, "parts": ('parenchyma', 'phelloderm', 'collenchyma', 'epidermis')} for c in PICTURE if c != 'absent']
ANSWER = solve(**PARAMS)
