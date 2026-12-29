"""Q24: sister chromatids part in anaphase II; after crossing over the two copies may differ or match at a heterozygous gene (ง)."""

PICTURE = {
    'sisters': 'same_twice',
    'homologues': 'both_homologues',
    'father': 'from_father',
    'two': 'usual',
}
# child: (chromosomes 21, from the mother, how many different ones of hers)
FACTS = {
    'both_homologues': (3, 2, 2),
    'same_twice': (3, 2, 1),
    'from_father': (3, 1, 1),
    'usual': (2, 1, 1),
}
WANTED = {
    'sisters': lambda f: f[1] == 2 and f[2] == 1,
    'homologues': lambda f: f[1] == 2 and f[2] == 2,
    'father': lambda f: f[0] - f[1] == 2,
    'two': lambda f: f[0] == 2,
}


def solve(case='sisters', parts=('both_homologues', 'same_twice', 'from_father', 'usual')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sisters', parts=('both_homologues', 'same_twice', 'from_father', 'usual')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sisters', "parts": ('both_homologues', 'same_twice', 'from_father', 'usual')}
VARIANTS = [{"case": c, "parts": ('from_father', 'both_homologues', 'usual', 'same_twice')} for c in PICTURE if c != 'sisters']
ANSWER = solve(**PARAMS)
