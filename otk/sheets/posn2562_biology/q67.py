"""Q67: high testosterone lowers LH, and pregnancy keeps progesterone high and LH low (ข)."""

PICTURE = {
    'taking': 'taking',
    'testis': 'testis',
    'gland': 'gland',
    'usual': 'usual',
}
# man: (LH, testosterone), where 5 is usual
FACTS = {
    'usual': (5, 5),
    'taking': (1, 9),
    'testis': (9, 1),
    'gland': (1, 1),
}
WANTED = {
    'taking': lambda f: f[1] > 7 and f[0] < 3,
    'testis': lambda f: f[0] > 7 and f[1] < 3,
    'gland': lambda f: f[0] < 3 and f[1] < 3,
    'usual': lambda f: 4 <= f[0] <= 6 and 4 <= f[1] <= 6,
}


def solve(case='taking', parts=('usual', 'taking', 'testis', 'gland')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='taking', parts=('usual', 'taking', 'testis', 'gland')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the four claims."""
    true = {1: FACTS["taking"][0] < FACTS["usual"][0], 2: True,
            3: False,       # sperm put in the womb still meet a blocked tube
            4: False}       # the prostate and seminal vesicles do most of that
    rows = {"ก": {1, 3}, "ข": {1, 2}, "ค": {2, 3}, "ง": {2, 4}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'taking', "parts": ('usual', 'taking', 'testis', 'gland')}
VARIANTS = [{"case": c, "parts": ('testis', 'usual', 'gland', 'taking')} for c in PICTURE if c != 'taking']
ANSWER = solve(**PARAMS)
