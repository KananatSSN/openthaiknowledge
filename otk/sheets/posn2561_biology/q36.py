"""Q36: sympathetic nerves widen the pupil, so a narrow pupil is not their work (ง)."""

PICTURE = {
    'other': 'pupil',
    'sweat': 'sweat',
    'heart': 'heart',
    'gauge': 'gauge',
}
# sign: (organ, what it does, the side of the nerves that asks for it)
FACTS = {
    'pupil': ('pupil', 'narrows', 'parasympathetic'),
    'sweat': ('sweat gland', 'pours out sweat', 'sympathetic'),
    'heart': ('heart', 'beats fast', 'sympathetic'),
    'gauge': ('artery', 'pressure rises', 'sympathetic'),
}
WANTED = {
    'other': lambda f: f[2] == "parasympathetic",
    'sweat': lambda f: "sweat" in f[1],
    'heart': lambda f: "beats" in f[1],
    'gauge': lambda f: "pressure" in f[1],
}


def solve(case='other', parts=('pupil', 'sweat', 'heart', 'gauge')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='other', parts=('pupil', 'sweat', 'heart', 'gauge')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The sign that sympathetic nerves do not give."""
    options = {"ก": "sweat", "ข": "heart", "ค": "gauge", "ง": "pupil"}
    return [mark for mark, sign in options.items() if FACTS[sign][2] != "sympathetic"]


PARAMS = {"case": 'other', "parts": ('pupil', 'sweat', 'heart', 'gauge')}
VARIANTS = [{"case": c, "parts": ('heart', 'pupil', 'gauge', 'sweat')} for c in PICTURE if c != 'other']
ANSWER = solve(**PARAMS)
