"""Q94: a polypeptide cannot cross the membrane, so its receptor sits on the cell membrane (ง)."""

PICTURE = {
    'surface': 'surface',
    'fluid': 'fluid',
    'nucleus': 'nucleus',
    'gate': 'gate',
}
# receptor: (place, messenger that fits)
FACTS = {
    'surface': ('cell membrane, passing the word inside', 'polypeptide hormone'),
    'fluid': ('cytosol', 'cortisol'),
    'nucleus': ('on the DNA', 'thyroxine'),
    'gate': ('cell membrane, as a gate for ions', 'nerve messenger'),
}
WANTED = {
    'surface': lambda f: "polypeptide" in f[1],
    'fluid': lambda f: f[0] == "cytosol",
    'nucleus': lambda f: "DNA" in f[0],
    'gate': lambda f: "ions" in f[0],
}


def solve(case='surface', parts=('surface', 'fluid', 'nucleus', 'gate')):
    return parts.index(PICTURE[case]) + 1


def check(case='surface', parts=('surface', 'fluid', 'nucleus', 'gate')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Where a polypeptide must be met."""
    place = next(where for where, who in FACTS.values() if who == "polypeptide hormone")
    options = {"ก": "DNA", "ข": "nuclear envelope", "ค": "cytosol", "ง": "cell membrane"}
    return [mark for mark, spot in options.items() if spot in place]


PARAMS = {"case": 'surface', "parts": ('surface', 'fluid', 'nucleus', 'gate')}
VARIANTS = [{"case": c, "parts": ('nucleus', 'surface', 'gate', 'fluid')} for c in PICTURE if c != 'surface']
ANSWER = solve(**PARAMS)
