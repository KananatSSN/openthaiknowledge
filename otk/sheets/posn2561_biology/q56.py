"""Q56: green light drives less photosynthesis because chlorophyll takes in less of it (ค)."""

PICTURE = {
    'least_seen': 'green',
    'energy': 'blue',
    'red': 'red',
    'none': 'far_red',
}
# lamp: (wavelength in nm, share of the light the leaf takes in, bubbles a minute)
FACTS = {
    'red': (660, 85, 30),
    'green': (530, 20, 7),
    'blue': (450, 90, 24),
    'far_red': (740, 3, 0),
}
WANTED = {
    'least_seen': lambda f: 500 < f[0] < 570,
    'energy': lambda f: f[0] < 500,
    'red': lambda f: 600 < f[0] < 700,
    'none': lambda f: f[1] < 5,
}


def solve(case='least_seen', parts=('red', 'green', 'blue', 'far_red')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='least_seen', parts=('red', 'green', 'blue', 'far_red')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What green light does compared with red, and why."""
    red, green = FACTS["red"], FACTS["green"]
    lower = green[2] < red[2]
    options = {"ก": not lower and green[0] < red[0], "ข": lower and green[0] > red[0], "ค": lower and green[1] < red[1], "ง": not lower}
    return [mark for mark, true in options.items() if true]


PARAMS = {"case": 'least_seen', "parts": ('red', 'green', 'blue', 'far_red')}
VARIANTS = [{"case": c, "parts": ('blue', 'red', 'far_red', 'green')} for c in PICTURE if c != 'least_seen']
ANSWER = solve(**PARAMS)
