"""Q95: in a closed pouch each sperm is far more likely to meet an egg and no rival male can add his own (ข)."""

PICTURE = {
    'pouch': 'seahorse',
    'open': 'open_water',
    'inside': 'internal',
    'nest': 'nest',
}
# animal: (where, closed off from the water?, sperm needed for each egg)
FACTS = {
    'seahorse': ("father's pouch", True, 'few'),
    'open_water': ('open water', False, 'most'),
    'nest': ('nest on the bottom', False, 'many'),
    'internal': ("mother's body", True, 'many'),
}
WANTED = {
    'pouch': lambda f: "father" in f[0],
    'open': lambda f: f[2] == "most",
    'inside': lambda f: "mother" in f[0],
    'nest': lambda f: "nest" in f[0],
}


def solve(case='pouch', parts=('seahorse', 'open_water', 'nest', 'internal')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pouch', parts=('seahorse', 'open_water', 'nest', 'internal')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pouch', "parts": ('seahorse', 'open_water', 'nest', 'internal')}
VARIANTS = [{"case": c, "parts": ('nest', 'seahorse', 'internal', 'open_water')} for c in PICTURE if c != 'pouch']
ANSWER = solve(**PARAMS)
