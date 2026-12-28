"""Q69: air passes a bird's parabronchi in one direction and is not mixed with used air (ง). The air sacs themselves do
not exchange gas."""

PICTURE = {
    'exchange': 'lung',
    'fresh store': 'rear_sacs',
    'used store': 'front_sacs',
    'way in': 'windpipe',
}
# part: (order in which fresh air reaches it, exchanges gas?)
FACTS = {
    'windpipe': (1, False),
    'rear_sacs': (2, False),
    'lung': (3, True),
    'front_sacs': (4, False),
}
WANTED = {
    'exchange': lambda f: f[1],
    'fresh store': lambda f: f[0] == 2,
    'used store': lambda f: f[0] == 4,
    'way in': lambda f: f[0] == 1,
}


def solve(case='exchange', parts=('windpipe', 'rear_sacs', 'lung', 'front_sacs')):
    return parts.index(PICTURE[case]) + 1


def check(case='exchange', parts=('windpipe', 'rear_sacs', 'lung', 'front_sacs')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'exchange', "parts": ('windpipe', 'rear_sacs', 'lung', 'front_sacs')}
VARIANTS = [{"case": c, "parts": ('lung', 'windpipe', 'front_sacs', 'rear_sacs')} for c in PICTURE if c != 'exchange']
ANSWER = solve(**PARAMS)
