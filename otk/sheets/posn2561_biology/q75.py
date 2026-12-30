"""Q75: flooded rice fields give off methane (ข)."""

PICTURE = {
    'methane': 'paddy',
    'carbon': 'stack',
    'cfc': 'fridge',
    'nitrous': 'dress',
}
# source: (place, gas)
FACTS = {
    'paddy': ('flooded rice field', 'methane'),
    'stack': ('power station burning coal', 'carbon dioxide'),
    'fridge': ('leaking old refrigerator', 'CFC'),
    'dress': ('field with much nitrogen fertilizer', 'nitrous oxide'),
}
WANTED = {
    'methane': lambda f: f[1] == "methane",
    'carbon': lambda f: f[1] == "carbon dioxide",
    'cfc': lambda f: f[1] == "CFC",
    'nitrous': lambda f: "nitrous" in f[1],
}


def solve(case='methane', parts=('paddy', 'stack', 'fridge', 'dress')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='methane', parts=('paddy', 'stack', 'fridge', 'dress')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The gas for which rice fields matter most."""
    options = {"ก": "carbon dioxide", "ข": "methane", "ค": "CFC", "ง": "nitrous oxide"}
    return [mark for mark, gas in options.items() if gas == FACTS["paddy"][1]]


PARAMS = {"case": 'methane', "parts": ('paddy', 'stack', 'fridge', 'dress')}
VARIANTS = [{"case": c, "parts": ('fridge', 'paddy', 'dress', 'stack')} for c in PICTURE if c != 'methane']
ANSWER = solve(**PARAMS)
