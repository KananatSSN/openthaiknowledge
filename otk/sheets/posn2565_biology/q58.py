"""Q58: red light resets the night clock and also drives the splitting of water (ก)."""

PICTURE = {
    'both': 'red',
    'undo': 'far_red',
    'green': 'green',
    'blue': 'blue',
}
# colour: wavelength in nanometres
FACTS = {
    'blue': 450,
    'green': 540,
    'red': 660,
    'far_red': 730,
}
WANTED = {
    'both': lambda f: 640 <= f <= 680,
    'undo': lambda f: f > 700,
    'green': lambda f: 500 <= f <= 570,
    'blue': lambda f: 420 <= f < 500,
}


def solve(case='both', parts=('blue', 'green', 'red', 'far_red')):
    return parts.index(PICTURE[case]) + 1


def check(case='both', parts=('blue', 'green', 'red', 'far_red')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'both', "parts": ('blue', 'green', 'red', 'far_red')}
VARIANTS = [{"case": c, "parts": ('red', 'blue', 'far_red', 'green')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
