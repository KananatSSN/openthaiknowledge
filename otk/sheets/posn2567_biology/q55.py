"""Q55: mature vessel members and sieve tube members both lack a nucleus (ง)."""

PICTURE = {
    'alive': 'sieve_tube',
    'wide': 'vessel',
    'nucleus': 'companion',
    'tapered': 'tracheid',
}
# cell: (nucleus, living, thick second wall, open ends)
FACTS = {
    'vessel': (False, False, True, True),
    'tracheid': (False, False, True, False),
    'sieve_tube': (False, True, False, True),
    'companion': (True, True, False, False),
}
WANTED = {
    'alive': lambda f: f[1] and not f[0],
    'wide': lambda f: f[2] and f[3],
    'nucleus': lambda f: f[0],
    'tapered': lambda f: f[2] and not f[3],
}


def solve(case='alive', parts=('vessel', 'tracheid', 'sieve_tube', 'companion')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='alive', parts=('vessel', 'tracheid', 'sieve_tube', 'companion')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'alive', "parts": ('vessel', 'tracheid', 'sieve_tube', 'companion')}
VARIANTS = [{"case": c, "parts": ('sieve_tube', 'vessel', 'companion', 'tracheid')} for c in PICTURE if c != 'alive']
ANSWER = solve(**PARAMS)
