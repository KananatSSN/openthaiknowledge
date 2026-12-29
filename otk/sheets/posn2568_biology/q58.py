"""Q58: air sacs drive air one way through a bird's lungs (ข)."""

PICTURE = {
    'swap': 'lung',
    'fresh': 'back_sacs',
    'used': 'front_sacs',
    'pipe': 'windpipe',
}
# part: (exchanges gas, air it holds, two-way flow)
FACTS = {
    'windpipe': (False, 'both', True),
    'back_sacs': (False, 'fresh', False),
    'lung': (True, 'passing', False),
    'front_sacs': (False, 'used', False),
}
WANTED = {
    'swap': lambda f: f[0],
    'fresh': lambda f: f[1] == "fresh",
    'used': lambda f: f[1] == "used",
    'pipe': lambda f: f[2],
}


def solve(case='swap', parts=('windpipe', 'back_sacs', 'lung', 'front_sacs')):
    return parts.index(PICTURE[case]) + 1


def check(case='swap', parts=('windpipe', 'back_sacs', 'lung', 'front_sacs')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'swap', "parts": ('windpipe', 'back_sacs', 'lung', 'front_sacs')}
VARIANTS = [{"case": c, "parts": ('lung', 'windpipe', 'front_sacs', 'back_sacs')} for c in PICTURE if c != 'swap']
ANSWER = solve(**PARAMS)
