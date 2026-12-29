"""Q15: blue with iodine only means starch, and the pancreas makes an enzyme for it (ค)."""

PICTURE = {
    'rice': 'starch',
    'egg': 'protein',
    'oil': 'fat',
    'none': 'water',
}
# food: (iodine turns blue-black, biuret turns violet, clear spot on paper)
FACTS = {
    'starch': (True, False, False),
    'protein': (False, True, False),
    'fat': (False, False, True),
    'water': (False, False, False),
}
WANTED = {
    'rice': lambda f: f[0] and not f[1],
    'egg': lambda f: f[1],
    'oil': lambda f: f[2],
    'none': lambda f: not any(f),
}


def solve(case='rice', parts=('starch', 'protein', 'fat', 'water')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rice', parts=('starch', 'protein', 'fat', 'water')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rice', "parts": ('starch', 'protein', 'fat', 'water')}
VARIANTS = [{"case": c, "parts": ('fat', 'starch', 'water', 'protein')} for c in PICTURE if c != 'rice']
ANSWER = solve(**PARAMS)
