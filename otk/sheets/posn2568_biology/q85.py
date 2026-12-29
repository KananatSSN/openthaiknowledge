"""Q85: a young macaque learns what to eat, so that behaviour can change (ง)."""

PICTURE = {
    'copy': 'monkey',
    'inborn': 'spider',
    'early': 'goslings',
    'used': 'birds',
}
# behaviour: (learned, how)
FACTS = {
    'monkey': (True, 'watching others'),
    'goslings': (True, 'imprinting'),
    'birds': (True, 'habituation'),
    'spider': (False, 'inborn'),
}
WANTED = {
    'copy': lambda f: f[1] == "watching others",
    'inborn': lambda f: not f[0],
    'early': lambda f: f[1] == "imprinting",
    'used': lambda f: f[1] == "habituation",
}


def solve(case='copy', parts=('monkey', 'goslings', 'birds', 'spider')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='copy', parts=('monkey', 'goslings', 'birds', 'spider')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'copy', "parts": ('monkey', 'goslings', 'birds', 'spider')}
VARIANTS = [{"case": c, "parts": ('birds', 'monkey', 'spider', 'goslings')} for c in PICTURE if c != 'copy']
ANSWER = solve(**PARAMS)
