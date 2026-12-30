"""Q87: a red and a white camellia with pink young show incomplete dominance (ก)."""

PICTURE = {
    'blend': 'blend',
    'cover': 'cover',
    'patch': 'patch',
    'team': 'team',
}
# cross: (one parent, the other, their young)
FACTS = {
    'blend': ('red', 'white', 'pink'),
    'cover': ('red', 'white', 'red'),
    'patch': ('red', 'white', 'red and white patches'),
    'team': ('white', 'white', 'purple'),
}
WANTED = {
    'blend': lambda f: f[2] == "pink",
    'cover': lambda f: f[2] in f[:2],
    'patch': lambda f: "patches" in f[2],
    'team': lambda f: f[0] == f[1],
}


def solve(case='blend', parts=('blend', 'cover', 'patch', 'team')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='blend', parts=('blend', 'cover', 'patch', 'team')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The cross whose young are halfway between the parents."""
    crosses = {"ก": ("red", "white", "pink"), "ข": ("black", "orange", "black and orange patches"), "ค": ("red", "white", "white with red spots"), "ง": ("diamond, solid", "ring, clear", "diamond, clear")}
    return [mark for mark, cross in crosses.items() if cross == FACTS["blend"]]


PARAMS = {"case": 'blend', "parts": ('blend', 'cover', 'patch', 'team')}
VARIANTS = [{"case": c, "parts": ('patch', 'blend', 'team', 'cover')} for c in PICTURE if c != 'blend']
ANSWER = solve(**PARAMS)
