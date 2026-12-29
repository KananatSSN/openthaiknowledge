"""Q61: in a drought guard cells lose salts and water; their water potential does not climb to swell them, so ง is the odd claim."""

PICTURE = {
    'leaving': 'closing',
    'open': 'filling',
    'closed': 'shut',
    'mutant': 'deaf',
}
# pair: (pore open, stress hormone present, potassium moving in +1, out -1, still 0)
FACTS = {
    'filling': (True, False, 1),
    'closing': (True, True, -1),
    'shut': (False, True, 0),
    'deaf': (True, True, 0),
}
WANTED = {
    'leaving': lambda f: f[2] < 0,
    'open': lambda f: f[2] > 0,
    'closed': lambda f: not f[0],
    'mutant': lambda f: f[0] and f[1] and f[2] == 0,
}


def solve(case='leaving', parts=('filling', 'closing', 'shut', 'deaf')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='leaving', parts=('filling', 'closing', 'shut', 'deaf')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'leaving', "parts": ('filling', 'closing', 'shut', 'deaf')}
VARIANTS = [{"case": c, "parts": ('shut', 'filling', 'deaf', 'closing')} for c in PICTURE if c != 'leaving']
ANSWER = solve(**PARAMS)
