"""Q28: a mangrove such as Sonneratia has sunken pores, marked - (ก)."""

PICTURE = {
    'mangrove': 'sunk',
    'usual': 'level',
    'wet': 'raised',
    'pit': 'pit',
}
# leaf: (height of the pore against the skin, hairs over it?)
FACTS = {
    'level': (0, False),
    'raised': (1, False),
    'sunk': (-1, False),
    'pit': (-2, True),
}
WANTED = {
    'mangrove': lambda f: f[0] < 0 and not f[1],
    'usual': lambda f: f[0] == 0,
    'wet': lambda f: f[0] > 0,
    'pit': lambda f: f[1],
}


def solve(case='mangrove', parts=('level', 'raised', 'sunk', 'pit')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mangrove', parts=('level', 'raised', 'sunk', 'pit')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True pairs of plant and pore height."""
    sign = {name: "+" if height > 0 else "-" if height < 0 else "0" for name, (height, _) in FACTS.items()}
    dry = sign["sunk"]  # mangroves and cacti save water with sunken pores
    claims = {"ก": dry == "-", "ข": dry == "+", "ค": dry == "+", "ง": dry == "0"}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'mangrove', "parts": ('level', 'raised', 'sunk', 'pit')}
VARIANTS = [{"case": c, "parts": ('sunk', 'level', 'pit', 'raised')} for c in PICTURE if c != 'mangrove']
ANSWER = solve(**PARAMS)
