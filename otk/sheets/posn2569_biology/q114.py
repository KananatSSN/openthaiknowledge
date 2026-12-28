"""Q114: growth is slow at A because few cells are there to divide (ก). C is slowing down, and at D dN/dt is near 0, not 1."""

PICTURE = {
    'few': 'slow_start',
    'fastest': 'fastest',
    'slowing': 'slowing',
    'level': 'level',
}
# point: (cells, dN/dt in cells an hour); the flask holds at most 680
FACTS = {
    'slow_start': (30, 15.9),
    'fastest': (339, 95.2),
    'slowing': (596, 41.4),
    'level': (677, 1.9),
}
WANTED = {
    'few': lambda f: f[0] < 100,
    'fastest': lambda f: f[1] == max(rate for _, rate in FACTS.values()),
    'slowing': lambda f: 340 < f[0] < 640,
    'level': lambda f: f[0] > 640,
}


def solve(case='few', parts=('slow_start', 'fastest', 'slowing', 'level')):
    return parts.index(PICTURE[case]) + 1


def check(case='few', parts=('slow_start', 'fastest', 'slowing', 'level')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'few', "parts": ('slow_start', 'fastest', 'slowing', 'level')}
VARIANTS = [{"case": c, "parts": ('slowing', 'slow_start', 'level', 'fastest')} for c in PICTURE if c != 'few']
ANSWER = solve(**PARAMS)
