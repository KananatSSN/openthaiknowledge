"""Q59: stronger light makes more bubbles (ง)."""

PICTURE = {
    'most': 'near',
    'light': 'far',
    'dark': 'dark',
    'carbon': 'plain',
}
# jar: (lamp distance in cm or None for no light, has hydrogencarbonate?, bubbles a minute)
FACTS = {
    'near': (10, True, 40),
    'far': (40, True, 8),
    'dark': (None, True, 0),
    'plain': (10, False, 5),
}
WANTED = {
    'most': lambda f: f[2] > 20,
    'light': lambda f: f[0] == 40,
    'dark': lambda f: f[0] is None,
    'carbon': lambda f: not f[1],
}


def solve(case='most', parts=('near', 'far', 'dark', 'plain')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('near', 'far', 'dark', 'plain')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What happens to the bubbles when the jar goes out into the sun."""
    room, sun = FACTS["far"], FACTS["near"]
    assert room[1] == sun[1]  # only the light differs
    faster = sun[2] > room[2]
    options = {"ก": (False, "none"), "ข": (False, "heat"), "ค": (True, "heat"), "ง": (True, "light")}
    return [mark for mark, said in options.items() if said == (faster, "light")]


PARAMS = {"case": 'most', "parts": ('near', 'far', 'dark', 'plain')}
VARIANTS = [{"case": c, "parts": ('dark', 'near', 'plain', 'far')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
