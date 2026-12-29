"""Q43: salps, lampreys and caecilians are all chordates, with a notochord at some stage (ง)."""

PICTURE = {
    'rod': 'lamprey',
    'two': 'hydra',
    'solid': 'flatworm',
    'coelom': 'earthworm',
}
# body: (cell layers, space between gut and body wall, notochord)
FACTS = {
    'hydra': (2, 'none', False),
    'flatworm': (3, 'none', False),
    'earthworm': (3, 'coelom', False),
    'lamprey': (3, 'coelom', True),
}
WANTED = {
    'rod': lambda f: f[2],
    'two': lambda f: f[0] == 2,
    'solid': lambda f: f[0] == 3 and f[1] == "none",
    'coelom': lambda f: f[1] == "coelom" and not f[2],
}


def solve(case='rod', parts=('hydra', 'flatworm', 'earthworm', 'lamprey')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rod', parts=('hydra', 'flatworm', 'earthworm', 'lamprey')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rod', "parts": ('hydra', 'flatworm', 'earthworm', 'lamprey')}
VARIANTS = [{"case": c, "parts": ('earthworm', 'hydra', 'lamprey', 'flatworm')} for c in PICTURE if c != 'rod']
ANSWER = solve(**PARAMS)
