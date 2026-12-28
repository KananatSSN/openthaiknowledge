"""Q82: rod cells tell dark from light (ก); cones see colour in bright light."""

PICTURE = {
    'dark and light': 'rod',
    'colour': 'cone',
    'passes on': 'bipolar',
    'stray light': 'pigment_cell',
}
# cell: (senses light?, works in dim light?, job)
FACTS = {
    'rod': (True, True, 'dim light'),
    'cone': (True, False, 'colour'),
    'bipolar': (False, None, 'passes the signal on'),
    'pigment_cell': (False, None, 'absorbs stray light'),
}
WANTED = {
    'dark and light': lambda f: f[1],
    'colour': lambda f: f[2] == "colour",
    'passes on': lambda f: "signal" in f[2],
    'stray light': lambda f: "stray" in f[2],
}


def solve(case='dark and light', parts=('rod', 'cone', 'bipolar', 'pigment_cell')):
    return parts.index(PICTURE[case]) + 1


def check(case='dark and light', parts=('rod', 'cone', 'bipolar', 'pigment_cell')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dark and light', "parts": ('rod', 'cone', 'bipolar', 'pigment_cell')}
VARIANTS = [{"case": c, "parts": ('bipolar', 'rod', 'pigment_cell', 'cone')} for c in PICTURE if c != 'dark and light']
ANSWER = solve(**PARAMS)
