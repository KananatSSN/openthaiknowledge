"""Q62: waterside plants lose water fastest in strong sun and wind (ข)."""

PICTURE = {
    'most': 'gale',
    'damp': 'still',
    'night': 'night',
    'drops': 'drops',
}
# leaf: (sky, pore, how the water leaves, grams lost in an hour)
FACTS = {
    'gale': ('sun and wind', 'open', 'vapour', 9),
    'still': ('sun, damp still air', 'open', 'vapour', 3),
    'night': ('night', 'shut', 'vapour', 0.2),
    'drops': ('damp dawn', 'shut', 'drops', 0.5),
}
WANTED = {
    'most': lambda f: f[3] > 5,
    'damp': lambda f: "damp still" in f[0],
    'night': lambda f: f[0] == "night",
    'drops': lambda f: f[2] == "drops",
}


def solve(case='most', parts=('gale', 'still', 'night', 'drops')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('gale', 'still', 'night', 'drops')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true claim about water loss."""
    dark = FACTS["night"][3] > 0
    windy_wins = max(FACTS, key=lambda name: FACTS[name][3]) == "gale"
    claims = {"ก": not dark, "ข": windy_wins, "ค": False, "ง": False}  # drops also form by day in damp air; photosynthesis needs little water
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'most', "parts": ('gale', 'still', 'night', 'drops')}
VARIANTS = [{"case": c, "parts": ('night', 'gale', 'drops', 'still')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
