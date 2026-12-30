"""Q23: mimosa leaves fold the same way wherever they are touched, a nastic movement (ง)."""

PICTURE = {
    'nastic': 'mimosa',
    'touch': 'tendril',
    'chemical': 'tube',
    'water': 'root',
}
# movement: what sets its direction
FACTS = {
    'tube': 'grows toward a chemical',
    'tendril': 'coils round what it touches',
    'root': 'grows toward water',
    'mimosa': 'folds the same way wherever it is touched',
}
WANTED = {
    'nastic': lambda f: "same way" in f,
    'touch': lambda f: "coils" in f,
    'chemical': lambda f: "chemical" in f,
    'water': lambda f: "toward water" in f,
}


def solve(case='nastic', parts=('tube', 'tendril', 'root', 'mimosa')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nastic', parts=('tube', 'tendril', 'root', 'mimosa')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose direction does not follow the stimulus."""
    options = {"ก": "tube", "ข": "tendril", "ค": "root", "ง": "mimosa"}
    return [mark for mark, part in options.items() if "wherever" in FACTS[part]]


PARAMS = {"case": 'nastic', "parts": ('tube', 'tendril', 'root', 'mimosa')}
VARIANTS = [{"case": c, "parts": ('root', 'tube', 'mimosa', 'tendril')} for c in PICTURE if c != 'nastic']
ANSWER = solve(**PARAMS)
