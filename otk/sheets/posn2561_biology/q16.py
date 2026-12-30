"""Q16: a carrier mother and a man with normal sight have a colour-blind boy one time in four (ง)."""

def _blind(mother, father):
    """Of four equally likely children: (colour-blind boys, colour-blind girls)."""
    return sum(egg == "b" for egg in mother), sum(egg == father == "b" for egg in mother)


PICTURE = {
    'quarter': 'quarter',
    'sons': 'sons',
    'none': 'none',
    'either': 'either',
}
# couple: (alleles on the mother's two X, allele on the father's X); b is colour blindness
FACTS = {
    'quarter': ('Bb', 'B'),
    'sons': ('bb', 'B'),
    'none': ('BB', 'b'),
    'either': ('Bb', 'b'),
}
WANTED = {
    'quarter': lambda f: _blind(*f) == (1, 0),
    'sons': lambda f: _blind(*f) == (2, 0),
    'none': lambda f: _blind(*f) == (0, 0),
    'either': lambda f: _blind(*f)[1] > 0,
}


def solve(case='quarter', parts=('quarter', 'sons', 'none', 'either')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='quarter', parts=('quarter', 'sons', 'none', 'either')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Chance, in %, that a child is a colour-blind boy; the woman's father was colour-blind."""
    chance = 100 * _blind(*FACTS["quarter"])[0] / 4
    return [mark for mark, value in {"ก": 100, "ข": 75, "ค": 50, "ง": 25}.items() if value == chance]


PARAMS = {"case": 'quarter', "parts": ('quarter', 'sons', 'none', 'either')}
VARIANTS = [{"case": c, "parts": ('none', 'quarter', 'either', 'sons')} for c in PICTURE if c != 'quarter']
ANSWER = solve(**PARAMS)
