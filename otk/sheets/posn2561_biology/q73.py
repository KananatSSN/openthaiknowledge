"""Q73: carbon and nitrogen travel the whole world as gases (ค)."""

PICTURE = {
    'carbon': 'carbon',
    'nitrogen': 'nitrogen',
    'phosphorus': 'phosphorus',
    'sulphur': 'sulphur',
}
# element: (form that travels, how far it goes)
FACTS = {
    'carbon': ('carbon dioxide', 'round the world by air'),
    'nitrogen': ('nitrogen gas', 'round the world by air'),
    'phosphorus': ('phosphate in water', 'down the river only'),
    'sulphur': ('sulphur dioxide', 'a few days, then acid rain'),
}
WANTED = {
    'carbon': lambda f: f[0] == "carbon dioxide",
    'nitrogen': lambda f: f[0] == "nitrogen gas",
    'phosphorus': lambda f: "water" in f[0],
    'sulphur': lambda f: "acid" in f[1],
}


def solve(case='carbon', parts=('carbon', 'nitrogen', 'phosphorus', 'sulphur')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='carbon', parts=('carbon', 'nitrogen', 'phosphorus', 'sulphur')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair of elements that both go round the world."""
    far = {name for name, (_, reach) in FACTS.items() if reach.startswith("round the world")}
    options = {"ก": {"phosphorus", "carbon"}, "ข": {"phosphorus", "sulphur"}, "ค": {"carbon", "nitrogen"}, "ง": {"nitrogen", "sulphur"}}
    return [mark for mark, pair in options.items() if pair <= far]


PARAMS = {"case": 'carbon', "parts": ('carbon', 'nitrogen', 'phosphorus', 'sulphur')}
VARIANTS = [{"case": c, "parts": ('phosphorus', 'carbon', 'sulphur', 'nitrogen')} for c in PICTURE if c != 'carbon']
ANSWER = solve(**PARAMS)
