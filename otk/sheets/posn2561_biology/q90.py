"""Q90: a bottleneck changes gene frequency by chance: drift (ก)."""

PICTURE = {
    'bottleneck': 'disaster',
    'flow': 'arrivals',
    'selection': 'eaten',
    'choice': 'mates',
}
# event: (cause, does the colour decide who is left?)
FACTS = {
    'disaster': ('few live through a landslide', False),
    'arrivals': ('newcomers walk in', False),
    'eaten': ('birds see and eat one colour', True),
    'mates': ('beetles pair with their own colour', True),
}
WANTED = {
    'bottleneck': lambda f: "landslide" in f[0],
    'flow': lambda f: "newcomers" in f[0],
    'selection': lambda f: "eat" in f[0],
    'choice': lambda f: "pair" in f[0],
}


def solve(case='bottleneck', parts=('disaster', 'arrivals', 'eaten', 'mates')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bottleneck', parts=('disaster', 'arrivals', 'eaten', 'mates')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The force of evolution behind a bottleneck."""
    cause, by_colour = FACTS["disaster"]
    options = {"ก": ("few live", False), "ข": ("newcomers", False), "ค": ("pair", True), "ง": ("eat", True)}
    return [mark for mark, (word, fair) in options.items() if word in cause and fair == by_colour]


PARAMS = {"case": 'bottleneck', "parts": ('disaster', 'arrivals', 'eaten', 'mates')}
VARIANTS = [{"case": c, "parts": ('eaten', 'disaster', 'mates', 'arrivals')} for c in PICTURE if c != 'bottleneck']
ANSWER = solve(**PARAMS)
