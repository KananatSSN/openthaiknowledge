"""Q6: mitochondria make ATP when the intermembrane space is more acid than the matrix (ค)."""

PICTURE = {
    'makes': 'uphill',
    'level': 'level',
    'reversed': 'reversed',
    'plugged': 'plugged',
}
# mitochondrion: (pH between the membranes, pH of the matrix, is the channel open?)
FACTS = {
    'uphill': (5, 7, True),
    'level': (7, 7, True),
    'reversed': (7, 5, True),
    'plugged': (5, 7, False),
}
WANTED = {
    'makes': lambda f: f[0] < f[1] and f[2],
    'level': lambda f: f[0] == f[1],
    'reversed': lambda f: f[0] > f[1],
    'plugged': lambda f: not f[2],
}


def solve(case='makes', parts=('uphill', 'level', 'reversed', 'plugged')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='makes', parts=('uphill', 'level', 'reversed', 'plugged')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Solutions X, Y and Z of the paper: which can drive ATP synthase?"""
    table = {"X": (7, 5), "Y": (7, 7), "Z": (5, 7)}
    drives = {name for name, (space, matrix) in table.items() if space < matrix}
    claims = {"ก": "X" in drives, "ข": "Y" in drives, "ค": "Z" in drives, "ง": drives == set(table)}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'makes', "parts": ('uphill', 'level', 'reversed', 'plugged')}
VARIANTS = [{"case": c, "parts": ('reversed', 'uphill', 'plugged', 'level')} for c in PICTURE if c != 'makes']
ANSWER = solve(**PARAMS)
