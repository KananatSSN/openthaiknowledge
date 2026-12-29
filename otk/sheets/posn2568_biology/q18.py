"""Q18: companion cells load the phloem for their sieve tubes, so they hold more mitochondria than epidermal cells (ง)."""

PICTURE = {
    'loads': 'companion',
    'strong': 'fibre',
    'no_nucleus': 'sieve_tube',
    'pore': 'guard',
}
# cell: (alive when working, nucleus, chloroplasts)
FACTS = {
    'fibre': (False, False, False),
    'sieve_tube': (True, False, False),
    'companion': (True, True, False),
    'guard': (True, True, True),
}
WANTED = {
    'loads': lambda f: f == (True, True, False),
    'strong': lambda f: not f[0],
    'no_nucleus': lambda f: f[0] and not f[1],
    'pore': lambda f: f[2],
}


def solve(case='loads', parts=('fibre', 'sieve_tube', 'companion', 'guard')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='loads', parts=('fibre', 'sieve_tube', 'companion', 'guard')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'loads', "parts": ('fibre', 'sieve_tube', 'companion', 'guard')}
VARIANTS = [{"case": c, "parts": ('companion', 'fibre', 'guard', 'sieve_tube')} for c in PICTURE if c != 'loads']
ANSWER = solve(**PARAMS)
