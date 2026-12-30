"""Q35: the cerebellum is no stop on the way of taste (ง)."""

PICTURE = {
    'taste': 'taste',
    'smell': 'smell',
    'sight': 'sight',
    'hearing': 'hearing',
}
# sense: the organ and its stops on the way
FACTS = {
    'taste': ('tongue', 'medulla', 'thalamus', 'cortex'),
    'smell': ('nose', 'bulb', 'cortex'),
    'sight': ('eye', 'thalamus', 'cortex'),
    'hearing': ('ear', 'medulla', 'thalamus', 'cortex'),
}
WANTED = {
    'taste': lambda f: f[0] == "tongue",
    'smell': lambda f: "thalamus" not in f,
    'sight': lambda f: f[0] == "eye",
    'hearing': lambda f: f[0] == "ear",
}


def solve(case='taste', parts=('taste', 'smell', 'sight', 'hearing')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='taste', parts=('taste', 'smell', 'sight', 'hearing')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What is not on the way of taste."""
    way = {"gustatory cell", "nerves 7 and 9", *FACTS["taste"]}
    options = {"ก": "gustatory cell", "ข": "nerves 7 and 9", "ค": "cortex", "ง": "cerebellum"}
    return [mark for mark, part in options.items() if part not in way]


PARAMS = {"case": 'taste', "parts": ('taste', 'smell', 'sight', 'hearing')}
VARIANTS = [{"case": c, "parts": ('sight', 'taste', 'hearing', 'smell')} for c in PICTURE if c != 'taste']
ANSWER = solve(**PARAMS)
