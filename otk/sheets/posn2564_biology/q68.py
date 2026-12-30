"""Q68: the clear coat, the zona pellucida, sets off the sperm's acrosome (ก)."""

PICTURE = {
    'zona': 'zona',
    'polar': 'polar',
    'space': 'space',
    'egg': 'egg',
}
# part: what it is
FACTS = {
    'zona': "clear coat that sets off the sperm's cap",
    'polar': 'small cell left from meiosis',
    'space': 'gap between coat and egg',
    'egg': 'cytoplasm of the egg',
}
WANTED = {
    'zona': lambda f: "sets off" in f,
    'polar': lambda f: "small cell" in f,
    'space': lambda f: "gap" in f,
    'egg': lambda f: "cytoplasm" in f,
}


def solve(case='zona', parts=('zona', 'polar', 'space', 'egg')):
    return parts.index(PICTURE[case]) + 1


def check(case='zona', parts=('zona', 'polar', 'space', 'egg')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The lettered part that sets off the cap."""
    options = {"ก": "zona", "ข": "polar", "ค": "space", "ง": "egg"}
    return [mark for mark, part in options.items() if "sets off" in FACTS[part]]


PARAMS = {"case": 'zona', "parts": ('zona', 'polar', 'space', 'egg')}
VARIANTS = [{"case": c, "parts": ('space', 'zona', 'egg', 'polar')} for c in PICTURE if c != 'zona']
ANSWER = solve(**PARAMS)
