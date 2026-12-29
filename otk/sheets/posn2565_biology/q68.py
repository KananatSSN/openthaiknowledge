"""Q68: the number of layers first shows at the gastrula (ง)."""

PICTURE = {
    'two': 'two_layers',
    'three': 'three_layers',
    'hollow': 'blastula',
    'solid': 'morula',
}
# embryo: layers of cells around the inside, 0 for a solid ball
FACTS = {
    'morula': 0,
    'blastula': 1,
    'two_layers': 2,
    'three_layers': 3,
}
WANTED = {
    'two': lambda f: f == 2,
    'three': lambda f: f == 3,
    'hollow': lambda f: f == 1,
    'solid': lambda f: f == 0,
}


def solve(case='two', parts=('morula', 'blastula', 'two_layers', 'three_layers')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='two', parts=('morula', 'blastula', 'two_layers', 'three_layers')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'two', "parts": ('morula', 'blastula', 'two_layers', 'three_layers')}
VARIANTS = [{"case": c, "parts": ('two_layers', 'morula', 'three_layers', 'blastula')} for c in PICTURE if c != 'two']
ANSWER = solve(**PARAMS)
