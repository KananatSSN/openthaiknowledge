"""Q52: crossing over belongs to meiosis, so none of the four grown body cells shows it (ง)."""

PICTURE = {
    'swap': 'meiosis',
    'body': 'mitosis',
    'no_nucleus': 'sieve',
    'dead': 'vessel',
}
# cell: (nucleus present, pairs swapping pieces, living)
FACTS = {
    'meiosis': (True, True, True),
    'mitosis': (True, False, True),
    'sieve': (False, False, True),
    'vessel': (False, False, False),
}
WANTED = {
    'swap': lambda f: f[1],
    'body': lambda f: f[0] and not f[1],
    'no_nucleus': lambda f: f[2] and not f[0],
    'dead': lambda f: not f[2],
}


def solve(case='swap', parts=('meiosis', 'mitosis', 'sieve', 'vessel')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='swap', parts=('meiosis', 'mitosis', 'sieve', 'vessel')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'swap', "parts": ('meiosis', 'mitosis', 'sieve', 'vessel')}
VARIANTS = [{"case": c, "parts": ('sieve', 'meiosis', 'vessel', 'mitosis')} for c in PICTURE if c != 'swap']
ANSWER = solve(**PARAMS)
