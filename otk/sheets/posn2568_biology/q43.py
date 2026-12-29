"""Q43: sieve tube members have primary walls only and vessel members secondary walls (ข)."""

PICTURE = {
    'sugar': 'sieve_tube',
    'water': 'vessel',
    'young': 'collenchyma',
    'stone': 'sclereid',
}
# cell: (secondary wall, moves sap)
FACTS = {
    'collenchyma': (False, False),
    'sclereid': (True, False),
    'vessel': (True, True),
    'sieve_tube': (False, True),
}
WANTED = {
    'sugar': lambda f: not f[0] and f[1],
    'water': lambda f: f[0] and f[1],
    'young': lambda f: not f[0] and not f[1],
    'stone': lambda f: f[0] and not f[1],
}


def solve(case='sugar', parts=('collenchyma', 'sclereid', 'vessel', 'sieve_tube')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sugar', parts=('collenchyma', 'sclereid', 'vessel', 'sieve_tube')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sugar', "parts": ('collenchyma', 'sclereid', 'vessel', 'sieve_tube')}
VARIANTS = [{"case": c, "parts": ('vessel', 'collenchyma', 'sieve_tube', 'sclereid')} for c in PICTURE if c != 'sugar']
ANSWER = solve(**PARAMS)
