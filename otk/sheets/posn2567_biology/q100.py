"""Q100: a ball and socket joint turns freely in many directions (ง)."""

PICTURE = {
    'free': 'ball',
    'elbow': 'hinge',
    'neck': 'pivot',
    'wrist': 'plane',
}
# joint: (axes it turns about, how it moves)
FACTS = {
    'ball': (3, 'every way'),
    'hinge': (1, 'bends'),
    'pivot': (1, 'twists'),
    'plane': (0, 'slides'),
}
WANTED = {
    'free': lambda f: f[0] == 3,
    'elbow': lambda f: f[1] == "bends",
    'neck': lambda f: f[1] == "twists",
    'wrist': lambda f: f[1] == "slides",
}


def solve(case='free', parts=('ball', 'hinge', 'pivot', 'plane')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='free', parts=('ball', 'hinge', 'pivot', 'plane')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'free', "parts": ('ball', 'hinge', 'pivot', 'plane')}
VARIANTS = [{"case": c, "parts": ('pivot', 'ball', 'plane', 'hinge')} for c in PICTURE if c != 'free']
ANSWER = solve(**PARAMS)
