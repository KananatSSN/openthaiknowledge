"""Q95: grasshoppers and shrimps both have open circulation (ข)."""

PICTURE = {
    'open': 'open',
    'single': 'single',
    'double': 'double',
    'none': 'none',
}
# path: (kind, does blood bathe the cells?)
FACTS = {
    'open': ('open', True),
    'single': ('closed, one loop', False),
    'double': ('closed, two loops', False),
    'none': ('no blood at all', False),
}
WANTED = {
    'open': lambda f: f[1],
    'single': lambda f: "one loop" in f[0],
    'double': lambda f: "two loops" in f[0],
    'none': lambda f: "no blood" in f[0],
}


def solve(case='open', parts=('open', 'single', 'double', 'none')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='open', parts=('open', 'single', 'double', 'none')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


#: Circulation of the animals named in the options.
SYSTEM = {"clam": "open", "fish": "closed", "grasshopper": "open", "shrimp": "open", "crab": "open", "squid": "closed", "horseshoe crab": "open", "earthworm": "closed"}


def paper():
    """The pair in which blood touches the tissues in both animals."""
    kind = next(name for name, bathes in FACTS.values() if bathes)
    options = {"ก": ("clam", "fish"), "ข": ("grasshopper", "shrimp"), "ค": ("crab", "squid"), "ง": ("horseshoe crab", "earthworm")}
    return [mark for mark, pair in options.items() if all(SYSTEM[animal] == kind for animal in pair)]


PARAMS = {"case": 'open', "parts": ('open', 'single', 'double', 'none')}
VARIANTS = [{"case": c, "parts": ('double', 'open', 'none', 'single')} for c in PICTURE if c != 'open']
ANSWER = solve(**PARAMS)
