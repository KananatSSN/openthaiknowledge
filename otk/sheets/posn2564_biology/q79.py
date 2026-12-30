"""Q79: answering at the sound of one's name is a learned link between a sound and a response (ง)."""

PICTURE = {
    'pair': 'pair',
    'fade': 'fade',
    'maze': 'maze',
    'reflex': 'reflex',
}
# practice: (what is measured, first try, last try), percent of the most seen
FACTS = {
    'fade': ('snail pulls in at a tap', 95, 12),
    'pair': ('dog drools at a bell', 5, 92),
    'maze': ('rat takes wrong turns', 90, 8),
    'reflex': ('pupil shrinks in light', 92, 92),
}
WANTED = {
    'pair': lambda f: f[2] > f[1],
    'fade': lambda f: "tap" in f[0],
    'maze': lambda f: "wrong turns" in f[0],
    'reflex': lambda f: f[1] == f[2],
}


def solve(case='pair', parts=('fade', 'pair', 'maze', 'reflex')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pair', parts=('fade', 'pair', 'maze', 'reflex')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A new sound comes to call up a response, which grows with practice."""
    options = {"ก": "reflex", "ข": "fade", "ค": "maze", "ง": "pair"}
    return [mark for mark, name in options.items() if FACTS[name][2] > FACTS[name][1]]


PARAMS = {"case": 'pair', "parts": ('fade', 'pair', 'maze', 'reflex')}
VARIANTS = [{"case": c, "parts": ('maze', 'fade', 'reflex', 'pair')} for c in PICTURE if c != 'pair']
ANSWER = solve(**PARAMS)
