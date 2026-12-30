"""Q8: hydra, onion root and cheek cells all have a nuclear membrane and organelles (ง)."""

PICTURE = {
    'animal': 'cheek',
    'none': 'virus',
    'simple': 'bacterium',
    'plant': 'onion',
}
# kind: (is a cell, has a nucleus, has a wall)
FACTS = {
    'virus': (False, False, False),
    'bacterium': (True, False, True),
    'onion': (True, True, True),
    'cheek': (True, True, False),
}
WANTED = {
    'animal': lambda f: f == (True, True, False),
    'none': lambda f: not f[0],
    'simple': lambda f: f[0] and not f[1],
    'plant': lambda f: all(f),
}


def solve(case='animal', parts=('virus', 'bacterium', 'onion', 'cheek')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='animal', parts=('virus', 'bacterium', 'onion', 'cheek')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on a virus, a bacterium, hydra, onion root and cheek cells."""
    things = {"virus": FACTS["virus"], "bacterium": FACTS["bacterium"], "hydra": FACTS["cheek"], "onion": FACTS["onion"], "cheek": FACTS["cheek"]}
    wall = {"bacterium": "peptidoglycan", "onion": "cellulose"}
    every_cell = all(cell for cell, _, _ in things.values())
    claims = {"ก": every_cell, "ข": wall["bacterium"] == wall["onion"], "ค": every_cell, "ง": all(things[x][1] for x in ("hydra", "onion", "cheek"))}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'animal', "parts": ('virus', 'bacterium', 'onion', 'cheek')}
VARIANTS = [{"case": c, "parts": ('onion', 'virus', 'cheek', 'bacterium')} for c in PICTURE if c != 'animal']
ANSWER = solve(**PARAMS)
