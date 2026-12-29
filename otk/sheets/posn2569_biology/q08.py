"""Q8: a microscope for a live paramecium, a whole small insect and the surface of pollen: compound, stereo
and scanning electron microscope (ก)."""

PICTURE = {
    'pollen surface': 'sem',
    'live cell': 'compound',
    'whole insect': 'stereo',
    'inside an organelle': 'tem',
}
# image: (made with electrons?, light or electrons pass through the specimen?)
FACTS = {
    'compound': (False, True),
    'stereo': (False, False),
    'sem': (True, False),
    'tem': (True, True),
}
WANTED = {
    'pollen surface': lambda f: f == (True, False),
    'live cell': lambda f: f == (False, True),
    'whole insect': lambda f: f == (False, False),
    'inside an organelle': lambda f: f == (True, True),
}


def solve(case='pollen surface', parts=('compound', 'stereo', 'sem', 'tem')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pollen surface', parts=('compound', 'stereo', 'sem', 'tem')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pollen surface', "parts": ('compound', 'stereo', 'sem', 'tem')}
VARIANTS = [{"case": c, "parts": ('sem', 'compound', 'tem', 'stereo')} for c in PICTURE if c != 'pollen surface']
ANSWER = solve(**PARAMS)
