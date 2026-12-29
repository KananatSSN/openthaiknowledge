"""Q62: the Casparian strip is made of lignin and suberin (ค)."""

PICTURE = {
    'band': 'strip',
    'walls': 'wall_path',
    'branch': 'pericycle',
    'hair': 'hair',
}
# part: what it is
FACTS = {
    'hair': 'first cell to meet soil water',
    'wall_path': 'water inside the walls',
    'strip': 'band of lignin and suberin',
    'pericycle': 'makes side roots',
}
WANTED = {
    'band': lambda f: "lignin" in f,
    'walls': lambda f: "inside the walls" in f,
    'branch': lambda f: "side roots" in f,
    'hair': lambda f: "soil" in f,
}


def solve(case='band', parts=('hair', 'wall_path', 'strip', 'pericycle')):
    return parts.index(PICTURE[case]) + 1


def check(case='band', parts=('hair', 'wall_path', 'strip', 'pericycle')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'band', "parts": ('hair', 'wall_path', 'strip', 'pericycle')}
VARIANTS = [{"case": c, "parts": ('strip', 'hair', 'pericycle', 'wall_path')} for c in PICTURE if c != 'band']
ANSWER = solve(**PARAMS)
