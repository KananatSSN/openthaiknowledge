"""Q74: every autotroph is a producer (ก); ค prints organic compounds where inorganic ones are meant."""

PICTURE = {
    'oxygen': 'leaf',
    'no_oxygen': 'purple',
    'chemo': 'vent',
    'eater': 'mushroom',
}
# living thing: (energy from, gives off oxygen)
FACTS = {
    'leaf': ('light', True),
    'purple': ('light', False),
    'vent': ('inorganic chemicals', False),
    'mushroom': ('dead matter', False),
}
WANTED = {
    'oxygen': lambda f: f[1],
    'no_oxygen': lambda f: f[0] == "light" and not f[1],
    'chemo': lambda f: "inorganic" in f[0],
    'eater': lambda f: "dead" in f[0],
}


def solve(case='oxygen', parts=('leaf', 'purple', 'vent', 'mushroom')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='oxygen', parts=('leaf', 'purple', 'vent', 'mushroom')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'oxygen', "parts": ('leaf', 'purple', 'vent', 'mushroom')}
VARIANTS = [{"case": c, "parts": ('vent', 'leaf', 'mushroom', 'purple')} for c in PICTURE if c != 'oxygen']
ANSWER = solve(**PARAMS)
