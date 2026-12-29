"""Q19: of the listed steps, platelets act first; thrombin and fibrin come after (ค)."""

PICTURE = {
    'stick': 'plug',
    'squeeze': 'narrow',
    'mesh': 'net',
    'heal': 'mend',
}
# picture: its place in the order
FACTS = {
    'narrow': 1,
    'plug': 2,
    'net': 3,
    'mend': 4,
}
WANTED = {
    'stick': lambda f: f == 2,
    'squeeze': lambda f: f == 1,
    'mesh': lambda f: f == 3,
    'heal': lambda f: f == 4,
}


def solve(case='stick', parts=('narrow', 'plug', 'net', 'mend')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='stick', parts=('narrow', 'plug', 'net', 'mend')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that comes earliest; vessels narrow after a cut, so widening is no step at all."""
    options = {"ข": FACTS["net"], "ค": FACTS["plug"], "ง": FACTS["net"] - 0.5}
    return [min(options, key=options.get)]


PARAMS = {"case": 'stick', "parts": ('narrow', 'plug', 'net', 'mend')}
VARIANTS = [{"case": c, "parts": ('net', 'narrow', 'mend', 'plug')} for c in PICTURE if c != 'stick']
ANSWER = solve(**PARAMS)
