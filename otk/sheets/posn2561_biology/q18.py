"""Q18: without TSH the thyroid is not told to make thyroxine (ค)."""

PICTURE = {
    'tsh': 'no_tsh',
    'trh': 'no_trh',
    'goitre': 'no_iodine',
    'usual': 'usual',
}
# person: (TRH, TSH, thyroxine, size of the thyroid), 0 none or small, 1 usual, 2 high or large
FACTS = {
    'usual': (1, 1, 1, 1),
    'no_tsh': (2, 0, 0, 0),
    'no_trh': (0, 0, 0, 0),
    'no_iodine': (2, 2, 0, 2),
}
WANTED = {
    'tsh': lambda f: f[0] == 2 and f[1] == 0,
    'trh': lambda f: f[0] == 0,
    'goitre': lambda f: f[3] == 2,
    'usual': lambda f: f[2] == 1,
}


def solve(case='tsh', parts=('usual', 'no_tsh', 'no_trh', 'no_iodine')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tsh', parts=('usual', 'no_tsh', 'no_trh', 'no_iodine')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What follows when no TSH is made."""
    trh, _, thyroxine, size = FACTS["no_tsh"]
    claims = {"ก": trh == 0, "ข": False, "ค": thyroxine == 0, "ง": size == 2}  # TRH answers to negative feedback
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'tsh', "parts": ('usual', 'no_tsh', 'no_trh', 'no_iodine')}
VARIANTS = [{"case": c, "parts": ('no_trh', 'usual', 'no_iodine', 'no_tsh')} for c in PICTURE if c != 'tsh']
ANSWER = solve(**PARAMS)
