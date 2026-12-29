"""Q50: which cell of the xylem carries water and is dead when mature? The vessel member (ค)."""

PICTURE = {
    'open ends': 'vessel_member',
    'through pits': 'tracheid',
    'stores food': 'parenchyma',
    'carries sugar': 'sieve_tube',
}
# cell: (alive when mature?, carries water?, open end walls?, tissue)
FACTS = {
    'vessel_member': (False, True, True, 'xylem'),
    'tracheid': (False, True, False, 'xylem'),
    'parenchyma': (True, False, False, 'xylem'),
    'sieve_tube': (True, False, False, 'phloem'),
}
WANTED = {
    'open ends': lambda f: not f[0] and f[1] and f[2],
    'through pits': lambda f: f[1] and not f[2],
    'stores food': lambda f: f[0] and f[3] == "xylem",
    'carries sugar': lambda f: f[3] == "phloem",
}


def solve(case='open ends', parts=('vessel_member', 'tracheid', 'parenchyma', 'sieve_tube')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='open ends', parts=('vessel_member', 'tracheid', 'parenchyma', 'sieve_tube')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'open ends', "parts": ('vessel_member', 'tracheid', 'parenchyma', 'sieve_tube')}
VARIANTS = [{"case": c, "parts": ('parenchyma', 'vessel_member', 'sieve_tube', 'tracheid')} for c in PICTURE if c != 'open ends']
ANSWER = solve(**PARAMS)
