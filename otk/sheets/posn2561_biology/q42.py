"""Q42: Chlorella lives free; the other three are parasites (ค)."""

PICTURE = {
    'free': 'pond',
    'malaria': 'inside',
    'sleep': 'between',
    'gut': 'gut',
}
# protist: (name, where the picture finds it)
FACTS = {
    'pond': ('Chlorella', 'free in pond water'),
    'inside': ('Plasmodium', 'inside red blood cells'),
    'between': ('Trypanosoma', 'between blood cells'),
    'gut': ('Giardia', 'stuck to the gut wall'),
}
WANTED = {
    'free': lambda f: "free" in f[1],
    'malaria': lambda f: "inside" in f[1],
    'sleep': lambda f: "between" in f[1],
    'gut': lambda f: "gut" in f[1],
}


def solve(case='free', parts=('pond', 'inside', 'between', 'gut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free', parts=('pond', 'inside', 'between', 'gut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The protist that needs no host."""
    options = {"ก": "Plasmodium", "ข": "Trypanosoma", "ค": "Chlorella", "ง": "Giardia"}
    home = dict(FACTS.values())
    return [mark for mark, name in options.items() if home[name].startswith("free")]


PARAMS = {"case": 'free', "parts": ('pond', 'inside', 'between', 'gut')}
VARIANTS = [{"case": c, "parts": ('between', 'pond', 'gut', 'inside')} for c in PICTURE if c != 'free']
ANSWER = solve(**PARAMS)
