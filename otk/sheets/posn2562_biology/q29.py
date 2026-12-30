"""Q29: when water leaves the guard cells their pressure falls and the pore shuts (ค is false)."""

PICTURE = {
    'raised': 'raised',
    'hairy': 'hairy',
    'level': 'level',
    'sunken': 'sunken',
}
# leaf: (height of the pore against the leaf's face, hairs over it)
FACTS = {
    'raised': (1, False),
    'level': (0, False),
    'sunken': (-1, False),
    'hairy': (-1, True),
}
WANTED = {
    'raised': lambda f: still_air(*f) == 0,
    'hairy': lambda f: still_air(*f) == 3,
    'level': lambda f: f[0] == 0,
    'sunken': lambda f: f == (-1, False),
}


def solve(case='raised', parts=('raised', 'level', 'sunken', 'hairy')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='raised', parts=('raised', 'level', 'sunken', 'hairy')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def still_air(height, hairs):
    """How thick the damp still air over the pore is, in steps."""
    return (1 - height) + (1 if hairs else 0)


def paper():
    """Test the claims on guard cells and pores."""
    def pore(water_moves_in):
        return "open" if water_moves_in else "shut"
    claims = {"ก": pore(False) == "shut", "ข": pore(True) == "open", "ค": pore(False) == "open", "ง": still_air(*FACTS["raised"]) < still_air(*FACTS["level"])}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'raised', "parts": ('raised', 'level', 'sunken', 'hairy')}
VARIANTS = [{"case": c, "parts": ('sunken', 'raised', 'hairy', 'level')} for c in PICTURE if c != 'raised']
ANSWER = solve(**PARAMS)
