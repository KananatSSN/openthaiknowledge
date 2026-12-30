"""Q55: a tendril winds because of touch, not light (ข)."""

PICTURE = {
    'wind': 'tendril',
    'snap': 'trap',
    'light': 'window',
    'down': 'root',
}
# movement: (plant, what sets it off)
FACTS = {
    'tendril': ('passion flower', 'touch'),
    'trap': ('Venus flytrap', 'touch'),
    'window': ('seedling', 'light'),
    'root': ('seedling on its side', 'gravity'),
}
WANTED = {
    'wind': lambda f: f[0] == "passion flower",
    'snap': lambda f: "trap" in f[0],
    'light': lambda f: f[1] == "light",
    'down': lambda f: f[1] == "gravity",
}


def solve(case='wind', parts=('tendril', 'trap', 'window', 'root')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='wind', parts=('tendril', 'trap', 'window', 'root')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about how plants respond."""
    claims = {"ก": True, "ข": FACTS["tendril"][1] == "light", "ค": FACTS["trap"][1] == "touch", "ง": True}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'wind', "parts": ('tendril', 'trap', 'window', 'root')}
VARIANTS = [{"case": c, "parts": ('window', 'tendril', 'root', 'trap')} for c in PICTURE if c != 'wind']
ANSWER = solve(**PARAMS)
