"""Q14: fathers pass the trait to sons, and only men show it: autosomal dominant, limited to men (ก)."""

PICTURE = {
    'limited': 'male_only',
    'crossed': 'x_linked',
    'maternal': 'mothers',
    'skipped': 'hidden',
}
# family: (only men affected, an affected father has an affected son, clear parents have an affected daughter, every child follows the mother)
FACTS = {
    'male_only': (True, True, False, False),
    'x_linked': (True, False, False, False),
    'mothers': (False, False, False, True),
    'hidden': (False, False, True, False),
}
WANTED = {
    'limited': lambda f: f[0] and f[1],
    'crossed': lambda f: f[0] and not f[1],
    'maternal': lambda f: f[3],
    'skipped': lambda f: f[2],
}


def solve(case='limited', parts=('male_only', 'x_linked', 'mothers', 'hidden')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='limited', parts=('male_only', 'x_linked', 'mothers', 'hidden')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Autosomal, as a father passes it to his sons; seen in men alone."""
    only_men, father_to_son, _, _ = FACTS["male_only"]
    said = {1: father_to_son, 2: not father_to_son, 3: only_men, 4: not only_men}
    return [mark for mark, pair in {"ก": (1, 3), "ข": (2, 3), "ค": (1, 4), "ง": (2, 4)}.items() if all(said[n] for n in pair)]


PARAMS = {"case": 'limited', "parts": ('male_only', 'x_linked', 'mothers', 'hidden')}
VARIANTS = [{"case": c, "parts": ('mothers', 'male_only', 'hidden', 'x_linked')} for c in PICTURE if c != 'limited']
ANSWER = solve(**PARAMS)
