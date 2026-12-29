"""Q17: chromosomes standing in pairs at the middle, still joined at chiasmata, mean metaphase I (ข)."""

PICTURE = {
    'pairs': 'metaphase1',
    'crossing': 'prophase1',
    'second': 'metaphase2',
    'body': 'mitosis',
}
# stage: (chromosomes in pairs, at the middle, chromosomes in one cell)
FACTS = {
    'prophase1': (True, False, 4),
    'metaphase1': (True, True, 4),
    'metaphase2': (False, True, 2),
    'mitosis': (False, True, 4),
}
WANTED = {
    'pairs': lambda f: f[0] and f[1],
    'crossing': lambda f: f[0] and not f[1],
    'second': lambda f: f[2] == 2,
    'body': lambda f: not f[0] and f[2] == 4,
}


def solve(case='pairs', parts=('prophase1', 'metaphase1', 'metaphase2', 'mitosis')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pairs', parts=('prophase1', 'metaphase1', 'metaphase2', 'mitosis')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pairs', "parts": ('prophase1', 'metaphase1', 'metaphase2', 'mitosis')}
VARIANTS = [{"case": c, "parts": ('metaphase2', 'prophase1', 'mitosis', 'metaphase1')} for c in PICTURE if c != 'pairs']
ANSWER = solve(**PARAMS)
