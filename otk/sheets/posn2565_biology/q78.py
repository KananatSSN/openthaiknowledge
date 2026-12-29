"""Q78: the first group can live without soil (ง)."""

PICTURE = {
    'first': 'lichen',
    'last': 'forest',
    'second': 'moss',
    'third': 'shrub',
}
# stage: its place in the order
FACTS = {
    'lichen': 1,
    'moss': 2,
    'shrub': 3,
    'forest': 4,
}
WANTED = {
    'first': lambda f: f == min(FACTS.values()),
    'last': lambda f: f == max(FACTS.values()),
    'second': lambda f: f == 2,
    'third': lambda f: f == 3,
}


def solve(case='first', parts=('lichen', 'moss', 'shrub', 'forest')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='first', parts=('lichen', 'moss', 'shrub', 'forest')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'first', "parts": ('lichen', 'moss', 'shrub', 'forest')}
VARIANTS = [{"case": c, "parts": ('shrub', 'lichen', 'forest', 'moss')} for c in PICTURE if c != 'first']
ANSWER = solve(**PARAMS)
