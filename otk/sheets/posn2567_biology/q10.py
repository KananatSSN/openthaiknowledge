"""Q10: ions may cross by facilitated diffusion, and sucrose's route depends on its gradient: 3 and 4 (ง)."""

PICTURE = {
    'channel': 'chloride',
    'pump': 'potassium',
    'melt': 'vitamin_a',
    'ride': 'sucrose',
}
# substance: (through a protein, against the gradient, ATP spent directly)
FACTS = {
    'potassium': (True, True, True),
    'vitamin_a': (False, False, False),
    'chloride': (True, False, False),
    'sucrose': (True, True, False),
}
WANTED = {
    'channel': lambda f: f == (True, False, False),
    'pump': lambda f: f[2],
    'melt': lambda f: not f[0],
    'ride': lambda f: f == (True, True, False),
}


def solve(case='channel', parts=('potassium', 'vitamin_a', 'chloride', 'sucrose')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='channel', parts=('potassium', 'vitamin_a', 'chloride', 'sucrose')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The pair of statements that are both right."""
    said = {1: FACTS["potassium"] == FACTS["vitamin_a"],   # K+ uphill goes the same way as vitamin A
            2: False,                                       # gases diffuse without ATP
            3: FACTS["chloride"] == (True, False, False),
            4: FACTS["sucrose"][1]}                         # uphill it needs a carrier and energy
    options = {"ก": (1, 2), "ข": (1, 3), "ค": (2, 3), "ง": (3, 4)}
    return [mark for mark, pair in options.items() if all(said[n] for n in pair)]


PARAMS = {"case": 'channel', "parts": ('potassium', 'vitamin_a', 'chloride', 'sucrose')}
VARIANTS = [{"case": c, "parts": ('chloride', 'potassium', 'sucrose', 'vitamin_a')} for c in PICTURE if c != 'channel']
ANSWER = solve(**PARAMS)
