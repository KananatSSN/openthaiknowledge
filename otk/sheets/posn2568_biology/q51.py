"""Q51: in drought stomata close, so having many of them does not give faster photosynthesis (ง is wrong)."""

PICTURE = {
    'best': 'many_open',
    'drought': 'many_shut',
    'sparse': 'few_open',
    'save': 'few_shut',
}
# leaf: (stomata in view, open)
FACTS = {
    'many_open': (12, True),
    'many_shut': (12, False),
    'few_open': (5, True),
    'few_shut': (5, False),
}
WANTED = {
    'best': lambda f: f[0] == 12 and f[1],
    'drought': lambda f: f[0] == 12 and not f[1],
    'sparse': lambda f: f[0] == 5 and f[1],
    'save': lambda f: f[0] == 5 and not f[1],
}


def solve(case='best', parts=('many_open', 'many_shut', 'few_open', 'few_shut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='best', parts=('many_open', 'many_shut', 'few_open', 'few_shut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'best', "parts": ('many_open', 'many_shut', 'few_open', 'few_shut')}
VARIANTS = [{"case": c, "parts": ('few_open', 'many_open', 'few_shut', 'many_shut')} for c in PICTURE if c != 'best']
ANSWER = solve(**PARAMS)
