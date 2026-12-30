"""Q57: photosynthesis makes sugar and oxygen (ข)."""

PICTURE = {
    'carbon': 'gas_in',
    'oxygen': 'gas_out',
    'water': 'up',
    'sugar': 'down',
}
# arrow: (which way, what it is)
FACTS = {
    'gas_in': ('in', 'carbon dioxide'),
    'gas_out': ('out', 'oxygen'),
    'up': ('in', 'water'),
    'down': ('out', 'sugar'),
}
WANTED = {
    'carbon': lambda f: "carbon" in f[1],
    'oxygen': lambda f: f[1] == "oxygen",
    'water': lambda f: f[1] == "water",
    'sugar': lambda f: f[1] == "sugar",
}


def solve(case='carbon', parts=('gas_in', 'gas_out', 'up', 'down')):
    return parts.index(PICTURE[case]) + 1


def check(case='carbon', parts=('gas_in', 'gas_out', 'up', 'down')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair made by photosynthesis."""
    made = {what for way, what in FACTS.values() if way == "out"}
    options = {"ก": {"oxygen", "carbon dioxide"}, "ข": {"sugar", "oxygen"}, "ค": {"water", "oxygen"}, "ง": {"starch", "sugar"}}
    return [mark for mark, pair in options.items() if pair == made]


PARAMS = {"case": 'carbon', "parts": ('gas_in', 'gas_out', 'up', 'down')}
VARIANTS = [{"case": c, "parts": ('up', 'gas_in', 'down', 'gas_out')} for c in PICTURE if c != 'carbon']
ANSWER = solve(**PARAMS)
